# -*- coding: utf-8 -*-
"""Motor del orquestador de Loyalty: corre notebooks de arriba hacia abajo, cada uno en su propio kernel.

Es el mismo motor de "seguimiento diario retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb", con dos agregados:
  - a cada kernel se le dice la ruta de su notebook (__vsc_ipynb_file__), igual que cuando se abre en VS Code,
    para que los notebooks que ubican su carpeta por esa variable (Reto Marcas, Reto Surtido) funcionen igual;
  - si un notebook imprime una linea con "[X]" (p. ej. el orquestador del seguimiento cuando uno de sus
    notebooks fallo), se marca como CON ERRORES aunque el notebook en si haya terminado.

No se edita: lo usa EJECUTAR_LOYALTY.ipynb.
"""
import json
import os
import re
import sys
import time
from queue import Empty

from jupyter_client.manager import KernelManager

ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
PALABRAS_AVISO = ("[!]", "[X]", "AVISO", "ADVERTENCIA", "ATENCION", "ATENCIÓN")


# ------------------------------------------------------------------ lectura de parametros
def valor_parametro(ruta, variable):
    """Valor escrito en el archivo para `variable = ...` (primera asignacion al inicio de linea), sin el comentario.
    Sirve para mostrar, antes de correr, con que mes y parametros va a correr cada notebook."""
    if not os.path.exists(ruta):
        return "(no existe el archivo)"
    if ruta.endswith(".ipynb"):
        celdas = json.load(open(ruta, encoding="utf-8"))["cells"]
        texto = "\n".join("".join(c["source"]) for c in celdas if c["cell_type"] == "code")
    else:
        texto = open(ruta, encoding="utf-8", errors="ignore").read()
    m = re.search(rf"^{re.escape(variable)}\s*=\s*(.+)$", texto, re.M)
    if not m:
        return "(no encontrado)"
    valor = m.group(1)
    # quita el comentario final sin cortar textos que tengan '#'
    sin_com, en_texto, comilla = [], False, ""
    for ch in valor:
        if ch in "\"'" and (not en_texto or ch == comilla):
            en_texto, comilla = (not en_texto), ch
        if ch == "#" and not en_texto:
            break
        sin_com.append(ch)
    return "".join(sin_com).strip()[:120]


# ------------------------------------------------------------------ ejecucion
def _salida_nbformat(msg):
    tipo, c = msg["header"]["msg_type"], msg["content"]
    if tipo == "stream":
        return {"output_type": "stream", "name": c["name"], "text": c["text"]}
    if tipo in ("display_data", "execute_result"):
        salida = {"output_type": tipo, "data": c["data"], "metadata": c.get("metadata", {})}
        if tipo == "execute_result":
            salida["execution_count"] = c.get("execution_count")
        return salida
    if tipo == "error":
        return {"output_type": "error", "ename": c["ename"], "evalue": c["evalue"], "traceback": c["traceback"]}
    return None


def _arrancar_kernel(carpeta, espera, intentos):
    """Kernel con el mismo Python que corre el orquestador (asi tiene BigQuery, pandas, etc.)."""
    for intento in range(1, intentos + 1):
        km = KernelManager(kernel_name="python3")
        km.kernel_spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
        km.start_kernel(cwd=carpeta)
        kc = km.client()
        kc.start_channels()
        try:
            kc.wait_for_ready(timeout=espera)
            return km, kc
        except RuntimeError:
            kc.stop_channels()
            km.shutdown_kernel(now=True)
            if intento == intentos:
                raise
            print(f"    El kernel no respondio en {espera} s; reintento {intento + 1} de {intentos}...", flush=True)


def _esperar(kc, km, msg_id, timeout_celda, al_recibir=None):
    """Lee los mensajes de una ejecucion hasta que el kernel queda libre. Devuelve el error (o None)."""
    t0, error = time.time(), None
    while True:
        try:
            msg = kc.get_iopub_msg(timeout=1)
        except Empty:
            if not km.is_alive():
                return {"ename": "KernelMuerto", "evalue": "El kernel se cerro inesperadamente.", "traceback": []}
            if timeout_celda and time.time() - t0 > timeout_celda:
                km.interrupt_kernel()
                return {"ename": "Timeout", "evalue": f"La celda tardo mas de {timeout_celda} s.", "traceback": []}
            continue
        if msg["parent_header"].get("msg_id") != msg_id:
            continue
        tipo = msg["header"]["msg_type"]
        if tipo == "status" and msg["content"]["execution_state"] == "idle":
            return error
        if al_recibir:
            al_recibir(msg)
        if tipo == "error":
            error = {"ename": msg["content"]["ename"], "evalue": msg["content"]["evalue"], "traceback": msg["content"]["traceback"]}


def ejecutar_notebook(ruta, carpeta_copias, timeout_celda=None, espera_kernel=300, intentos_kernel=2):
    """Ejecuta un notebook completo en su carpeta. Guarda la copia ejecutada en carpeta_copias. Devuelve un dict."""
    t_ini = time.time()
    ruta = os.path.abspath(ruta)
    nb = json.load(open(ruta, encoding="utf-8"))
    carpeta = os.path.dirname(ruta)
    res = {"estado": "OK", "error": None, "avisos": [], "celdas": 0, "copia": None}

    km, kc = _arrancar_kernel(carpeta, espera_kernel, intentos_kernel)
    try:
        # lo mismo que hace VS Code al abrir el notebook
        _esperar(kc, km, kc.execute(f"__vsc_ipynb_file__ = {ruta!r}", silent=True), 60)

        n_codigo = sum(1 for c in nb["cells"] if c["cell_type"] == "code" and "".join(c["source"]).strip())
        n_celda = 0
        for i, celda in enumerate(nb["cells"]):
            if celda["cell_type"] != "code":
                continue
            codigo = "".join(celda["source"])
            if not codigo.strip():
                continue
            n_celda += 1
            celda["outputs"], celda["execution_count"] = [], n_celda

            def recibir(msg, celda=celda):
                salida = _salida_nbformat(msg)
                if salida:
                    celda["outputs"].append(salida)
                if msg["header"]["msg_type"] == "stream":
                    for linea in msg["content"]["text"].splitlines():
                        if any(p in linea for p in PALABRAS_AVISO):
                            res["avisos"].append(linea.strip()[:300])

            error = _esperar(kc, km, kc.execute(codigo, allow_stdin=False), timeout_celda, recibir)
            res["celdas"] = n_celda
            if error:
                res["estado"] = "ERROR"
                primera = next((l for l in codigo.splitlines() if l.strip() and not l.strip().startswith("#")), "")
                error.update({"celda_nro": n_celda, "celda_total": n_codigo, "celda_indice": i, "celda_inicio": primera.strip()[:120]})
                res["error"] = error
                break
    finally:
        kc.stop_channels()
        km.shutdown_kernel(now=True)

    if res["estado"] == "OK" and any("[X]" in a for a in res["avisos"]):
        res["estado"] = "CON ERRORES"
    os.makedirs(carpeta_copias, exist_ok=True)
    res["copia"] = os.path.join(carpeta_copias, os.path.basename(ruta))
    json.dump(nb, open(res["copia"], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    res["segundos"] = time.time() - t_ini
    return res


def excels_nuevos(carpeta, desde):
    """Cuantos .xlsx se crearon o modificaron dentro de `carpeta` desde el instante `desde`."""
    n = 0
    for dirpath, _, archivos in os.walk(carpeta):
        n += sum(1 for a in archivos if a.lower().endswith(".xlsx") and not a.startswith("~$")
                 and os.path.getmtime(os.path.join(dirpath, a)) >= desde)
    return n


def mmss(seg):
    return f"{int(seg // 60):02d}:{int(seg % 60):02d}"


def texto_error(e):
    """Las ultimas lineas del traceback, sin colores."""
    return [ANSI.sub("", l) for t in e.get("traceback", []) for l in t.splitlines() if l.strip()][-6:]
