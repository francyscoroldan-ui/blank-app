#!/usr/bin/env python3
"""Exporta a CSV (UTF-8) las hojas principales del XLSX recalculado. Uso: python3 exportar_csv.py MODELO_FINANCIERO.xlsx"""
import csv, os, sys, openpyxl
src = sys.argv[1] if len(sys.argv) > 1 else "MODELO_FINANCIERO.xlsx"
os.makedirs("csv", exist_ok=True)
wb = openpyxl.load_workbook(src, data_only=True)
for name, maxrow in [("Escenarios", 40), ("Parametros", 120), ("Equilibrio", 62), ("Reparto", 36), ("Influencer", 52), ("Mensual", 130), ("Esc_1000", 130)]:
    ws = wb[name]
    with open("csv/%s.csv" % name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for row in ws.iter_rows(min_row=1, max_row=maxrow, values_only=True):
            if any(v is not None for v in row):
                w.writerow(["" if v is None else v for v in row])
print("CSV en ./csv/")
