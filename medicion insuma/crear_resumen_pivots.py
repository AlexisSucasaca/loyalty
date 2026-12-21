
import sys, time
from pathlib import Path
import pythoncom
import win32com.client as win32

OCUPADO = (-2147418111, -2147417846)          # Excel ocupado / llamada rechazada

def R(fn, intentos=40, espera=0.5):
    """Ejecuta una orden a Excel y reintenta si Excel está ocupado."""
    for i in range(intentos):
        try:
            return fn()
        except pythoncom.com_error as e:
            if e.args[0] in OCUPADO and i < intentos - 1:
                time.sleep(espera); continue
            raise

xlsx_path = str(Path(sys.argv[1]).resolve())
N_MES = int(sys.argv[2]) if len(sys.argv) > 2 else 5     # meses medidos: cada tabla ocupa N_MES + 2 columnas

def col(n):                                              # 1 -> A, 27 -> AA
    s = ""
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s

FIN_A = col(N_MES + 2)           # última columna de las tablas de la vista A
SEP   = col(N_MES + 3)           # columna separadora
INI_B = col(N_MES + 4)           # primera columna de las tablas de la vista B
FIN_B = col(2 * N_MES + 5)
pythoncom.CoInitialize()
excel = win32.DispatchEx("Excel.Application")
R(lambda: setattr(excel, "Visible", False))
R(lambda: setattr(excel, "DisplayAlerts", False))
R(lambda: setattr(excel, "ScreenUpdating", False))
wb = None
try:
    wb = R(lambda: excel.Workbooks.Open(xlsx_path))
    src = R(lambda: wb.Sheets("base").ListObjects("base_accion_control").Range)
    pc  = R(lambda: wb.PivotCaches().Create(SourceType=1, SourceData=src, Version=6))

    for i in range(R(lambda: wb.Sheets.Count), 0, -1):
        if R(lambda: wb.Sheets(i).Name) == "Resumen":
            R(lambda: wb.Sheets(i).Delete())
    ws = R(lambda: wb.Sheets.Add(Before=wb.Sheets(1)))
    R(lambda: setattr(ws, "Name", "Resumen"))

    DEX_LBL = {"DISTRIBUIDORA FUERZADEX (LIMA)": "Lima", "DISTRIBUIDORA MBA (HUANCAYO)": "Huancayo"}
    ROJO, BLANCO, VERDE = 0x6B69F8, 0xFFFFFF, 0x7BBE63
    n_pt = [0]

    def pivot(dest, vista, filas, dato, titulo, fmt, acum=True, colores=True):
        n_pt[0] += 1
        print(f"  tabla {n_pt[0]}: vista {vista} | {filas} | {dato}", flush=True)
        pt = R(lambda: pc.CreatePivotTable(TableDestination=ws.Range(dest), TableName=f"pt_{n_pt[0]}"))

        cfs = R(lambda: pt.CalculatedFields())
        nombres = [R(lambda i=i: cfs.Item(i).Name) for i in range(1, R(lambda: cfs.Count) + 1)]
        if "brecha" not in nombres:
            R(lambda: cfs.Add("brecha", "=accion_mes_pond/accion_base_pond-control_mes_pond/control_base_pond", True))

        R(lambda: setattr(pt, "ManualUpdate", True))
        fv = R(lambda: pt.PivotFields("vista"))
        R(lambda: setattr(fv, "Orientation", 3))
        R(lambda: setattr(fv, "CurrentPage", vista))
        for pos, f in enumerate(filas, 1):
            pf = R(lambda f=f: pt.PivotFields(f))
            R(lambda: setattr(pf, "Orientation", 1))
            R(lambda pos=pos: setattr(pf, "Position", pos))
        fm = R(lambda: pt.PivotFields("mes"))
        R(lambda: setattr(fm, "Orientation", 2))
        df = R(lambda: pt.AddDataField(pt.PivotFields(dato), titulo, -4157))
        R(lambda: setattr(df, "NumberFormat", fmt))
        R(lambda: setattr(pt, "RowGrand", acum))
        R(lambda: setattr(pt, "ColumnGrand", False))
        R(lambda: setattr(pt, "GrandTotalName", "ACUM"))
        R(lambda: pt.RowAxisLayout(0))
        R(lambda: setattr(pt, "ManualUpdate", False))
        R(lambda: pt.RefreshTable())

        fg = R(lambda: pt.PivotFields("grupo"))
        for pos, g in enumerate(["Global", "Salsas", "Aceites"], 1):
            try: R(lambda g=g, pos=pos: setattr(fg.PivotItems(g), "Position", pos))
            except Exception: pass
        if "dex" in filas:
            fd = R(lambda: pt.PivotFields("dex"))
            for k, v in DEX_LBL.items():
                try: R(lambda k=k, v=v: setattr(fd.PivotItems(k), "Caption", v))
                except Exception: pass

        R(lambda: pt.RefreshTable())
        tr = R(lambda: pt.TableRange1)
        nr, nc = R(lambda: tr.Rows.Count), R(lambda: tr.Columns.Count)
        cuerpo = R(lambda: tr.Offset(2, 1).Resize(nr - 2, nc - 1))
        print(f"    tabla en {R(lambda: tr.Address)}", flush=True)
        R(lambda: setattr(cuerpo, "HorizontalAlignment", -4108))
        if colores:
            try:
                cs = R(lambda: cuerpo.FormatConditions.AddColorScale(3))
                R(lambda: setattr(cs.ColorScaleCriteria(1).FormatColor, "Color", ROJO))
                R(lambda: setattr(cs.ColorScaleCriteria(2), "Type", 0))
                R(lambda: setattr(cs.ColorScaleCriteria(2), "Value", 0))
                R(lambda: setattr(cs.ColorScaleCriteria(2).FormatColor, "Color", BLANCO))
                R(lambda: setattr(cs.ColorScaleCriteria(3).FormatColor, "Color", VERDE))
            except Exception as e:
                print("    AVISO colores:", e, flush=True)
        time.sleep(1)                                   # deja respirar a Excel entre tablas

    def titulo_barra(rango, texto):
        r = R(lambda: ws.Range(rango))
        R(lambda: setattr(r.Interior, "Color", 0x000000))
        R(lambda: setattr(r.Font, "Color", 0xFFFFFF))
        R(lambda: setattr(r.Font, "Bold", True))
        R(lambda: setattr(r.Font, "Size", 14))
        R(lambda: setattr(r, "HorizontalAlignment", 7))          # centrar en la selección
        R(lambda: setattr(ws.Range(rango.split(":")[0]), "Value", texto))

    titulo_barra(f"A3:{FIN_A}3", "Vista solo brecha misma DEX")
    titulo_barra(f"{INI_B}3:{FIN_B}3", "Vista solo brecha con Medina y Minali")

    T = "Brecha acción vs control"
    pivot("A8",  "A", ["grupo", "dex"],          "brecha", T, "0.0%")
    pivot(f"{INI_B}8",  "B", ["grupo", "dex"],          "brecha", T, "0.0%")
    pivot("A24", "A", ["grupo", "grupo_precio"], "brecha", T, "0.0%")
    pivot(f"{INI_B}24", "B", ["grupo", "grupo_precio"], "brecha", T, "0.0%")
    pivot("A42", "A", ["grupo"], "n_cliente_accion", "Clientes acción", "#,##0", acum=False, colores=False)
    pivot(f"{INI_B}42", "B", ["grupo"], "n_cliente_accion", "Clientes acción", "#,##0", acum=False, colores=False)

    nota = R(lambda: ws.Range("A52"))
    R(lambda: setattr(nota, "Value", "Brecha = índice acción − índice control; índice = venta del mes / baseline (dic-25 a may-26). ACUM = promedio mensual de los meses medidos. Clientes acción = clientes únicos."))
    R(lambda: setattr(nota.Font, "Italic", True))
    R(lambda: setattr(nota.Font, "Size", 9))
    R(lambda: setattr(ws.Columns("A"), "ColumnWidth", 24))
    R(lambda: setattr(ws.Columns(INI_B), "ColumnWidth", 24))
    R(lambda: setattr(ws.Columns(SEP), "ColumnWidth", 3))

    R(lambda: ws.Activate())
    R(lambda: wb.Save())
    print("OK: hoja Resumen creada", flush=True)
finally:
    try:
        if wb is not None: R(lambda: wb.Close(SaveChanges=True))
    except Exception: pass
    try: excel.Quit()
    except Exception: pass
    pythoncom.CoUninitialize()
