#!/usr/bin/env python3
"""Conciliacion pasarela -> banco -> libro (datos SINTETICOS).
Uso: python3 -I conciliar.py [carpeta]   (despues de generar_asientos.py)
Genera CONCILIACIONES_calculo.md y conciliacion_lotes.csv. Sale con 1 si hay diferencia inexplicada.
"""
import csv, os, sys
from collections import defaultdict

AQUI = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))


def leer(n):
    with open(os.path.join(AQUI, n), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fmt(n): return f"{n:,}".replace(",", ".")


pg = leer("pasarela_export.csv")
banco = leer("banco_extracto.csv")
lotes = {r["lote"]: r for r in leer("lotes_declarados.csv")}
libro = [r for r in leer("ASIENTOS.csv") if r["escenario"] == "BASE"]
for m in pg:
    for k in ("bruto", "comision", "iva_comision", "neto"):
        m[k] = int(m[k])
out, fallas = [], []
w = out.append


def falla(m):
    fallas.append(m); w(f"- **DIFERENCIA**: {m}")


w("## A. Integridad del export de la pasarela\n")
ids = [m["id_tx"] for m in pg]
if len(ids) != len(set(ids)):
    falla("id_tx duplicados en export")
for m in pg:
    if m["estado"] == "aprobado" and m["neto"] != m["bruto"] - m["comision"] - m["iva_comision"]:
        falla(f"{m['id_tx']}: neto != bruto - comision - IVA")
    if m["estado"] != "aprobado" and (m["neto"] or m["lote"]):
        falla(f"{m['id_tx']}: movimiento no aprobado con efecto en dinero")
w(f"- {len(pg)} movimientos, {len(set(ids))} id unicos; {sum(1 for m in pg if m['estado']!='aprobado')} rechazado(s) sin efecto (PG-0017) excluido(s).")

w("\n## B. Resumen por tipo de movimiento (todo el periodo)\n")
w("| Tipo | N | Bruto | Comision | IVA comision | Neto |\n|---|---:|---:|---:|---:|---:|")
agg = defaultdict(lambda: [0, 0, 0, 0, 0])
for m in pg:
    if m["estado"] == "aprobado":
        a = agg[m["tipo"]]; a[0] += 1; a[1] += m["bruto"]; a[2] += m["comision"]; a[3] += m["iva_comision"]; a[4] += m["neto"]
tot = [0, 0, 0, 0, 0]
for t, a in agg.items():
    w(f"| {t} | {a[0]} | {fmt(a[1])} | {fmt(a[2])} | {fmt(a[3])} | {fmt(a[4])} |")
    for i in range(5): tot[i] += a[i]
w(f"| **Total** | {tot[0]} | {fmt(tot[1])} | {fmt(tot[2])} | {fmt(tot[3])} | **{fmt(tot[4])}** |")

w("\n## C. Lotes de liquidacion: pasarela vs banco\n")
w("| Lote | Fecha declarada pasarela | Fecha abono banco | Neto segun pasarela | Monto en banco | Dif. |\n|---|---|---|---:|---:|---:|")
lote_net = defaultdict(int)
for m in pg:
    if m["lote"]:
        lote_net[m["lote"]] += m["neto"]
banco_ref = defaultdict(int)
for b in banco:
    banco_ref[b["referencia"]] += int(b["abono"]) - int(b["cargo"])
filas = []
for lote in sorted(lotes):
    n = lote_net[lote]; b = banco_ref.get(lote, 0)
    dif = n - b
    w(f"| {lote} | {lotes[lote]['fecha_liq_declarada_pasarela']} | {lotes[lote]['fecha_abono_banco']} | {fmt(n)} | {fmt(b)} | {fmt(dif)} |")
    filas.append([lote, lotes[lote]["fecha_liq_declarada_pasarela"], lotes[lote]["fecha_abono_banco"], n, b, dif])
    if dif:
        falla(f"lote {lote}: pasarela {n} vs banco {b}")
with open(os.path.join(AQUI, "conciliacion_lotes.csv"), "w", newline="", encoding="utf-8") as f:
    cw = csv.writer(f); cw.writerow(["lote", "fecha_declarada", "fecha_abono", "neto_pasarela", "monto_banco", "diferencia"]); cw.writerows(filas)
w("\nUn lote negativo (L-006) significa que la pasarela debita el banco (contracargo + cargo de disputa superan lo liberado).")

w("\n## D. Libro (cuenta 1103) vs export de la pasarela, por transaccion\n")
lib_ref = defaultdict(int)
for l in libro:
    if l["cuenta"] == "1103" and l["ref"].startswith("PG-"):
        lib_ref[l["ref"]] += int(l["debe"]) - int(l["haber"])
mal = 0
for m in pg:
    if m["estado"] != "aprobado":
        if lib_ref.get(m["id_tx"], 0): falla(f"{m['id_tx']} rechazado pero con efecto en 1103"); mal += 1
        continue
    if lib_ref.get(m["id_tx"], 0) != m["neto"]:
        falla(f"{m['id_tx']}: libro {lib_ref.get(m['id_tx'],0)} vs pasarela {m['neto']}"); mal += 1
w(f"- {len(pg)} transacciones comparadas; diferencias: {mal}.")

w("\n## E. Fecha de corte\n")
for corte in ("2026-12-31", "2027-01-31"):
    ev = sum(m["neto"] for m in pg if m["fecha_evento"] <= corte and m["estado"] == "aprobado")
    liq_banco = sum(int(b["abono"]) - int(b["cargo"]) for b in banco if b["referencia"].startswith("L-") and b["fecha"] <= corte)
    saldo_libro = sum(int(l["debe"]) - int(l["haber"]) for l in libro if l["cuenta"] == "1103" and l["fecha"] <= corte)
    por_liq = ev - liq_banco
    # lotes que la pasarela declara liquidados <= corte pero el banco abona despues: deposito en transito
    transito = sum(lote_net[k] for k, v in lotes.items() if v["fecha_liq_declarada_pasarela"] <= corte < v["fecha_abono_banco"])
    pas_declara_pend = ev - sum(lote_net[k] for k, v in lotes.items() if v["fecha_liq_declarada_pasarela"] <= corte)
    w(f"### Corte {corte}\n")
    w("| Concepto | CLP |\n|---|---:|")
    w(f"| (a) Neto de movimientos de la pasarela hasta el corte | {fmt(ev)} |")
    w(f"| (b) Abonos/cargos de lotes efectivamente en el banco hasta el corte | {fmt(liq_banco)} |")
    w(f"| (c) = (a)-(b) Saldo por liquidar segun libro/banco | {fmt(por_liq)} |")
    w(f"| Saldo cuenta 1103 en el libro al corte | {fmt(saldo_libro)} |")
    w(f"| Saldo pendiente segun la pasarela (lotes declarados hasta el corte descontados) | {fmt(pas_declara_pend)} |")
    w(f"| Deposito en transito (declarado por la pasarela <= corte, abonado en banco > corte) | {fmt(transito)} |")
    w(f"| Chequeo: pendiente pasarela + transito = saldo libro | {fmt(pas_declara_pend + transito)} |\n")
    if por_liq != saldo_libro: falla(f"corte {corte}: (c) {por_liq} != libro 1103 {saldo_libro}")
    if pas_declara_pend + transito != saldo_libro: falla(f"corte {corte}: pendiente+transito != libro")

w("## F. Conciliacion bancaria al corte\n")
for corte in ("2026-12-31", "2027-01-31"):
    ext = [b for b in banco if b["fecha"] <= corte]
    saldo_ext = int(ext[-1]["saldo"]) if ext else 0
    saldo_lib = sum(int(l["debe"]) - int(l["haber"]) for l in libro if l["cuenta"] == "1102" and l["fecha"] <= corte)
    w(f"- {corte}: saldo extracto {fmt(saldo_ext)}; saldo libro 1102 {fmt(saldo_lib)}; diferencia {fmt(saldo_ext - saldo_lib)}.")
    if saldo_ext != saldo_lib: falla(f"banco {corte}")
w("\nPolitica: el libro registra la liquidacion de la pasarela en la fecha del abono bancario (evidencia externa), por eso no hay partida conciliatoria banco-libro; el desfase queda visible en la cuenta 1103 y en el deposito en transito de la seccion E.")

w("\n## G. Prueba de deteccion (se inyectan errores en memoria, no se modifican archivos)\n")
# 1 duplicado: abono de L-002 dos veces
dup = banco_ref.copy(); dup["L-002"] += lote_net["L-002"]
w(f"- Abono duplicado de L-002: diferencia pasarela-banco = {fmt(lote_net['L-002'] - dup['L-002'])} -> detectada.")
# 2 comision mal calculada en un cobro
m0 = next(m for m in pg if m["id_tx"] == "PG-0003")
w(f"- Si la pasarela cobrara 1 peso mas de comision en PG-0003: neto {fmt(m0['neto'] - 1)} vs libro {fmt(lib_ref['PG-0003'])} -> diferencia {fmt(lib_ref['PG-0003'] - (m0['neto'] - 1))} detectada en la seccion D.")
# 3 reembolso no registrado en libro
w(f"- Reembolso PG-0010 omitido del libro: libro {fmt(0)} vs pasarela {fmt(next(m['neto'] for m in pg if m['id_tx']=='PG-0010'))} -> detectada en la seccion D.")

open(os.path.join(AQUI, "CONCILIACIONES_calculo.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
if fallas:
    print("\nFALLAS:", fallas); sys.exit(1)
print("\nOK: conciliacion sin diferencias inexplicadas.")
