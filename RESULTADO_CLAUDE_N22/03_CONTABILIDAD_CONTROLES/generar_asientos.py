#!/usr/bin/env python3
"""Genera ASIENTOS.csv, pasarela_export.csv y banco_extracto.csv (datos SINTETICOS).

Todos los importes en CLP enteros. Redondeo: mitad hacia arriba (ROUND_HALF_UP) sobre fracciones exactas.
Parametros HIPOTETICOS (no son tarifas reales de ninguna pasarela ni cifras del fundador), salvo IVA.
"""
import csv, os
from fractions import Fraction
from math import floor

AQUI = os.path.dirname(os.path.abspath(__file__))

# ---------------- PARAMETROS ----------------
IVA = Fraction(19, 100)            # DL 825 art. 14 (tasa 19%), verificado en BCN 2026-11-28
PRECIO = 3000                      # CLP, SUPUESTO: precio con IVA incluido (pendiente decision del fundador)
COM_PASARELA = Fraction(35, 1000)  # HIPOTETICO 3,5% neto sobre bruto + IVA; tarifa real NO VERIFICADA
FEE_DISPUTA = 5000                 # HIPOTETICO, bruto con IVA incluido
COM_AFILIADO = 1000                # CLP segun modelo declarado (bruto; tratamiento tributario PENDIENTE)
# Retencion boleta de honorarios segun AÑO DE LA BOLETA (VERIFICADO SII, consulta 2026-11-28:
# https://www.sii.cl/destacados/boletas_honorarios/aumento_gradual.html y noticia 261225noti01smn.htm; Ley 21.133)
RET_HONORARIOS = {2026: Fraction(1525, 10000), 2027: Fraction(16, 100), 2028: Fraction(17, 100)}
BOLETA_ANIO = 2027                 # año de emision de la boleta del afiliado en el ejemplo
# NO VERIFICADO: que GENIO (Pro Pyme sin contabilidad completa) sea agente retenedor (LIR art. 74 N 2)
TC_REGISTRO = 950                  # CLP/USD HIPOTETICO a 2026-12-31 (real: Dolar observado Banco Central, NO consultado)
TC_PAGO = 962                      # CLP/USD HIPOTETICO a 2027-01-05
USD_CLOUD = Fraction(1240, 100)    # USD 12,40
VIDA_UTIL_MESES = 72               # HIPOTETICO; tabla SII de vida util NO VERIFICADA (sitio SII no accesible)
TARIFA_PM = Fraction(5, 100)       # HIPOTETICO 5% tarifa PulgaMercado (futuro)


def rhu(x):
    """Redondeo mitad hacia arriba de un Fraction/int a entero."""
    x = Fraction(x)
    return floor(x + Fraction(1, 2))


def neto_iva(bruto):
    n = rhu(Fraction(bruto) / (1 + IVA))
    return n, bruto - n


def com_pasarela(bruto):
    c = rhu(bruto * COM_PASARELA)
    i = rhu(c * IVA)
    return c, i


def prorrata(monto, dias, total):
    return rhu(Fraction(monto) * dias / total)


# ---------------- ESTRUCTURAS ----------------
E = []      # lineas: dict
PG = []     # movimientos pasarela
_n = [0]


def asiento(caso, fecha, glosa, lineas, esc="BASE", ref=""):
    """lineas = [(cuenta, debe, haber)]"""
    d = sum(l[1] for l in lineas)
    h = sum(l[2] for l in lineas)
    assert d == h, (caso, glosa, d, h)
    _n[0] += 1
    for c, de, ha in lineas:
        if de or ha:
            E.append(dict(caso=caso, asiento=_n[0], fecha=fecha, cuenta=c, debe=de, haber=ha,
                          glosa=glosa, escenario=esc, ref=ref))


def saldo(cuenta, hasta, esc=("BASE",)):
    s = 0
    for l in E:
        if l["cuenta"] == cuenta and l["fecha"] <= hasta and l["escenario"] in esc:
            s += l["debe"] - l["haber"]
    return s


def pg(id_tx, tipo, cliente, fecha, bruto, com, ivac, lote="", liq=""):
    neto = bruto - com - ivac
    PG.append(dict(id_tx=id_tx, tipo=tipo, cliente=cliente, fecha_evento=fecha, bruto=bruto,
                   comision=com, iva_comision=ivac, neto=neto, lote=lote, fecha_liq_declarada=liq,
                   estado="aprobado"))
    return neto


def cobro(caso, fecha, id_tx, cliente, tipo_venta, lote, liq, glosa_extra=""):
    """Cobro de 3.000 por pasarela. tipo_venta: 'sub' (diferido) o 'lic' (ingreso inmediato)."""
    nv, iv = neto_iva(PRECIO)
    c, ic = com_pasarela(PRECIO)
    neto = pg(id_tx, "cobro", cliente, fecha, PRECIO, c, ic, lote, liq)
    cred = ("2104", 0, nv) if tipo_venta == "sub" else ("4102", 0, nv)
    asiento(caso, fecha, f"Cobro {tipo_venta} cliente {cliente} neto de comision {glosa_extra}".strip(),
            [("1103", neto, 0), ("5102", c, 0), ("1105", ic, 0), cred, ("2102", 0, iv)], ref=id_tx)


# =================================================================
# C01 Aporte de capital (post-formalizacion; fecha hipotetica)
asiento("C01", "2026-12-01", "Aporte de capital del dueño (sin devolucion pactada)",
        [("1102", 200000, 0), ("3101", 0, 200000)], ref="BCO-APORTE")
# C02 Prestamo del dueño
asiento("C02", "2026-12-02", "Prestamo del dueño a la empresa (contrato escrito, devolvible)",
        [("1102", 50000, 0), ("2107", 0, 50000)], ref="BCO-PRESTAMO")
# C03 Gastos previos a formalizacion pagados por el dueño
asiento("C03", "2026-11-20", "Gastos previos a formalizacion pagados por el dueño con medios personales (respaldo: boletas/facturas)",
        [("6105", 30000, 0), ("2106", 0, 30000)], ref="DOC-PREV-01")
asiento("C03", "2026-12-05", "Reembolso al dueño de gastos previos (cuenta por pagar)",
        [("2106", 30000, 0), ("1102", 0, 30000)], ref="BCO-REEMB-DUENO")

# C04 Suscripcion pagada al inicio (cliente A) y devengo (prorrateo diario)
nv, iv = neto_iva(PRECIO)           # 2521 / 479
cobro("C04", "2026-12-10", "PG-0001", "A", "sub", "L-001", "2026-12-12", "(periodo 10-dic a 09-ene, 31 dias)")
asiento("C04", "2026-12-31", "Devengo suscripcion A: 22 de 31 dias (10 a 31-dic)",
        [("2104", prorrata(nv, 22, 31), 0), ("4101", 0, prorrata(nv, 22, 31))])
asiento("C04", "2027-01-09", "Devengo suscripcion A: saldo del periodo (9 dias)",
        [("2104", nv - prorrata(nv, 22, 31), 0), ("4101", 0, nv - prorrata(nv, 22, 31))])
# renovacion A
cobro("C04", "2027-01-10", "PG-0016", "A", "sub", "L-005", "2027-01-14", "(renovacion mes 2, periodo 10-ene a 09-feb)")
asiento("C04", "2027-01-31", "Devengo renovacion A: 22 de 31 dias (10 a 31-ene)",
        [("2104", prorrata(nv, 22, 31), 0), ("4101", 0, prorrata(nv, 22, 31))])

# C05 Cobro pendiente (acceso en gracia) y rechazado - cliente I
asiento("C05", "2027-01-10", "Renovacion cliente I con acceso en gracia (cobro pendiente; solo si se emite documento, DL 825 art 9)",
        [("1104", PRECIO, 0), ("2104", 0, nv), ("2102", 0, iv)], ref="PG-0017")
PG.append(dict(id_tx="PG-0017", tipo="cobro", cliente="I", fecha_evento="2027-01-10", bruto=0, comision=0,
               iva_comision=0, neto=0, lote="", fecha_liq_declarada="", estado="rechazado"))
asiento("C05", "2027-01-13", "Cobro de I rechazado y vencida la gracia: reversa de la venta (sin ingreso, sin IVA)",
        [("2104", nv, 0), ("2102", iv, 0), ("1104", 0, PRECIO)], ref="PG-0017")

# C06 Cancelacion con reembolso prorrateado (cliente B)
cobro("C06", "2026-12-15", "PG-0002", "B", "sub", "L-002", "2026-12-21", "(periodo 15-dic a 14-ene, 31 dias)")
ref_b = rhu(Fraction(PRECIO) * 21 / 31)             # 2032 bruto, 21 dias no usados
ref_nb, ref_ib = neto_iva(ref_b)                     # 1708 / 324
ing_b = nv - ref_nb                                  # 813 devengado por 10 dias usados
asiento("C06", "2026-12-25", "Cancelacion B: reembolso prorrateado por 21 dias no usados; nota de credito (DL 825 art 21)",
        [("2104", nv, 0), ("2102", ref_ib, 0), ("2105", 0, ref_b), ("4101", 0, ing_b)], ref="PG-0010")
neto = pg("PG-0010", "reembolso", "B", "2026-12-25", -ref_b, 0, 0, "L-003", "2026-12-29")
asiento("C06", "2026-12-25", "Ejecucion del reembolso B via pasarela (comision no devuelta, supuesto)",
        [("2105", ref_b, 0), ("1103", 0, ref_b)], ref="PG-0010")

# C07 Devolucion total (cliente C) y reversa de comision de afiliado no pagada
cobro("C07", "2026-12-18", "PG-0003", "C", "sub", "L-002", "2026-12-21", "(afiliado)")
asiento("C07", "2026-12-18", "Comision afiliado devengada por pago confirmado de C",
        [("5103", COM_AFILIADO, 0), ("2103", 0, COM_AFILIADO)], ref="AF-C")
pg("PG-0009", "reembolso", "C", "2026-12-19", -PRECIO, 0, 0, "L-002", "2026-12-21")
asiento("C07", "2026-12-19", "Devolucion total C en ventana de desistimiento: se reversa ingreso diferido e IVA; comision de pasarela NO se recupera (supuesto)",
        [("2104", nv, 0), ("2102", iv, 0), ("1103", 0, PRECIO)], ref="PG-0009")
asiento("C07", "2026-12-19", "Reversa de comision de afiliado C (no pagada)",
        [("2103", COM_AFILIADO, 0), ("5103", 0, COM_AFILIADO)], ref="AF-C")

# C08 Devolucion parcial (cliente D): rebaja de precio contra diferido
cobro("C08", "2026-12-20", "PG-0004", "D", "sub", "L-003", "2026-12-29", "(periodo 20-dic a 19-ene)")
rp = 1000
rpn, rpi = neto_iva(rp)  # 840 / 160
pg("PG-0011", "reembolso", "D", "2026-12-28", -rp, 0, 0, "L-004", "2026-12-31")
asiento("C08", "2026-12-28", "Devolucion parcial D (CLP 1.000 bruto): rebaja de precio contra diferido + nota de credito",
        [("2104", rpn, 0), ("2102", rpi, 0), ("1103", 0, rp)], ref="PG-0011")
dev_d = prorrata(nv - rpn, 12, 31)
asiento("C08", "2026-12-31", "Devengo suscripcion D: 12 de 31 dias sobre neto rebajado",
        [("2104", dev_d, 0), ("4101", 0, dev_d)])
asiento("C08", "2027-01-19", "Devengo suscripcion D: saldo del periodo",
        [("2104", nv - rpn - dev_d, 0), ("4101", 0, nv - rpn - dev_d)])

# C09 Contracargo perdido (cliente E), comision de afiliado ya pagada
cobro("C09", "2026-12-22", "PG-0005", "E", "sub", "L-003", "2026-12-29", "(afiliado; periodo 22-dic a 21-ene)")
asiento("C09", "2026-12-22", "Comision afiliado devengada por pago confirmado de E",
        [("5103", COM_AFILIADO, 0), ("2103", 0, COM_AFILIADO)], ref="AF-E")
dev_e = prorrata(nv, 10, 31)
asiento("C09", "2026-12-31", "Devengo suscripcion E: 10 de 31 dias",
        [("2104", dev_e, 0), ("4101", 0, dev_e)])
asiento("C09", "2027-01-21", "Devengo suscripcion E: saldo del periodo",
        [("2104", nv - dev_e, 0), ("4101", 0, nv - dev_e)])
pg("PG-0012", "contracargo", "E", "2027-01-25", -PRECIO, 0, 0, "L-006", "2027-01-29")
asiento("C09", "2027-01-25", "Contracargo E notificado: la pasarela retiene el bruto; queda en disputa por recuperar",
        [("1107", PRECIO, 0), ("1103", 0, PRECIO)], ref="PG-0012")
fn, fi = neto_iva(FEE_DISPUTA)
pg("PG-0013", "cargo_disputa", "E", "2027-01-25", 0, fn, fi, "L-006", "2027-01-29")
asiento("C09", "2027-01-25", "Cargo fijo por disputa (hipotetico, con IVA)",
        [("5104", fn, 0), ("1105", fi, 0), ("1103", 0, FEE_DISPUTA)], ref="PG-0013")
asiento("C09", "2027-01-28", "Disputa E perdida: se reconoce contra-ingreso e IVA (ajuste de IVA NO VERIFICADO: confirmar con contador)",
        [("4103", nv, 0), ("2102", iv, 0), ("1107", 0, PRECIO)], ref="PG-0012")

# C10 Contracargo ganado (cliente F)
cobro("C10", "2026-12-23", "PG-0006", "F", "sub", "L-003", "2026-12-29", "(periodo 23-dic a 22-ene)")
dev_f = prorrata(nv, 9, 31)
asiento("C10", "2026-12-31", "Devengo suscripcion F: 9 de 31 dias",
        [("2104", dev_f, 0), ("4101", 0, dev_f)])
pg("PG-0014", "contracargo", "F", "2027-01-12", -PRECIO, 0, 0, "L-006", "2027-01-29")
asiento("C10", "2027-01-12", "Contracargo F notificado: retencion por la pasarela",
        [("1107", PRECIO, 0), ("1103", 0, PRECIO)], ref="PG-0014")
asiento("C10", "2027-01-22", "Devengo suscripcion F: saldo del periodo (el servicio siguio prestado)",
        [("2104", nv - dev_f, 0), ("4101", 0, nv - dev_f)])
pg("PG-0015", "contracargo_ganado", "F", "2027-01-27", PRECIO, 0, 0, "L-006", "2027-01-29")
asiento("C10", "2027-01-27", "Disputa F ganada: la pasarela libera el monto retenido",
        [("1103", PRECIO, 0), ("1107", 0, PRECIO)], ref="PG-0015")

# C12 Licencias unicas (H con afiliado, G cerca del corte)
cobro("C12", "2026-12-24", "PG-0007", "H", "lic", "L-003", "2026-12-29", "(licencia unica, afiliado)")
asiento("C12", "2026-12-24", "Comision afiliado devengada por licencia H",
        [("5103", COM_AFILIADO, 0), ("2103", 0, COM_AFILIADO)], ref="AF-H")
cobro("C12", "2026-12-30", "PG-0008", "G", "lic", "L-004", "2026-12-31", "(licencia unica, cobro cercano al corte)")

# C11 Comision de afiliado: renovacion A devengada, pago, clawback E
asiento("C11", "2026-12-10", "Comision afiliado devengada por pago confirmado de A (mes 1)",
        [("5103", COM_AFILIADO, 0), ("2103", 0, COM_AFILIADO)], ref="AF-A1")
asiento("C11", "2027-01-10", "Comision afiliado devengada por renovacion de A (mes 2; primeros 3 meses = 1.000)",
        [("5103", COM_AFILIADO, 0), ("2103", 0, COM_AFILIADO)], ref="AF-A2")
bruto_pago = 4 * COM_AFILIADO
ret = rhu(bruto_pago * RET_HONORARIOS[BOLETA_ANIO])
asiento("C11", "2027-01-15", "Pago de comisiones A1 A2 H E tras ventana de reembolso; retencion boleta 2027 16% (SII verificado; obligacion de retener NO VERIFICADA, LIR art 74 N 2)",
        [("2103", bruto_pago, 0), ("2110", 0, ret), ("1102", 0, bruto_pago - ret)], ref="BCO-AFIL-0115")
asiento("C11", "2027-01-28", "Clawback comision E pagada: contracargo perdido; se compensara en proximos pagos",
        [("1108", COM_AFILIADO, 0), ("5103", 0, COM_AFILIADO)], ref="AF-E")

# C13 Venta a credito: lote de 10 licencias a empresa con factura, pago a 30 dias
lote_b = 100 * PRECIO
lnb, lib = neto_iva(lote_b)
asiento("C13", "2026-12-14", "Venta a credito: 100 licencias GENIO Personal a empresa revendedora, factura, pago a 30 dias",
        [("1104", lote_b, 0), ("4102", 0, lnb), ("2102", 0, lib)], ref="FAC-0001")
asiento("C13", "2027-01-13", "Cobro de factura FAC-0001 por transferencia",
        [("1102", lote_b, 0), ("1104", 0, lote_b)], ref="BCO-FAC-0001")

# C14 Cloud/API en USD. Variante A (BASE): GENIO contribuyente IVA => sujeto del impuesto (DL 825 art 11 e),
# servicio gravado (art 8 n N 3); emite Factura de Compra: debito y credito IVA, efecto neto 0 si hay derecho a credito.
usd_reg = rhu(USD_CLOUD * TC_REGISTRO)   # 11780
usd_pago = rhu(USD_CLOUD * TC_PAGO)      # 11929
iva_cl = rhu(usd_reg * IVA)              # 2238
asiento("C14", "2026-12-31", "Nube/API USD 12,40 a TC hipotetico 950 + Factura de Compra: IVA debito autodeclarado y credito (variante A: contribuyente IVA)",
        [("5101", usd_reg, 0), ("1105", iva_cl, 0), ("2101", 0, usd_reg), ("2102", 0, iva_cl)], ref="FC-CLOUD-01")
asiento("C14", "2027-01-05", "Pago USD 12,40 a TC hipotetico 962: perdida por diferencia de cambio (el IVA no se paga al proveedor)",
        [("2101", usd_reg, 0), ("6106", usd_pago - usd_reg, 0), ("1102", 0, usd_pago)], ref="BCO-CLOUD-01")
# Variante B (ALT): antes del inicio de actividades / no contribuyente: el proveedor recarga IVA (art 35 A) y es costo sin credito.
tot_b = usd_reg + iva_cl
pago_b = rhu(USD_CLOUD * (1 + IVA) * TC_PAGO)
asiento("C14B", "2026-12-31", "[ALT B] Nube/API con IVA recargado por proveedor extranjero (art 35 A), sin credito: todo es costo",
        [("5101", usd_reg, 0), ("6107", iva_cl, 0), ("2101", 0, tot_b)], esc="ALT_NUBE_SIN_CREDITO", ref="INV-CLOUD-01B")
asiento("C14B", "2027-01-05", "[ALT B] Pago USD 14,76 a TC 962",
        [("2101", tot_b, 0), ("6106", pago_b - tot_b, 0), ("1102", 0, pago_b)], esc="ALT_NUBE_SIN_CREDITO", ref="BCO-CLOUD-01B")

# C15 Dominio anual (IVA incluido 12.000 hipotetico)
dn, di = neto_iva(12000)
asiento("C15", "2026-12-05", "Dominio anual pagado (12 meses, dic-2026 a nov-2027), monto hipotetico con IVA",
        [("1106", dn, 0), ("1105", di, 0), ("1102", 0, 12000)], ref="DOC-DOMINIO")
am = rhu(Fraction(dn, 12))
asiento("C15", "2026-12-31", "Amortizacion mensual del dominio (1/12)",
        [("6101", am, 0), ("1106", 0, am)])
asiento("C15", "2027-01-31", "Amortizacion mensual del dominio (2/12)",
        [("6101", am, 0), ("1106", 0, am)])

# C16 Equipo computacional
en, ei = neto_iva(119000)
asiento("C16", "2026-12-08", "Compra de computador (119.000 hipotetico con IVA): activo fijo",
        [("1201", en, 0), ("1105", ei, 0), ("1102", 0, 119000)], ref="DOC-EQUIPO")
dep = rhu(Fraction(en, VIDA_UTIL_MESES))
asiento("C16", "2027-01-31", "Depreciacion lineal mensual (72 meses hipoteticos; inicia el mes siguiente a la compra)",
        [("6103", dep, 0), ("1202", 0, dep)])

# C17 Costos de operacion nacionales a credito
on, oi = neto_iva(10000)
asiento("C17", "2026-12-15", "Herramienta/hosting con factura nacional a credito (10.000 con IVA)",
        [("6104", on, 0), ("1105", oi, 0), ("2101", 0, 10000)], ref="FAC-PROV-01")
asiento("C17", "2027-01-14", "Pago factura proveedor FAC-PROV-01",
        [("2101", 10000, 0), ("1102", 0, 10000)], ref="BCO-PROV-01")

# C18 Retiros y separacion personal/empresa
asiento("C18", "2027-01-20", "Retiro del dueño (no es gasto ni sueldo)",
        [("3102", 20000, 0), ("1102", 0, 20000)], ref="BCO-RETIRO-01")
asiento("C18", "2027-01-22", "ERROR: gasto personal pagado con cuenta empresa registrado como gasto de operacion",
        [("6104", 7000, 0), ("1102", 0, 7000)], ref="BCO-PERS-01")
asiento("C18", "2027-01-25", "REVERSA del asiento del 22-ene (no se borra): gasto era personal",
        [("1102", 7000, 0), ("6104", 0, 7000)], ref="BCO-PERS-01")
asiento("C18", "2027-01-25", "Registro correcto: gasto personal pagado con cuenta empresa = retiro del dueño",
        [("3102", 7000, 0), ("1102", 0, 7000)], ref="BCO-PERS-01")

# C19 Liquidaciones de pasarela al banco (por lote)
LOTES = {"L-001": "2026-12-12", "L-002": "2026-12-21", "L-003": "2026-12-29", "L-004": "2027-01-04",
         "L-005": "2027-01-14", "L-006": "2027-01-30"}
LOTE_DECL = {"L-004": "2026-12-31"}   # pasarela declara 31-dic; el banco abona 4-ene (desfase de corte)
tot = {}
for m in PG:
    if m["lote"]:
        tot[m["lote"]] = tot.get(m["lote"], 0) + m["neto"]
for lote, fecha in LOTES.items():
    t = tot[lote]
    if t >= 0:
        asiento("C19", fecha, f"Liquidacion {lote}: abono de la pasarela al banco (neto de reembolsos/contracargos)",
                [("1102", t, 0), ("1103", 0, t)], ref=lote)
    else:
        asiento("C19", fecha, f"Liquidacion {lote}: la pasarela debita el banco por saldo negativo",
                [("1103", -t, 0), ("1102", 0, -t)], ref=lote)

# C20 IVA mensual: determinacion y pago (calculado sobre saldos acumulados)
def cierre_iva(caso, fecha, mes):
    deb = -saldo("2102", fecha)           # saldo acreedor
    cre = saldo("1105", fecha)
    if deb <= 0:
        print(f"AVISO IVA {mes}: debito neto {deb} <= 0; no se genera asiento de determinacion (credito {cre} se arrastra)")
        return
    # saldos acumulados menos lo ya cerrado: 2102/1105 se cierran a 0 en cada determinacion
    if deb >= cre:
        asiento(caso, fecha, f"Determinacion IVA {mes}: debito {deb} - credito {cre}",
                [("2102", deb, 0), ("1105", 0, cre), ("2109", 0, deb - cre)], ref=f"F29-{mes}")
    else:
        asiento(caso, fecha, f"Determinacion IVA {mes}: remanente de credito {cre - deb} (se arrastra)",
                [("2102", deb, 0), ("1105", 0, deb), ])

cierre_iva("C20", "2026-12-31", "2026-12")
p_dic = -saldo("2109", "2026-12-31")
asiento("C20", "2027-01-12", "Pago F29 de diciembre (fecha de pago ilustrativa; plazo legal NO VERIFICADO)",
        [("2109", p_dic, 0), ("1102", 0, p_dic)], ref="BCO-F29-2026-12")
cierre_iva("C20", "2027-01-31", "2027-01")

# C21 Retenciones pagadas? (pendiente: se declara en F29) -> solo se deja constancia, sin asiento

# C22 PulgaMercado FUTURO (escenario FUTURO; no mezclar con BASE)
def pm(f1, bruto, tag):
    t = rhu(bruto * TARIFA_PM)
    tn, ti = neto_iva(t)
    asiento("C22", f1, f"[FUTURO] Compra {tag} pagada por comprador a cuenta segregada: dinero de terceros",
            [("1109", bruto, 0), ("2108", 0, bruto)], esc="FUTURO", ref=f"PM-{tag}")
    asiento("C22", f1, f"[FUTURO] Tarifa GENIO {tag} (5% hipotetico con IVA): unico ingreso de GENIO",
            [("2108", t, 0), ("4104", 0, tn), ("2102", 0, ti)], esc="FUTURO", ref=f"PM-{tag}")
    return t
t1 = pm("2027-02-10", 10000, "01")
asiento("C22", "2027-02-12", "[FUTURO] Pago al vendedor del neto de su venta",
        [("2108", 10000 - t1, 0), ("1109", 0, 10000 - t1)], esc="FUTURO", ref="PM-01")
asiento("C22", "2027-02-12", "[FUTURO] Traspaso de la tarifa a la cuenta operativa",
        [("1102", t1, 0), ("1109", 0, t1)], esc="FUTURO", ref="PM-01")
t2 = pm("2027-02-20", 20000, "02")
asiento("C22", "2027-02-21", "[FUTURO] Traspaso de la tarifa a la cuenta operativa (el neto del vendedor sigue pendiente al corte)",
        [("1102", t2, 0), ("1109", 0, t2)], esc="FUTURO", ref="PM-02")

# ---------------- SALIDAS ----------------
E.sort(key=lambda l: (l["fecha"], l["asiento"]))
campos = ["caso", "asiento", "fecha", "cuenta", "debe", "haber", "glosa", "escenario", "ref"]
with open(os.path.join(AQUI, "ASIENTOS.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=campos)
    w.writeheader()
    w.writerows(E)

PG.sort(key=lambda m: (m["fecha_evento"], m["id_tx"]))
with open(os.path.join(AQUI, "pasarela_export.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(PG[0].keys()))
    w.writeheader()
    w.writerows(PG)

# Extracto bancario sintetico: lineas de 1102 escenario BASE (+ ref). L-004: abono en banco 2027-01-04
saldo_b = 0
with open(os.path.join(AQUI, "banco_extracto.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["fecha", "referencia", "cargo", "abono", "saldo"])
    for l in E:
        if l["cuenta"] == "1102" and l["escenario"] == "BASE":
            saldo_b += l["debe"] - l["haber"]
            w.writerow([l["fecha"], l["ref"], l["haber"], l["debe"], saldo_b])

with open(os.path.join(AQUI, "lotes_declarados.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["lote", "fecha_liq_declarada_pasarela", "fecha_abono_banco"])
    for k, v in LOTES.items():
        w.writerow([k, LOTE_DECL.get(k, v), v])
print("OK: lineas", len(E), "asientos", _n[0], "movimientos pasarela", len(PG))
