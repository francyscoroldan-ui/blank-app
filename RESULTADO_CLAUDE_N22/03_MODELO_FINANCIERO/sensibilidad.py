#!/usr/bin/env python3
"""Sensibilidad de una variable a la vez: edita Parametros (columna Base), recalcula con LibreOffice y lee Esc_1000/Esc_2000.
Uso: python3 sensibilidad.py  -> csv/sensibilidad.csv"""
import openpyxl, subprocess, os, csv, shutil
SRC = "MODELO_FINANCIERO_base.xlsx"
CASES = [("Base", {})]
for v in (0, 250, 500, 750, 1000): CASES.append(("com_t2=%d" % v, {"com_t2": v}))
CASES += [("precio neto + IVA (precio_final=0)", {"precio_final": 0}), ("NO VERIFICADO: no afecto a IVA (solo si contador confirma exención/exportación; afecto=0)", {"afecto": 0}),
          ("cloud x2 (costo_os=800)", {"costo_os": 800}), ("cloud x3 (costo_os=1200)", {"costo_os": 1200}), ("cloud x5 (costo_os=2000)", {"costo_os": 2000}),
          ("share_ref=0.2", {"share_ref": 0.2}), ("share_ref=0.7", {"share_ref": 0.7}), ("share_ref=1.0", {"share_ref": 1.0}),
          ("canal 100% tienda 15%", {"share_tienda": 1.0}), ("canal 100% tienda 30%", {"share_tienda": 1.0, "tienda_pct": 0.30}),
          ("consumidor asume cargos (fee_quien=2)", {"fee_quien": 2}), ("churn_ref=0.14,churn_nr=0.10", {"churn_ref": 0.14, "churn_nr": 0.10}),
          ("reembolso 12%", {"refund_os": 0.12, "refund_p": 0.12}), ("sin reserva (reserva=0)", {"reserva": 0}),
          ("pruebas: conv 8%, abuso x2, 2 d/sem, 6 sem", {"conv_prueba": 0.08, "abuso_prueba": 2, "dias_prueba": 2, "sem_prueba": 6}),
          ("pasarela: IVA recuperable (pas_iva_rec=1)", {"pas_iva_rec": 1}), ("nube con crédito de IVA (nube_sin_cred=0)", {"nube_sin_cred": 0}), ("tienda sin IVA sobre cuota (tienda_iva=0, canal 100% tienda)", {"tienda_iva": 0, "share_tienda": 1.0}), ("supuestos originales sin IVA de pasarela ni nube", {"pas_iva_rec": 1, "nube_sin_cred": 0}),
          ("asesoría 150.000/mes", {"asesoria": 150000}), ("inversión inicial 2.000.000", {"inversion": 2000000})]
os.makedirs("_s", exist_ok=True)
rows = []
for i, (nm, ch) in enumerate(CASES):
    wb = openpyxl.load_workbook(SRC)
    ws = wb["Parametros"]
    for r in ws.iter_rows(min_row=5):
        if r[0].value in ch: r[2].value = ch[r[0].value]
    fn = "_s/c%02d.xlsx" % i
    wb.save(fn)
    subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx", "--outdir", "_s/out", fn], capture_output=True)
    v = openpyxl.load_workbook("_s/out/c%02d.xlsx" % i, data_only=True)["Escenarios"]
    lab = {v.cell(row=r, column=1).value: r for r in range(4, 32)}
    def g(label, col): return v.cell(row=lab[label], column=col).value
    # columnas: B Base0 C Base50 D Base1000 E Base2000 F Base10000
    rows.append([nm] + [g("Resultado mes 12", 4), g("Resultado acumulado 12 m", 4), g("Caja mínima", 4), g("Primer mes con resultado >= 0", 4),
                         g("Resultado mes 12", 5), g("Caja mínima", 5), g("Resultado mes 12", 3)])
os.makedirs("csv", exist_ok=True)
with open("csv/sensibilidad.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Caso (una variable a la vez, resto = base)", "N=1000 resultado mes 12", "N=1000 resultado acum 12 m", "N=1000 caja mínima", "N=1000 primer mes >=0", "N=2000 resultado mes 12", "N=2000 caja mínima", "N=50 resultado mes 12"])
    w.writerows(rows)
shutil.rmtree("_s")
for r in rows: print(r)
