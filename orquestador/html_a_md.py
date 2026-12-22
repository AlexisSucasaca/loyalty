# -*- coding: utf-8 -*-
"""Crea una version .md (que GitHub SI muestra) de cada LEEME.html y Guia*.html del repositorio.

En GitHub un .html se ve como codigo; un .md se ve como pagina. GitHub acepta HTML simple dentro
del .md (titulos, tablas, negritas, codigo, enlaces), asi que se copia el cuerpo de la pagina sin
estilos ni scripts y los enlaces a .html se cambian por su .md.

Uso: python orquestador/html_a_md.py   (tambien lo llama generar_portal.py al final)
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NO_ENTRAR = {"outputs", "Salidas", "salidas", "inputs", "Ejecuciones", "ejecuciones", "cache", "backups", "archivo", ".git"}

# PORTAL -> README (su version para GitHub); GUIA_INPUTS tiene su propio .md
ENLACES = [(r"PORTAL_LOYALTY\.html", "README.md"), (r"GUIA_INPUTS\.html", "GUIA_INPUTS.md"),
           (r"(LEEME[^\"'#/]*?)\.html", r"\1.md"), (r"(Guia[^\"'#/]*?)\.html", r"\1.md")]


def _cuerpo(texto):
    m = re.search(r"<main[^>]*>(.*)</main>", texto, re.S | re.I) or re.search(r"<body[^>]*>(.*)</body>", texto, re.S | re.I)
    c = m.group(1) if m else texto
    c = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", c, flags=re.S | re.I)
    def arreglar(url):
        for a, b in ENLACES:
            url = re.sub(a, b, url)
        return url
    return re.sub(r'href=(["\'])(.*?)\1', lambda m: f'href="{arreglar(m.group(2))}"', c)


def _sin_sangria(html):
    """Markdown corta un bloque HTML en las lineas vacias y toma como codigo las lineas con sangria:
    se quitan ambas cosas, salvo dentro de <pre>."""
    partes = re.split(r"(<pre[^>]*>.*?</pre>)", html, flags=re.S | re.I)
    out = []
    for p in partes:
        if p.lower().startswith("<pre"):
            out.append(p.replace("\n\n", "\n&#8203;\n"))
        else:
            out.append("\n".join(l.strip() for l in p.splitlines() if l.strip()))
    return "\n".join(x for x in out if x)


def convertir(ruta_html):
    ruta_html = Path(ruta_html)
    texto = ruta_html.read_text(encoding="utf-8", errors="ignore")
    titulo = re.search(r"<title>(.*?)</title>", texto, re.S | re.I)
    cuerpo = _sin_sangria(_cuerpo(texto))
    aviso = (f"<sub>Versión para GitHub de <code>{ruta_html.name}</code> (sin colores). "
             f"Con formato completo: abrir el .html desde la carpeta de OneDrive.</sub>")
    md = f"<!-- Generado por orquestador/html_a_md.py desde {ruta_html.name}: no editar a mano -->\n{aviso}\n\n{cuerpo}\n"
    destino = ruta_html.with_suffix(".md")
    destino.write_text(md, encoding="utf-8")
    return destino


def paginas():
    for p in RAIZ.rglob("*.html"):
        if NO_ENTRAR & set(p.relative_to(RAIZ).parts[:-1]):
            continue
        if p.name.startswith("LEEME") or (p.name.startswith("Guia") and p.name != "GUIA_INPUTS.html"):
            yield p


def convertir_todo():
    return [convertir(p) for p in paginas()]


if __name__ == "__main__":
    for d in convertir_todo():
        print("OK:", d.relative_to(RAIZ))
