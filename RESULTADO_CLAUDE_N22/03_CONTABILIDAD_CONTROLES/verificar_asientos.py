#!/usr/bin/env python3
"""Verifica ASIENTOS.csv contra PLAN_CUENTAS.csv y genera balance de comprobacion y estados basicos.

Uso: python3 -I verificar_asientos.py [carpeta]
Salidas: ESTADOS.md, balance_comprobacion_<fecha>.csv
Sale con codigo 1 si falla cualquier verificacion.
Todos los importes: CLP enteros. Datos SINTETICOS.
"""
import csv, os, sys
from collections import defaultdict
from fractions import Fraction
from math import floor

AQUI = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
IVA = Fraction(19, 100)  # DL 825 art 14


def rhu(x):
    return floor(Fraction(x) + Fraction(1, 2))


def neto_de(bruto):
    return rhu(Fraction(bruto) / (1 + IVA))


errores = []


def err(m):
    errores.append(m)


# ---------- carga ----------
plan = {}
with open(os.path.join(AQUI, "PLAN_CUENTAS.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(f):
        plan[r["codigo"]] = r
lineas = []
with open(os.path.join(AQUI, "ASIENTOS.csv"), encoding="utf-8") as f:
    for i, r in enumerate(csv.DictReader(f), start=2):
        try:
            r["debe"] = int(r["debe"]); r["haber"] = int(r["haber"]); r["asiento"] = int(r["asiento"])
        except ValueError:
            err(f"fila {i}: importe no entero ({r['debe']},{r['haber']})"); continue
        r["_fila"] = i
        lineas.append(r)

# ---------- verificaciones ----------
por_asiento = defaultdict(list)
for l in lineas:
    por_asiento[l["asiento"]].append(l)
    if l["cuenta"] not in plan:
        err(f"fila {l['_fila']}: cuenta {l['cuenta']} inexistente en el plan")
    if l["debe"] < 0 or l["haber"] < 0:
        err(f"fila {l['_fila']}: importe negativo (use reversa, no negativos)")
    if l["debe"] and l["haber"]:
        err(f"fila {l['_fila']}: debe y haber en la misma linea")
    if not l["debe"] and not l["haber"]:
        err(f"fila {l['_fila']}: linea en cero")
for n, ls in por_asiento.items():
    d = sum(x["debe"] for x in ls); h = sum(x["haber"] for x in ls)
    if d != h:
        err(f"asiento {n} descuadrado: debe {d} haber {h}")
    if len({x["fecha"] for x in ls}) > 1:
        err(f"asiento {n} con fechas distintas")
    if len({x["escenario"] for x in ls}) > 1:
        err(f"asiento {n} mezcla escenarios")
    if len(ls) < 2:
        err(f"asiento {n} con una sola linea")
# secuencia sin huecos no exigida; unicidad ya garantizada por agrupacion.
tot_d = sum(l["debe"] for l in lineas); tot_h = sum(l["haber"] for l in lineas)
if tot_d != tot_h:
    err(f"libro descuadrado: {tot_d} vs {tot_h}")


def saldos(hasta, esc=("BASE",), desde="0000-00-00"):
    s = defaultdict(int)
    for l in lineas:
        if desde <= l["fecha"] <= hasta and l["escenario"] in esc:
            s[l["cuenta"]] += l["debe"] - l["haber"]
    return s


def tipo(c): return plan[c]["tipo"]


def resultado(s):
    ing = sum(-v for c, v in s.items() if tipo(c) == "Ingreso")
    gas = sum(v for c, v in s.items() if tipo(c) == "Gasto")
    return ing, gas, ing - gas


def fmt(n): return f"{n:,}".replace(",", ".")


out = []
w = out.append
w("# ESTADOS (generado por verificar_asientos.py)\n")
w("Datos SINTETICOS e hipoteticos; importes en CLP enteros, redondeo mitad hacia arriba. No son estados de ninguna empresa real.\n")
w(f"Verificaciones: {len(por_asiento)} asientos, {len(lineas)} lineas, total debe = total haber = {fmt(tot_d)}.\n")

VISTAS = [("2026-12-31", ("BASE",), "BASE"), ("2027-01-31", ("BASE",), "BASE"), ("2027-02-28", ("BASE", "FUTURO"), "BASE + FUTURO (PulgaMercado hipotetico)")]
for hasta, esc, nombre in VISTAS:
    s = saldos(hasta, esc)
    # balance de comprobacion
    fn = os.path.join(AQUI, f"balance_comprobacion_{hasta}.csv" if esc == ("BASE",) else f"balance_comprobacion_{hasta}_con_futuro.csv")
    with open(fn, "w", newline="", encoding="utf-8") as f:
        cw = csv.writer(f); cw.writerow(["cuenta", "nombre", "suma_debe", "suma_haber", "saldo_deudor", "saldo_acreedor"])
        sd = defaultdict(int); sh = defaultdict(int)
        for l in lineas:
            if l["fecha"] <= hasta and l["escenario"] in esc:
                sd[l["cuenta"]] += l["debe"]; sh[l["cuenta"]] += l["haber"]
        T = [0, 0, 0, 0]
        for c in sorted(set(sd) | set(sh)):
            net = sd[c] - sh[c]
            row = [c, plan[c]["nombre"], sd[c], sh[c], net if net > 0 else 0, -net if net < 0 else 0]
            cw.writerow(row)
            for k in range(4): T[k] += row[2 + k]
        cw.writerow(["", "TOTALES", *T])
        if T[0] != T[1] or T[2] != T[3]:
            err(f"balance de comprobacion {hasta} no cuadra {T}")
    ing, gas, res = resultado(s)
    activos = sum(v for c, v in s.items() if tipo(c) == "Activo")
    pasivos = -sum(v for c, v in s.items() if tipo(c) == "Pasivo")
    patr = -sum(v for c, v in s.items() if tipo(c) == "Patrimonio") + res
    if activos != pasivos + patr:
        err(f"balance {hasta}: A {activos} != P+Pat {pasivos + patr}")
    w(f"\n## Vista {nombre} al {hasta}\n")
    w(f"Balance de comprobacion: balance_comprobacion_{os.path.basename(fn).split('_',2)[2]}\n")
    w("### Estado de resultados acumulado (contable, base devengado)\n")
    w("| Concepto | CLP |\n|---|---:|")
    for c in sorted(s):
        if tipo(c) == "Ingreso":
            w(f"| {c} {plan[c]['nombre']} | {fmt(-s[c])} |")
    w(f"| **Ingresos netos** | **{fmt(ing)}** |")
    for c in sorted(s):
        if tipo(c) == "Gasto":
            w(f"| {c} {plan[c]['nombre']} | ({fmt(s[c])}) |")
    w(f"| **Gastos** | **({fmt(gas)})** |")
    w(f"| **Resultado contable** | **{fmt(res)}** |\n")
    w("### Balance\n")
    w("| Activo | CLP | Pasivo y patrimonio | CLP |\n|---|---:|---|---:|")
    A = [(c, v) for c, v in sorted(s.items()) if tipo(c) == "Activo" and v]
    P = [(c, -v) for c, v in sorted(s.items()) if tipo(c) == "Pasivo" and v] + \
        [(c, -v) for c, v in sorted(s.items()) if tipo(c) == "Patrimonio" and v] + [("Resultado", res)]
    for i in range(max(len(A), len(P))):
        a = f"{A[i][0]} {plan[A[i][0]]['nombre']}" if i < len(A) else ""
        av = fmt(A[i][1]) if i < len(A) else ""
        p = (f"{P[i][0]} {plan[P[i][0]]['nombre']}" if P[i][0] != "Resultado" else "Resultado del periodo") if i < len(P) else ""
        pv = fmt(P[i][1]) if i < len(P) else ""
        w(f"| {a} | {av} | {p} | {pv} |")
    w(f"| **Total activo** | **{fmt(activos)}** | **Total pasivo + patrimonio** | **{fmt(pasivos + patr)}** |\n")
    # cuatro magnitudes
    banco = s.get("1102", 0) + s.get("1101", 0)
    oblig = sum(-s.get(c, 0) for c in ("2101", "2103", "2105", "2106", "2109", "2110"))
    caja_disp = banco - oblig
    pasarela = s.get("1103", 0)
    terceros_pas = -s.get("2108", 0); terceros_act = s.get("1109", 0)
    w("### Magnitudes que NO deben confundirse\n")
    w("| Magnitud | CLP | Como se calcula |\n|---|---:|---|")
    w(f"| Resultado contable acumulado | {fmt(res)} | ingresos devengados netos - gastos devengados |")
    w(f"| Saldo bancario de la empresa (1102+1101) | {fmt(banco)} | libro de banco |")
    w(f"| Obligaciones exigibles a corto (2101,2103,2105,2106,2109,2110) | {fmt(oblig)} | pasivos que se pagaran con caja; NO incluye ingresos diferidos (servicio, no caja) ni prestamo del dueño |")
    w(f"| **Caja disponible** | **{fmt(caja_disp)}** | banco - obligaciones exigibles |")
    w(f"| Pasarela por liquidar (1103) | {fmt(pasarela)} | dinero de la empresa aun no abonado; no disponible hasta liquidarse |")
    w(f"| Dinero de terceros (2108 / 1109) | {fmt(terceros_pas)} / {fmt(terceros_act)} | NO es ingreso ni caja disponible de GENIO |")
    w(f"| Ingresos diferidos (2104) | {fmt(-s.get('2104', 0))} | cobrado, servicio por prestar: ni ingreso aun ni libre disposicion |")
    w(f"| Prestamo del dueño (2107) | {fmt(-s.get('2107', 0))} | deuda; no es ingreso |\n")
    if terceros_pas != terceros_act:
        err(f"{hasta}: dinero de terceros no cuadra con cuenta segregada {terceros_pas} vs {terceros_act}")

# flujo de caja mensual (banco 1102) BASE
w("\n## Flujo de caja mensual del banco (1102), escenario BASE\n")
w("| Mes | Entradas | Salidas | Variacion | Saldo final |\n|---|---:|---:|---:|---:|")
meses = sorted({l["fecha"][:7] for l in lineas if l["cuenta"] == "1102" and l["escenario"] == "BASE"})
acum = 0
for m in meses:
    e = sum(l["debe"] for l in lineas if l["cuenta"] == "1102" and l["escenario"] == "BASE" and l["fecha"][:7] == m)
    sl = sum(l["haber"] for l in lineas if l["cuenta"] == "1102" and l["escenario"] == "BASE" and l["fecha"][:7] == m)
    acum += e - sl
    w(f"| {m} | {fmt(e)} | {fmt(sl)} | {fmt(e - sl)} | {fmt(acum)} |")
w("\nNota: las entradas incluyen aportes del dueño y el prestamo (financiamiento), no solo ventas; el flujo no es resultado.\n")

# base tributaria ilustrativa Pro Pyme general FY2026
s26 = saldos("2026-12-31")
ing26, gas26, rc26 = resultado(s26)
if any(l["cuenta"] == "2101" and l["debe"] and l["fecha"] <= "2026-12-31" and l["escenario"] == "BASE" for l in lineas):
    err("supuesto de la base ilustrativa roto: hay pagos a proveedores antes del 31-dic")
dif = -s26.get("2104", 0)
cli_neto = neto_de(s26.get("1104", 0))
iva_en_2101 = sum(l["debe"] for l in lineas if l["cuenta"] == "1105" and l["fecha"] <= "2026-12-31"
                  and any(x["cuenta"] == "2101" and x["haber"] for x in por_asiento[l["asiento"]])
                  and not any(x["cuenta"] == "2102" and x["haber"] for x in por_asiento[l["asiento"]]))
prov_neto = -s26.get("2101", 0) - iva_en_2101
comis = -s26.get("2103", 0)
activo_fijo = sum(l["debe"] for l in lineas if l["cuenta"] == "1201" and l["fecha"] <= "2026-12-31")
depr = sum(l["debe"] for l in lineas if l["cuenta"] == "6103" and l["fecha"] <= "2026-12-31")
base = rc26 + dif - cli_neto + prov_neto + comis + depr - activo_fijo
w("\n## Base tributaria ILUSTRATIVA ejercicio 2026 (Pro Pyme general, ingresos percibidos y gastos pagados)\n")
w("**NO apta para declarar.** Regimen, tasas, tratamiento de gastos previos, del dominio anual, de la pasarela y de la comision de afiliados son NO VERIFICADOS o PENDIENTES; solo muestra como difiere de la contabilidad. Fuente del criterio: LIR art. 14 D) N 3 (ingresos percibidos, gastos pagados, depreciacion instantanea), BCN 2026-11-28.\n")
w("| Partida | CLP |\n|---|---:|")
w(f"| Resultado contable 2026 | {fmt(rc26)} |")
w(f"| + Ingresos diferidos (percibidos, aun no devengados) | {fmt(dif)} |")
w(f"| - Ventas a credito pendientes de cobro (neto de IVA) | ({fmt(cli_neto)}) |")
w(f"| + Gastos devengados no pagados (proveedores neto de IVA) | {fmt(prov_neto)} |")
w(f"| + Comisiones de afiliados devengadas no pagadas | {fmt(comis)} |")
w(f"| + Depreciacion contable | {fmt(depr)} |")
w(f"| - Depreciacion instantanea del equipo (costo neto) | ({fmt(activo_fijo)}) |")
w(f"| **Base imponible ilustrativa** | **{fmt(base)}** |")
w("\nContraste: el resultado contable 2026 y la base ilustrativa difieren porque la contabilidad usa devengo y la base Pro Pyme usa percibido/pagado y depreciacion instantanea. Una perdida tributaria (si la hay) y su uso futuro: NO VERIFICADO, consultar contador.\n")

open(os.path.join(AQUI, "ESTADOS.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
if errores:
    print("FALLAS:")
    for e in errores: print(" -", e)
    sys.exit(1)
print(f"OK: {len(por_asiento)} asientos cuadran; balance de comprobacion y balances cuadran; ESTADOS.md generado.")
