#!/usr/bin/env python3
"""Genera MODELO_FINANCIERO_base.xlsx (solo fórmulas de Excel) - Misión N22 Equipo C.
Uso: python3 gen_modelo.py   (luego recalcular con LibreOffice, ver README en INFORME)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L

OUT = "MODELO_FINANCIERO_base.xlsx"
NM = 24  # meses del horizonte
MC = [L(3 + i) for i in range(NM)]  # columnas C..Z

wb = Workbook()
BOLD = Font(bold=True)
BLUE = Font(color="0000CC")
HFILL = PatternFill("solid", fgColor="DDEBF7")
INFILL = PatternFill("solid", fgColor="FFF2CC")
WARN = PatternFill("solid", fgColor="F8CBAD")
NUM = '#,##0'
PCT = '0.0%'

# ---------------------------------------------------------------- Parametros
# (id, concepto, base, adverso, unidad, fuente/estado)
V = "VERIFICADO"
S = "SUPUESTO"
NV = "NO VERIFICADO (supuesto de trabajo)"
PF = "PROPUESTA DEL FUNDADOR (no compromiso)"
PAR = [
    ("#", "1. Precios, IVA y canal", None, None, None, None),
    ("precio_os", "Precio lista GENIO.OS por mes", 3000, None, "CLP/mes", PF),
    ("precio_p", "Precio lista GENIO Personal (compra única)", 3000, None, "CLP", PF),
    ("precio_final", "1 = precio de lista es PRECIO FINAL con IVA incluido; 0 = precio es NETO y se agrega IVA", 1, None, "switch 0/1", "PENDIENTE (decisión fundador)"),
    ("iva", "Tasa IVA Chile", 0.19, None, "fracción", V + ": DL 825 art. 14 (BCN idNorma=6369, obtxml), consulta 2026-11-28"),
    ("afecto", "1 = la venta está afecta a IVA (BASE); 0 = no afecta (solo aplicable si un contador confirma exención o exportación de servicios)", 1, None, "switch 0/1", "Base 1: el equipo tributario del director informa hecho gravado (DL 825 art. 2 N°2, definición amplia de servicio); no verificado por Equipo C contra texto. El valor 0 es NO VERIFICADO; PENDIENTE contador"),
    ("share_tienda", "Proporción de ventas por tienda móvil (resto: venta directa con pasarela)", 0.0, 0.5, "fracción", "SUPUESTO; canal no decidido; PENDIENTE verificar que se permita cobrar por la vía elegida"),
    ("tienda_pct", "Comisión tienda móvil sobre monto cobrado", 0.15, 0.30, "fracción", "Base 15%: VERIFICADO parcial: Apple Small Business Program (developer.apple.com/app-store/small-business-program, 2026-11-28; <=1 M USD) y Google Play suscripciones 15% / primeros 1 M USD (support.google.com/googleplay/android-developer/answer/112622, 2026-11-28; aplicabilidad a Chile y a compra única NO CONFIRMADA). Adverso 30%: tarifa estándar NO VERIFICADA en la fuente Apple consultada"),
    ("pasarela_pct", "Comisión pasarela de pago local (% sobre cobrado) - se declara NETA de IVA (el IVA de la comisión se suma según pas_iva_rec)", 0.035, 0.05, "fracción", NV + ": tarifa real depende de contrato; no consultada"),
    ("pasarela_fijo", "Cargo fijo pasarela por transacción", 0, 50, "CLP/tx", NV),
    ("fee_quien", "Quién asume cargos de plataforma/pasarela: 1 = GENIO (descontado de remesa); 2 = consumidor (recargo, GENIO neutral)", 1, None, "1 o 2", "PENDIENTE (decisión fundador)"),
    ("pas_iva_rec", "IVA de la comisión de pasarela es recuperable como crédito fiscal (1/0). 0 = costo: 105 pasa a 125 por 3.000", 0, None, "switch 0/1", "SUPUESTO conservador 0; PENDIENTE contador (depende del inicio de actividades y de la factura de la pasarela)"),
    ("tienda_iva", "Google/Apple aplican IVA 19% sobre su cuota de servicio (1/0): ocurre si el desarrollador no está registrado en IVA", 1, None, "switch 0/1", "VERIFICADO (Google): support.google.com/googleplay/android-developer/answer/138000, consulta 2026-11-28: en Chile el desarrollador debe determinar, cobrar y remesar el IVA de sus ventas y, si no está registrado, Google aplica 19% de IVA a su cuota. Apple: NO VERIFICADO. Base 1 = no registrado aún"),
    ("nube_sin_cred", "IVA de proveedores de nube/IA extranjeros sin crédito (1/0): antes del inicio de actividades el proveedor recarga IVA y es costo; con inicio, Factura de Compra con débito = crédito (0)", 1, None, "switch 0/1", "Informado por el equipo tributario del director; PENDIENTE contador. Efecto: +19% sobre los costos de nube (400 -> 476)"),
    ("cb_fee", "Cargo por contracargo (fraude) por caso", 5000, None, "CLP/caso", NV),
    ("#", "2. Estructura de clientes (sin doble conteo)", None, None, None, None),
    ("mix_os", "Proporción de clientes únicos que compran SOLO GENIO.OS", 0.65, None, "fracción", S),
    ("mix_p", "Proporción de clientes únicos que compran SOLO GENIO Personal", 0.30, None, "fracción", S),
    ("mix_both", "Proporción que compra AMBOS (derivada = 1 - solo OS - solo Personal; se cuenta 1 vez como cliente)", "=1-C{mix_os}-C{mix_p}", None, "fracción", "Fórmula"),
    ("share_ref", "Proporción de altas atribuibles a enlace directo de vendedor (referidas). El resto NO genera comisión", 0.40, 0.70, "fracción", S + " (no se supone 100% referido)"),
    ("#", "3. Comisión de afiliado (regla propuesta)", None, None, None, None),
    ("com_t1", "Comisión por pago confirmado, meses pagados 1..n", 1000, None, "CLP/pago", PF),
    ("n_t1", "Número de meses PAGADOS con comisión alta", 3, None, "meses", PF),
    ("com_t2", "Comisión por pago confirmado después de n meses pagados", 500, None, "CLP/pago", PF + " (1/6 del precio)"),
    ("com_p", "Comisión venta única Personal atribuida directamente", 1000, None, "CLP", PF),
    ("clawback", "1 = la comisión se revierte si hay reembolso/contracargo; 0 = se paga igualmente", 1, None, "switch 0/1", "RECOMENDACIÓN (pendiente decidir)"),
    ("#", "4. Dinámica de clientes (mensual)", None, None, None, None),
    ("churn_ref", "Cancelación voluntaria mensual, cohorte referida OS", 0.08, 0.14, "fracción/mes", S),
    ("churn_nr", "Cancelación voluntaria mensual, cohorte NO referida OS", 0.05, 0.10, "fracción/mes", S),
    ("impago", "Impago mensual (fallo de cobro, pausa involuntaria)", 0.02, 0.05, "fracción/mes", S),
    ("react", "Reactivación: fracción de los impagos del mes anterior que vuelve a pagar", 0.30, 0.10, "fracción", S + ". Regla: reactivados NO reinician el contador de meses pagados (se tratan como tramo 500)"),
    ("refund_os", "Reembolso OS (fracción de altas, mes del alta)", 0.04, 0.12, "fracción", S),
    ("refund_p", "Reembolso Personal (fracción de ventas)", 0.04, 0.12, "fracción", S),
    ("fraud", "Contracargo/fraude (fracción de altas y ventas)", 0.005, 0.03, "fracción", S),
    ("desc_share", "Fracción de clientes OS con descuento", 0.10, 0.25, "fracción", S),
    ("desc_pct", "Descuento medio sobre precio lista", 0.20, 0.30, "fracción", S + " (comisión NO se reduce con descuento)"),
    ("rampa", "Rampa de captación: meses hasta alcanzar la tasa plena de altas (altas del mes t = tasa x min(1, t/rampa))", 6, 9, "meses", S + " (el N del mes 12 se alcanza con esta rampa)"),
    ("share_trial", "Fracción de altas OS que provienen de una prueba gratuita", 0.50, 0.50, "fracción", S),
    ("conv_prueba", "Conversión prueba -> pago", 0.15, 0.08, "fracción", S),
    ("abuso_prueba", "Factor de abuso (cuentas múltiples) sobre usuarios de prueba", 1, 2, "x", S),
    ("dias_prueba", "Días de uso real por semana de prueba (propuesta: máx. 2)", 1, 2, "días/sem", PF + " (máx 2); uso medio supuesto"),
    ("sem_prueba", "Semanas de duración de la prueba", 4, 6, "semanas", "SUPUESTO; PENDIENTE (regla de inicio/fin no decidida)"),
    ("#", "5. Costos variables", None, None, None, None),
    ("costo_os", "Costo IA/cloud por usuario OS de pago activo y mes", 400, None, "CLP/mes", NV + ". No se asume cloud gratis ilimitado"),
    ("costo_dia", "Costo IA/cloud por día de uso de un usuario de prueba", 25, None, "CLP/día", NV),
    ("ratio_gratis", "Usuarios gratuitos activos por usuario OS de pago", 2, 5, "x", S),
    ("costo_gratis", "Costo IA/cloud por usuario gratuito y mes", 30, None, "CLP/mes", NV),
    ("costo_pers", "Costo de infraestructura por propietario Personal y mes (licencias/actualizaciones)", 15, None, "CLP/mes", NV + " (claves y APIs las paga el comprador)"),
    ("cost_mult", "Multiplicador de costo IA/cloud", 1, 2, "x", "Escenario"),
    ("sop_os", "Soporte por cliente OS activo y mes", 120, None, "CLP/mes", S),
    ("sop_p_alta", "Soporte de alta por licencia Personal nueva", 400, None, "CLP", S),
    ("sop_p_mes", "Soporte por propietario Personal y mes", 10, None, "CLP/mes", S),
    ("sop_mult", "Multiplicador de soporte", 1, 1.5, "x", "Escenario"),
    ("#", "6. Costos fijos, impuestos, reserva y caja", None, None, None, None),
    ("host_base", "Hosting fijo base", 25000, None, "CLP/mes", NV),
    ("host_step", "Hosting adicional por cada tramo de clientes únicos", 40000, None, "CLP/mes por tramo", NV),
    ("step_size", "Tamaño del tramo de hosting", 1000, None, "clientes únicos", S),
    ("asesoria", "Asesoría contable mensual", 60000, None, "CLP/mes", NV + " (honorarios no consultados)"),
    ("otros_fijos", "Otros costos fijos (dominio, herramientas, seguros)", 20000, None, "CLP/mes", S),
    ("fixed_mult", "Multiplicador de costos fijos", 1, 1.3, "x", "Escenario"),
    ("inversion", "Costo inicial (mes 1: constitución, marca, puesta en marcha)", 500000, None, "CLP", NV + "; PENDIENTE"),
    ("caja_ini", "Caja inicial / aporte del fundador", 0, None, "CLP", "SUPUESTO: 0 para medir necesidad de financiamiento"),
    ("reserva", "Reserva sobre ingreso neto (contingencias, reembolsos)", 0.10, None, "fracción", "RECOMENDACIÓN; PENDIENTE"),
    ("renta", "Provisión de impuesto a la renta sobre resultado positivo", 0.0, None, "fracción", "PENDIENTE: régimen no confirmado; se deja 0 y no se modela"),
    ("cred_iva", "Fracción de costos fijos con IVA crédito recuperable", 0.0, None, "fracción", "SUPUESTO conservador 0; PENDIENTE contador"),
    ("#", "7. Estructura de reparto propuesta (por 3.000)", None, None, None, None),
    ("obj_fund", "Objetivo fundador", 1000, None, "CLP", PF),
    ("obj_op", "Objetivo operación GENIO (incluye impuestos/cargos cuando alcance)", 1000, None, "CLP", PF),
    ("obj_vend", "Objetivo vendedor", 1000, None, "CLP", PF),
    ("#", "8. Selector de escenario para la hoja Mensual", None, None, None, None),
    ("esc_N", "Clientes únicos de pago objetivo al cierre del mes 12 (hoja Mensual)", 1000, None, "clientes", "Entrada editable (0, 50, 1000, 2000, 10000...)"),
    ("esc_modo", "0 = parámetros Base; 1 = parámetros Adversos (columna D)", 0, None, "switch 0/1", "Entrada editable"),
    ("#", "9. Derivados (fórmulas)", None, None, None, None),
    ("iva_ef", "IVA efectivo = afecto x tasa", "=C{afecto}*C{iva}", None, "fracción", "Fórmula"),
    ("lista_os", "Monto cobrado al cliente OS (con IVA) a precio de lista", "=IF(C{precio_final}=1,C{precio_os},ROUND(C{precio_os}*(1+C{iva_ef}),0))", None, "CLP", "Fórmula; ROUND a CLP entero"),
    ("lista_p", "Monto cobrado al cliente Personal (con IVA)", "=IF(C{precio_final}=1,C{precio_p},ROUND(C{precio_p}*(1+C{iva_ef}),0))", None, "CLP", "Fórmula"),
    ("asume", "1 si GENIO asume cargos de plataforma", "=IF(C{fee_quien}=1,1,0)", None, "switch", "Fórmula"),
    ("k_pas", "Recargo por IVA no recuperable de pasarela = iva_ef x (1 - pas_iva_rec)", "=C{iva_ef}*(1-C{pas_iva_rec})", None, "fracción", "Fórmula"),
    ("k_nube", "Recargo por IVA de nube sin crédito = iva_ef x nube_sin_cred", "=C{iva_ef}*C{nube_sin_cred}", None, "fracción", "Fórmula"),
    ("costo_os_ef", "Costo IA/cloud OS efectivo con IVA de nube", "=C{costo_os}*(1+C{k_nube})", None, "CLP/mes", "Fórmula (sin redondear; se redondea al agregar)"),
    ("costo_gratis_ef", "Costo gratuito efectivo con IVA de nube", "=C{costo_gratis}*(1+C{k_nube})", None, "CLP/mes", "Fórmula"),
    ("costo_dia_ef", "Costo por día de prueba efectivo con IVA de nube", "=C{costo_dia}*(1+C{k_nube})", None, "CLP/día", "Fórmula"),
    ("costo_pers_ef", "Costo infra Personal efectivo con IVA de nube", "=C{costo_pers}*(1+C{k_nube})", None, "CLP/mes", "Fórmula"),
    ("pas_pct_ef", "Comisión pasarela efectiva (con IVA no recuperable), base", "=C{pasarela_pct}*(1+C{k_pas})", None, "fracción", "Fórmula"),
    ("pas_fijo_ef", "Cargo fijo pasarela efectivo, base", "=C{pasarela_fijo}*(1+C{k_pas})", None, "CLP/tx", "Fórmula"),
    ("tienda_pct_ef", "Cuota de tienda efectiva (con IVA sobre cuota), base", "=C{tienda_pct}*(1+C{iva_ef}*C{tienda_iva})", None, "fracción", "Fórmula"),
]

wsP = wb.active
wsP.title = "Parametros"
wsP["A1"] = "PARÁMETROS (todas las entradas editables en amarillo; Adverso = columna D, usado en hojas Adv_* y modo=1). Redondeo: todo importe en CLP usa ROUND(x,0) (mitad hacia arriba); clientes se mantienen fraccionarios."
wsP["A1"].font = BOLD
wsP["A2"] = "Estados: VERIFICADO (fuente oficial consultada) / SUPUESTO / NO VERIFICADO / PENDIENTE (decisión o verificación profesional). Nada aquí es dictamen legal ni tarifa aprobada."
for i, h in enumerate(["ID", "Concepto", "Base", "Adverso", "Unidad", "Fuente / estado"]):
    c = wsP.cell(row=4, column=1 + i, value=h); c.font = BOLD; c.fill = HFILL
PR = {}
r = 5
for it in PAR:
    if it[0] == "#":
        r += 1
        wsP.cell(row=r, column=2, value=it[1]).font = BOLD
        r += 1
        continue
    PR[it[0]] = r
    r += 1
r = 5
for it in PAR:
    if it[0] == "#":
        r += 2
        continue
    pid, con, base, adv, uni, src = it
    wsP.cell(row=r, column=1, value=pid)
    wsP.cell(row=r, column=2, value=con)
    if isinstance(base, str) and base.startswith("="):
        f = base
        for k, v in PR.items():
            f = f.replace("C{%s}" % k, "C%d" % v)
        cb = wsP.cell(row=r, column=3, value=f)
    else:
        cb = wsP.cell(row=r, column=3, value=base)
        cb.fill = INFILL; cb.font = BLUE
    if adv is not None:
        ca = wsP.cell(row=r, column=4, value=adv); ca.fill = INFILL; ca.font = BLUE
    wsP.cell(row=r, column=5, value=uni)
    wsP.cell(row=r, column=6, value=src)
    if isinstance(base, float) and base < 1 and uni and "fracci" in uni:
        cb.number_format = '0.0%'
        if adv is not None: ca.number_format = '0.0%'
    else:
        cb.number_format = '#,##0.##'
    if "NO VERIFICADO" in src or "PENDIENTE" in src:
        wsP.cell(row=r, column=6).fill = WARN
    r += 1
wsP.column_dimensions["A"].width = 14
wsP.column_dimensions["B"].width = 80
wsP.column_dimensions["C"].width = 12
wsP.column_dimensions["D"].width = 12
wsP.column_dimensions["E"].width = 18
wsP.column_dimensions["F"].width = 90
wsP.freeze_panes = "C5"


def P(n, adv=False):
    return "Parametros!$%s$%d" % ("D" if adv else "C", PR[n])


DUAL = ["rampa", "share_tienda", "tienda_pct", "pasarela_pct", "pasarela_fijo", "share_ref", "churn_ref", "churn_nr",
        "impago", "react", "refund_os", "refund_p", "fraud", "desc_share", "desc_pct", "share_trial",
        "conv_prueba", "abuso_prueba", "dias_prueba", "sem_prueba", "ratio_gratis", "cost_mult", "sop_mult",
        "fixed_mult"]
SINGLE = ["iva_ef", "lista_os", "lista_p", "asume", "mix_os", "mix_p", "mix_both", "com_t1", "n_t1", "com_t2", "com_p",
          "clawback", "costo_os_ef", "costo_dia_ef", "costo_gratis_ef", "costo_pers_ef", "k_pas", "tienda_iva", "sop_os", "sop_p_alta", "sop_p_mes",
          "host_base", "host_step", "step_size", "asesoria", "otros_fijos", "inversion", "caja_ini", "reserva",
          "renta", "cred_iva", "cb_fee"]


# ---------------------------------------------------------------- Motor mensual
def build_engine(name, N_expr, mode_expr, titulo):
    ws = wb.create_sheet(name)
    ws["A1"] = titulo
    ws["A1"].font = BOLD
    ws["A2"] = "Panel local (col B) -> motor mensual abajo. Importes CLP con ROUND(,0). N = clientes únicos de pago objetivo al cierre del mes 12 (altas mensuales constantes calculadas para alcanzarlo; se continúa con la misma tasa de altas hasta el mes 24)."
    pn = {}
    rr = 3

    def panel(key, label, formula, fmt=None):
        nonlocal rr
        ws.cell(row=rr, column=1, value=label)
        c = ws.cell(row=rr, column=2, value=formula)
        if fmt: c.number_format = fmt
        pn[key] = "$B$%d" % rr
        rr += 1

    panel("mode", "Modo (0 base / 1 adverso)", mode_expr)
    panel("N", "N clientes únicos de pago objetivo (mes 12)", N_expr, NUM)
    for k in DUAL:
        panel(k, "param: " + k, "=IF(%s=1,%s,%s)" % (pn["mode"], P(k, True), P(k)), '#,##0.###')
    for k in SINGLE:
        pn[k] = P(k)
    panel("fee_pct", "Comisión plataforma efectiva (mezcla tienda/pasarela)", "=%s*%s*(1+%s*%s)+(1-%s)*%s*(1+%s)" % (pn["share_tienda"], pn["tienda_pct"], pn["iva_ef"], pn["tienda_iva"], pn["share_tienda"], pn["pasarela_pct"], pn["k_pas"]), '0.0000')
    panel("fee_fijo", "Cargo fijo efectivo por transacción", "=(1-%s)*%s*(1+%s)" % (pn["share_tienda"], pn["pasarela_fijo"], pn["k_pas"]), '#,##0.##')
    panel("cobrado_os", "Cobrado medio por cliente OS/mes con descuento (con IVA)", "=ROUND(%s*(1-%s*%s),0)" % (pn["lista_os"], pn["desc_share"], pn["desc_pct"]), NUM)
    panel("neto_os", "Neto OS por cobro (sin IVA)", "=ROUND(%s/(1+%s),0)" % (pn["cobrado_os"], pn["iva_ef"]), NUM)
    panel("s_ref", "Supervivencia mensual referida (1-churn-impago)", "=1-%s-%s" % (pn["churn_ref"], pn["impago"]), '0.0000')
    panel("s_nr", "Supervivencia mensual no referida", "=1-%s-%s" % (pn["churn_nr"], pn["impago"]), '0.0000')
    panel("acc_ref", "Factor de acumulación 12 meses referida (con rampa) = SUMPRODUCT(g(t), s^(12-t))", "=SUMPRODUCT($C$47:$N$47,%s^(12-$C$48:$N$48))" % pn["s_ref"], '0.0000')
    panel("acc_nr", "Factor de acumulación 12 meses no referida (con rampa)", "=SUMPRODUCT($C$47:$N$47,%s^(12-$C$48:$N$48))" % pn["s_nr"], '0.0000')
    panel("acc_lic", "Suma de g(t) meses 1..12 (licencias Personal)", "=SUM($C$47:$N$47)", '0.0000')
    panel("netfac", "Fracción de altas que no se reembolsa ni es fraude (OS)", "=1-%s-%s" % (pn["refund_os"], pn["fraud"]), '0.0000')
    panel("t_os", "Clientes OS objetivo al mes 12", "=%s*(%s+%s)" % (pn["N"], pn["mix_os"], pn["mix_both"]), '#,##0.##')
    panel("t_p", "Propietarios Personal objetivo al mes 12", "=%s*(%s+%s)" % (pn["N"], pn["mix_p"], pn["mix_both"]), '#,##0.##')
    panel("a_os", "Altas brutas OS por mes", "=IF(%s=0,0,%s/(%s*(%s*%s+(1-%s)*%s)))" % (pn["N"], pn["t_os"], pn["netfac"], pn["share_ref"], pn["acc_ref"], pn["share_ref"], pn["acc_nr"]), '#,##0.####')
    panel("lic_m", "Ventas brutas de licencia Personal por mes", "=IF(%s=0,0,%s/(%s*(1-%s-%s)))" % (pn["N"], pn["t_p"], pn["acc_lic"], pn["refund_p"], pn["fraud"]), '#,##0.####')
    panel("f_ov", "Fracción de propietarios Personal que también tiene OS (evita doble conteo)", "=IF((%s+%s)=0,0,%s/(%s+%s))" % (pn["mix_p"], pn["mix_both"], pn["mix_both"], pn["mix_p"], pn["mix_both"]), '0.0000')
    panel("c_trial", "Costo por usuario de prueba (días/sem x semanas x costo/día x mult)", "=%s*%s*%s*%s" % (pn["dias_prueba"], pn["sem_prueba"], pn["costo_dia_ef"], pn["cost_mult"]), '#,##0.##')
    panel_end = rr

    TH = 48
    assert panel_end <= 46, panel_end
    GR = TH - 1
    ws.cell(row=GR, column=1, value="Factor de rampa de altas g(t) = min(1, t/rampa)")
    for i, c in enumerate(MC):
        ws.cell(row=GR, column=3 + i, value="=MIN(1,%d/%s)" % (i + 1, pn["rampa"])).number_format = "0.000"
    ws.cell(row=TH, column=1, value="Mes").font = BOLD
    ws.cell(row=TH, column=2, value="Total/Fin").font = BOLD
    for i, c in enumerate(MC):
        ws.cell(row=TH, column=3 + i, value=i + 1).font = BOLD

    rows = []  # (name,label,fn,tot,fmt)

    def add(nm, label, fn, tot="sum", fmt=NUM):
        rows.append((nm, label, fn, tot, fmt))

    def sec(label):
        rows.append((None, label, None, None, None))

    RW = {}

    def X(n, c): return "%s%d" % (c, RW[n])
    def pv(n, pc): return X(n, pc) if pc else "0"
    p = pn

    sec("GENIO.OS - altas y cohortes")
    add("a_tot", "Altas brutas OS del mes = tasa plena x g(t)", lambda c, pc, ppc, t: "=%s*%s%d" % (p["a_os"], c, GR), "sum", '#,##0.00')
    add("a_ref", "Altas brutas referidas", lambda c, pc, ppc, t: "=%s*%s" % (X("a_tot", c), p["share_ref"]), "sum", '#,##0.00')
    add("a_nr", "Altas brutas no referidas", lambda c, pc, ppc, t: "=%s*(1-%s)" % (X("a_tot", c), p["share_ref"]), "sum", '#,##0.00')
    add("refund_n", "Reembolsos (altas devueltas)", lambda c, pc, ppc, t: "=%s*%s" % (X("a_tot", c), p["refund_os"]), "sum", '#,##0.00')
    add("fraud_n", "Contracargos/fraude (altas)", lambda c, pc, ppc, t: "=%s*%s" % (X("a_tot", c), p["fraud"]), "sum", '#,##0.00')
    add("an_ref", "Altas netas referidas (pagan y se quedan)", lambda c, pc, ppc, t: "=%s*%s" % (X("a_ref", c), p["netfac"]), "sum", '#,##0.00')
    add("an_nr", "Altas netas no referidas", lambda c, pc, ppc, t: "=%s*%s" % (X("a_nr", c), p["netfac"]), "sum", '#,##0.00')
    add("canc_ref", "Cancelaciones referidas", lambda c, pc, ppc, t: "=%s*%s" % (pv("stock_ref", pc), p["churn_ref"]), "sum", '#,##0.00')
    add("imp_ref", "Impagos referidos", lambda c, pc, ppc, t: "=%s*%s" % (pv("stock_ref", pc), p["impago"]), "sum", '#,##0.00')
    add("react_ref", "Reactivaciones referidas", lambda c, pc, ppc, t: "=%s*%s" % (p["react"], pv("imp_ref", pc)), "sum", '#,##0.00')
    add("stock_ref", "Suscriptores referidos activos que pagan", lambda c, pc, ppc, t: "=%s-%s-%s+%s+%s" % (pv("stock_ref", pc), X("canc_ref", c), X("imp_ref", c), X("react_ref", c), X("an_ref", c)), "last", '#,##0.00')
    add("t1_ref", "  de ellos en tramo 1 (meses pagados 1..3)", lambda c, pc, ppc, t: "=" + X("an_ref", c) + ("" if t == 1 else "+%s*%s" % (X("an_ref", pc), p["s_ref"])) + ("" if t < 3 else "+%s*%s^2" % (X("an_ref", ppc), p["s_ref"])), "last", '#,##0.00')
    add("t2_ref", "  de ellos en tramo 2 (>3 meses pagados, incl. reactivados)", lambda c, pc, ppc, t: "=%s-%s" % (X("stock_ref", c), X("t1_ref", c)), "last", '#,##0.00')
    add("canc_nr", "Cancelaciones no referidas", lambda c, pc, ppc, t: "=%s*%s" % (pv("stock_nr", pc), p["churn_nr"]), "sum", '#,##0.00')
    add("imp_nr", "Impagos no referidos", lambda c, pc, ppc, t: "=%s*%s" % (pv("stock_nr", pc), p["impago"]), "sum", '#,##0.00')
    add("react_nr", "Reactivaciones no referidas", lambda c, pc, ppc, t: "=%s*%s" % (p["react"], pv("imp_nr", pc)), "sum", '#,##0.00')
    add("stock_nr", "Suscriptores no referidos activos que pagan", lambda c, pc, ppc, t: "=%s-%s-%s+%s+%s" % (pv("stock_nr", pc), X("canc_nr", c), X("imp_nr", c), X("react_nr", c), X("an_nr", c)), "last", '#,##0.00')
    add("S", "Suscriptores OS que pagan este mes (total)", lambda c, pc, ppc, t: "=%s+%s" % (X("stock_ref", c), X("stock_nr", c)), "last", '#,##0.00')
    add("trials", "Usuarios de prueba del mes (altas por prueba / conversión x abuso)", lambda c, pc, ppc, t: "=%s*%s/%s*%s" % (X("a_tot", c), p["share_trial"], p["conv_prueba"], p["abuso_prueba"]), "sum", '#,##0.00')
    add("free", "Usuarios gratuitos activos", lambda c, pc, ppc, t: "=%s*%s" % (X("S", c), p["ratio_gratis"]), "last", '#,##0.00')
    add("chg_n", "Nº de cobros (suscriptores + altas luego devueltas/contracargadas)", lambda c, pc, ppc, t: "=%s+%s+%s" % (X("S", c), X("refund_n", c), X("fraud_n", c)), "sum", '#,##0.00')
    sec("GENIO.OS - dinero (CLP)")
    add("os_cargos", "Cobrado bruto incl. IVA", lambda c, pc, ppc, t: "=ROUND(%s*%s,0)" % (X("chg_n", c), p["cobrado_os"]))
    add("os_reemb", "(-) Reembolsos", lambda c, pc, ppc, t: "=ROUND(%s*%s,0)" % (X("refund_n", c), p["cobrado_os"]))
    add("os_contra", "(-) Contracargos", lambda c, pc, ppc, t: "=ROUND(%s*%s,0)" % (X("fraud_n", c), p["cobrado_os"]))
    add("os_cash", "Cobrado neto de devoluciones incl. IVA", lambda c, pc, ppc, t: "=%s-%s-%s" % (X("os_cargos", c), X("os_reemb", c), X("os_contra", c)))
    add("os_neto", "Ingreso neto sin IVA", lambda c, pc, ppc, t: "=ROUND(%s/(1+%s),0)" % (X("os_cash", c), p["iva_ef"]))
    add("os_iva", "IVA débito", lambda c, pc, ppc, t: "=%s-%s" % (X("os_cash", c), X("os_neto", c)))
    add("os_fee", "Cargos plataforma/pasarela asumidos por GENIO (sobre cobrado bruto, no reembolsables)", lambda c, pc, ppc, t: "=ROUND(%s*(%s*%s+%s*%s),0)" % (p["asume"], X("os_cargos", c), p["fee_pct"], X("chg_n", c), p["fee_fijo"]))
    add("os_cbfee", "Cargo por contracargo", lambda c, pc, ppc, t: "=ROUND(%s*%s,0)" % (X("fraud_n", c), p["cb_fee"]))
    add("os_com", "Comisión afiliado OS (1.000 x tramo1 + 500 x tramo2)", lambda c, pc, ppc, t: "=ROUND(%s*%s+%s*%s+(1-%s)*%s*(%s+%s)*%s,0)" % (p["com_t1"], X("t1_ref", c), p["com_t2"], X("t2_ref", c), p["clawback"], X("a_ref", c), p["refund_os"], p["fraud"], p["com_t1"]))
    add("os_cloud", "Costo IA/cloud (pago + prueba + gratuitos)", lambda c, pc, ppc, t: "=ROUND((%s*%s+%s*%s)*%s+%s*%s,0)" % (X("S", c), p["costo_os_ef"], X("free", c), p["costo_gratis_ef"], p["cost_mult"], X("trials", c), p["c_trial"]))
    add("os_sop", "Soporte OS", lambda c, pc, ppc, t: "=ROUND(%s*%s*%s,0)" % (X("S", c), p["sop_os"], p["sop_mult"]))
    sec("GENIO Personal (compra única)")
    add("l_bruto", "Ventas brutas de licencia = tasa plena x g(t)", lambda c, pc, ppc, t: "=%s*%s%d" % (p["lic_m"], c, GR), "sum", '#,##0.00')
    add("l_lost", "Licencias reembolsadas o contracargadas", lambda c, pc, ppc, t: "=%s*(%s+%s)" % (X("l_bruto", c), p["refund_p"], p["fraud"]), "sum", '#,##0.00')
    add("l_net", "Licencias netas vendidas", lambda c, pc, ppc, t: "=%s-%s" % (X("l_bruto", c), X("l_lost", c)), "sum", '#,##0.00')
    add("l_net_ref", "  de ellas referidas", lambda c, pc, ppc, t: "=%s*%s" % (X("l_net", c), p["share_ref"]), "sum", '#,##0.00')
    add("owners", "Propietarios Personal acumulados", lambda c, pc, ppc, t: "=%s+%s" % (pv("owners", pc), X("l_net", c)), "last", '#,##0.00')
    add("p_cargos", "Cobrado bruto incl. IVA", lambda c, pc, ppc, t: "=ROUND(%s*%s,0)" % (X("l_bruto", c), p["lista_p"]))
    add("p_reemb", "(-) Reembolsos", lambda c, pc, ppc, t: "=ROUND(%s*%s*%s,0)" % (X("l_bruto", c), p["refund_p"], p["lista_p"]))
    add("p_contra", "(-) Contracargos", lambda c, pc, ppc, t: "=ROUND(%s*%s*%s,0)" % (X("l_bruto", c), p["fraud"], p["lista_p"]))
    add("p_cash", "Cobrado neto incl. IVA", lambda c, pc, ppc, t: "=%s-%s-%s" % (X("p_cargos", c), X("p_reemb", c), X("p_contra", c)))
    add("p_neto", "Ingreso neto sin IVA", lambda c, pc, ppc, t: "=ROUND(%s/(1+%s),0)" % (X("p_cash", c), p["iva_ef"]))
    add("p_iva", "IVA débito", lambda c, pc, ppc, t: "=%s-%s" % (X("p_cash", c), X("p_neto", c)))
    add("p_fee", "Cargos plataforma/pasarela asumidos por GENIO", lambda c, pc, ppc, t: "=ROUND(%s*(%s*%s+%s*%s),0)" % (p["asume"], X("p_cargos", c), p["fee_pct"], X("l_bruto", c), p["fee_fijo"]))
    add("p_cbfee", "Cargo por contracargo", lambda c, pc, ppc, t: "=ROUND(%s*%s*%s,0)" % (X("l_bruto", c), p["fraud"], p["cb_fee"]))
    add("p_com", "Comisión afiliado Personal (1.000 por venta atribuida)", lambda c, pc, ppc, t: "=ROUND(%s*%s+(1-%s)*%s*%s*(%s+%s),0)" % (p["com_p"], X("l_net_ref", c), p["clawback"], p["com_p"], X("l_bruto", c) + "*" + p["share_ref"], p["refund_p"], p["fraud"]))
    add("p_cost", "Infraestructura + soporte Personal", lambda c, pc, ppc, t: "=ROUND(%s*%s*%s+%s*%s*%s+%s*%s*%s,0)" % (X("owners", c), p["costo_pers_ef"], p["cost_mult"], X("l_net", c), p["sop_p_alta"], p["sop_mult"], X("owners", c), p["sop_p_mes"], p["sop_mult"]))
    sec("Combinado, sin doble conteo de clientes")
    add("overlap", "Clientes con ambos productos (no se cuentan dos veces)", lambda c, pc, ppc, t: "=MIN(%s,%s*%s)" % (X("S", c), p["f_ov"], X("owners", c)), "last", '#,##0.00')
    add("unique", "Clientes únicos de pago = OS + Personal - ambos", lambda c, pc, ppc, t: "=%s+%s-%s" % (X("S", c), X("owners", c), X("overlap", c)), "last", '#,##0.00')
    add("f_host", "Hosting (base + tramos por clientes únicos)", lambda c, pc, ppc, t: "=ROUND(%s*(%s+%s*ROUNDUP(%s/%s,0)),0)" % (p["fixed_mult"], p["host_base"], p["host_step"], X("unique", c), p["step_size"]))
    add("f_aseso", "Asesoría contable", lambda c, pc, ppc, t: "=ROUND(%s*%s,0)" % (p["fixed_mult"], p["asesoria"]))
    add("f_otros", "Otros costos fijos", lambda c, pc, ppc, t: "=ROUND(%s*%s,0)" % (p["fixed_mult"], p["otros_fijos"]))
    add("f_inv", "Costo inicial (solo mes 1)", lambda c, pc, ppc, t: "=%s" % (p["inversion"] if t == 1 else "0"))
    sec("Resultados y caja (CLP)")
    add("cash_in", "Ingresos brutos cobrados netos de devoluciones, IVA incluido", lambda c, pc, ppc, t: "=%s+%s" % (X("os_cash", c), X("p_cash", c)))
    add("iva_deb", "IVA débito fiscal", lambda c, pc, ppc, t: "=%s+%s" % (X("os_iva", c), X("p_iva", c)))
    add("neto", "Ingresos netos (sin IVA)", lambda c, pc, ppc, t: "=%s+%s" % (X("os_neto", c), X("p_neto", c)))
    add("plat", "Cargos plataforma/pasarela + contracargos", lambda c, pc, ppc, t: "=%s+%s+%s+%s" % (X("os_fee", c), X("p_fee", c), X("os_cbfee", c), X("p_cbfee", c)))
    add("com", "Comisiones de afiliado", lambda c, pc, ppc, t: "=%s+%s" % (X("os_com", c), X("p_com", c)))
    add("cloud", "Costo IA/cloud", lambda c, pc, ppc, t: "=%s" % X("os_cloud", c))
    add("sop", "Soporte e infraestructura Personal", lambda c, pc, ppc, t: "=%s+%s" % (X("os_sop", c), X("p_cost", c)))
    add("fijos", "Costos fijos (hosting+asesoría+otros+inicial)", lambda c, pc, ppc, t: "=%s+%s+%s+%s" % (X("f_host", c), X("f_aseso", c), X("f_otros", c), X("f_inv", c)))
    add("res", "RESULTADO (neto - cargos - comisiones - cloud - soporte - fijos)", lambda c, pc, ppc, t: "=%s-%s-%s-%s-%s-%s" % (X("neto", c), X("plat", c), X("com", c), X("cloud", c), X("sop", c), X("fijos", c)))
    add("iva_cred", "IVA crédito recuperable", lambda c, pc, ppc, t: "=ROUND(%s*(%s+%s+%s)*%s/(1+%s),0)" % (p["cred_iva"], X("f_host", c), X("f_aseso", c), X("f_otros", c), p["iva_ef"], p["iva_ef"]))
    add("renta_p", "Provisión renta", lambda c, pc, ppc, t: "=ROUND(%s*MAX(0,%s),0)" % (p["renta"], X("res", c)))
    add("flujo", "Flujo de caja del mes (resultado + IVA crédito - renta; IVA débito se remite)", lambda c, pc, ppc, t: "=%s+%s-%s" % (X("res", c), X("iva_cred", c), X("renta_p", c)))
    add("caja", "CAJA acumulada", lambda c, pc, ppc, t: "=%s+%s" % (pv("caja", pc) if pc else p["caja_ini"], X("flujo", c)), "last")
    add("res_ac", "Resultado acumulado", lambda c, pc, ppc, t: "=%s+%s" % (pv("res_ac", pc), X("res", c)), "last")
    add("rsv_ac", "Reserva acumulada (reserva% x ingreso neto)", lambda c, pc, ppc, t: "=%s+ROUND(%s*%s,0)" % (pv("rsv_ac", pc), p["reserva"], X("neto", c)), "last")
    add("libre", "Caja libre = caja - reserva", lambda c, pc, ppc, t: "=%s-%s" % (X("caja", c), X("rsv_ac", c)), "last")
    add("flag", "Auxiliar equilibrio: mes si resultado>=0, si no 999", lambda c, pc, ppc, t: "=IF(%s>=0,%d,999)" % (X("res", c), t), "none", '0')

    r0 = TH + 1
    cur = r0
    for nm, label, fn, tot, fmt in rows:
        if nm is None:
            cur += 1
            continue
        RW[nm] = cur
        cur += 1
    cur = r0
    for nm, label, fn, tot, fmt in rows:
        if nm is None:
            ws.cell(row=cur, column=1, value=label).font = BOLD
            ws.cell(row=cur, column=1).fill = HFILL
            cur += 1
            continue
        ws.cell(row=cur, column=1, value=label)
        for i, c in enumerate(MC):
            pc = MC[i - 1] if i >= 1 else None
            ppc = MC[i - 2] if i >= 2 else None
            cell = ws.cell(row=cur, column=3 + i, value=fn(c, pc, ppc, i + 1))
            cell.number_format = fmt
        if tot == "sum":
            ws.cell(row=cur, column=2, value="=SUM(C%d:Z%d)" % (cur, cur)).number_format = fmt
        elif tot == "last":
            ws.cell(row=cur, column=2, value="=Z%d" % cur).number_format = fmt
        cur += 1

    def rng(n, a=0, b=NM):  # columnas a..b-1
        return "%s%d:%s%d" % (MC[a], RW[n], MC[b - 1], RW[n])
    # resumen en D3:E..
    summ = [
        ("u12", "Clientes únicos de pago al cierre mes 12", "=%s%d" % (MC[11], RW["unique"]), '#,##0'),
        ("os12", "Suscriptores OS que pagan mes 12", "=%s%d" % (MC[11], RW["S"]), '#,##0'),
        ("p12", "Propietarios Personal mes 12", "=%s%d" % (MC[11], RW["owners"]), '#,##0'),
        ("bruto12", "Ingresos brutos cobrados (IVA incl., neto de devoluciones) mes 12", "=%s%d" % (MC[11], RW["cash_in"]), NUM),
        ("neto12", "Ingresos netos sin IVA mes 12", "=%s%d" % (MC[11], RW["neto"]), NUM),
        ("plat12", "Cargos plataforma+contracargos mes 12", "=%s%d" % (MC[11], RW["plat"]), NUM),
        ("com12", "Comisiones afiliado mes 12", "=%s%d" % (MC[11], RW["com"]), NUM),
        ("cloud12", "Costo IA/cloud mes 12", "=%s%d" % (MC[11], RW["cloud"]), NUM),
        ("sop12", "Soporte e infra Personal mes 12", "=%s%d" % (MC[11], RW["sop"]), NUM),
        ("fijos12", "Costos fijos mes 12", "=%s%d" % (MC[11], RW["fijos"]), NUM),
        ("res12", "Resultado mes 12", "=%s%d" % (MC[11], RW["res"]), NUM),
        ("resac12", "Resultado acumulado a 12 meses", "=%s%d" % (MC[11], RW["res_ac"]), NUM),
        ("resac24", "Resultado acumulado a 24 meses", "=%s%d" % (MC[23], RW["res_ac"]), NUM),
        ("brut12m", "Ingresos brutos cobrados acumulados 12 meses", "=SUM(%s)" % rng("cash_in", 0, 12), NUM),
        ("neto12m", "Ingresos netos acumulados 12 meses", "=SUM(%s)" % rng("neto", 0, 12), NUM),
        ("com12m", "Comisiones afiliado acumuladas 12 meses", "=SUM(%s)" % rng("com", 0, 12), NUM),
        ("plat12m", "Cargos plataforma acumulados 12 meses", "=SUM(%s)" % rng("plat", 0, 12), NUM),
        ("caja_min", "Caja mínima (24 meses)", "=MIN(%s)" % rng("caja"), NUM),
        ("mes_min", "Mes de la caja mínima", "=MATCH(MIN(%s),%s,0)" % (rng("caja"), rng("caja")), '0'),
        ("caja24", "Caja al mes 24", "=%s%d" % (MC[23], RW["caja"]), NUM),
        ("libre_min", "Caja libre mínima (después de reserva)", "=MIN(%s)" % rng("libre"), NUM),
        ("perd_max", "Pérdida acumulada máxima (valle del resultado acumulado)", "=-MIN(0,MIN(%s))" % rng("res_ac"), NUM),
        ("fin_nec", "Financiamiento necesario (máx(0, -caja mínima))", "=MAX(0,-MIN(%s))" % rng("caja"), NUM),
        ("mes_eq", "Primer mes con resultado >= 0", '=IF(MIN(%s)=999,"no alcanzado",MIN(%s))' % (rng("flag"), rng("flag")), '0'),
        ("margen12", "Margen resultado mes 12 / neto mes 12", '=IF(%s%d=0,0,%s%d/%s%d)' % (MC[11], RW["neto"], MC[11], RW["res"], MC[11], RW["neto"]), PCT),
        ("host12", "Hosting mes 12", "=%s%d" % (MC[11], RW["f_host"]), NUM),
        ("trials12", "Usuarios de prueba mes 12", "=%s%d" % (MC[11], RW["trials"]), '#,##0'),
    ]
    SM = {}
    ws.cell(row=3, column=4, value="RESUMEN (referenciado por hojas Escenarios/Equilibrio)").font = BOLD
    for i, (k, lab, f, fmt) in enumerate(summ):
        ws.cell(row=4 + i, column=4, value=lab)
        c = ws.cell(row=4 + i, column=8, value=f); c.number_format = fmt
        SM[k] = "%s!$H$%d" % (name, 4 + i)
    ws.column_dimensions["A"].width = 62
    ws.column_dimensions["B"].width = 14
    for i in range(NM):
        ws.column_dimensions[MC[i]].width = 11
    ws.freeze_panes = ws.cell(row=TH + 1, column=3)
    return SM, RW, pn


ENG = {}
ENG["Mensual"] = build_engine("Mensual", "=" + P("esc_N"), "=" + P("esc_modo"), "MENSUAL - escenario activo (cambie esc_N y esc_modo en Parametros). Producto GENIO.OS y GENIO Personal, 24 meses")
NS = [0, 50, 1000, 2000, 10000]
for n in NS:
    ENG["Esc_%d" % n] = build_engine("Esc_%d" % n, n, 0, "ESCENARIO BASE - %d clientes únicos de pago al mes 12" % n)
for n in [50, 1000, 2000, 10000]:
    ENG["Adv_%d" % n] = build_engine("Adv_%d" % n, n, 1, "ESCENARIO ADVERSO - %d clientes únicos al mes 12 (parámetros columna Adverso)" % n)
# Adv_0 = igual a base (solo costos fijos)

# ---------------------------------------------------------------- Escenarios
wsE = wb.create_sheet("Escenarios", 1)
wsE["A1"] = "ESCENARIOS: 0, 50, 1.000, 2.000 y 10.000 clientes únicos de pago al cierre del mes 12 (base) y su versión adversa. CLP enteros."
wsE["A1"].font = BOLD
cols = [("Base", n) for n in NS] + [("Adverso", n) for n in [0, 50, 1000, 2000, 10000]]
for j, (m, n) in enumerate(cols):
    c = wsE.cell(row=3, column=2 + j, value="%s %d" % (m, n)); c.font = BOLD; c.fill = HFILL
items = [("u12", "Clientes únicos de pago mes 12"), ("os12", "Suscriptores OS mes 12"), ("p12", "Propietarios Personal mes 12"),
         ("trials12", "Usuarios de prueba mes 12"),
         ("bruto12", "Ingresos brutos cobrados mes 12 (IVA incl.)"), ("neto12", "Ingresos netos mes 12"), ("plat12", "Cargos plataforma mes 12"),
         ("com12", "Comisiones afiliado mes 12"), ("cloud12", "Costo IA/cloud mes 12"), ("sop12", "Soporte mes 12"),
         ("host12", "Hosting mes 12"), ("fijos12", "Costos fijos mes 12"), ("res12", "Resultado mes 12"), ("margen12", "Margen mes 12 sobre neto"),
         ("brut12m", "Ingresos brutos acumulados 12 m"), ("neto12m", "Ingresos netos acumulados 12 m"), ("com12m", "Comisiones acumuladas 12 m"),
         ("plat12m", "Cargos plataforma acumulados 12 m"), ("resac12", "Resultado acumulado 12 m"), ("resac24", "Resultado acumulado 24 m"),
         ("caja_min", "Caja mínima"), ("mes_min", "Mes de caja mínima"), ("caja24", "Caja mes 24"), ("libre_min", "Caja libre mínima (tras reserva)"),
         ("perd_max", "Pérdida acumulada máxima"), ("fin_nec", "Financiamiento necesario"), ("mes_eq", "Primer mes con resultado >= 0")]
for i, (k, lab) in enumerate(items):
    wsE.cell(row=4 + i, column=1, value=lab)
    for j, (m, n) in enumerate(cols):
        sh = ("Esc_%d" if m == "Base" else "Adv_%d") % n
        if m == "Adverso" and n == 0:
            sh = "Esc_0"
        ref = ENG[sh][0][k]
        c = wsE.cell(row=4 + i, column=2 + j, value="=" + ref)
        c.number_format = PCT if k == "margen12" else NUM
wsE.cell(row=4 + len(items) + 1, column=1, value="Notas: Adverso 0 = Base 0 (solo costo fijo). Resultado = neto - cargos - comisiones - cloud - soporte - fijos (sin renta; régimen PENDIENTE). N es objetivo nominal: la fila 'Clientes únicos mes 12' muestra el valor real tras reactivaciones.")
wsE.column_dimensions["A"].width = 52
for j in range(10):
    wsE.column_dimensions[L(2 + j)].width = 15
wsE.freeze_panes = "B4"

# ---------------------------------------------------------------- Influencer
wsI = wb.create_sheet("Influencer")
wsI["A1"] = "INFLUENCER: 2.000 conversiones pagadas distribuidas por fecha de alta; meses PAGADOS vs meses calendario; comisión posterior; estrés. Horizonte 24 meses."
wsI["A1"].font = BOLD
wsI["A3"] = ("CÓMO SE CUENTAN LOS 'TRES MESES PAGADOS': el contador es de PAGOS CONFIRMADOS Y NO REVERTIDOS, no de meses calendario. Pausa/impago: el mes no paga y no cuenta; reactivación: el contador continúa (no reinicia); "
              "reembolso/contracargo: el pago se revierte, no cuenta y su comisión se revierte (clawback=1); descuento: el pago cuenta. El método 'K' aproxima con K=ROUND(3/(1-pausa)) meses calendario; "
              "la VARIANTE 'pagos efectivos' calcula, por cohorte y edad, la esperanza exacta de que el pago de ese mes sea uno de los 3 primeros pagos del cliente (el 1.er pago es el alta; luego cada mes paga con prob. 1-pausa; válida para n=3). Ambos resultados se muestran en el resumen.")
wsI["A2"] = "Reglas: tramo 1 = primeros n pagos confirmados (K meses calendario = ROUND(n/(1-pausa),0)); luego tramo 2. Comisión sobre pagos realmente cobrados netos de devolución (clawback según Parametros). Costos fijos excluidos (efecto incremental)."
SC = [
    # nombre, overrides dict (None = base de Parametros)
    ("S1 Base", {}),
    ("S2 Reembolsos altos", {"refund": 0.15}),
    ("S3 Fraude/contracargos", {"fraud": 0.08}),
    ("S4 Cierre afiliado m5 (comisión se sigue pagando, churn x2)", {"cierre": 5, "cesa": 0, "mult": 2}),
    ("S5 Cierre afiliado m5 (comisión cesa, churn x2)", {"cierre": 5, "cesa": 1, "mult": 2}),
    ("S6 Churn alto 20%/mes", {"churn": 0.20}),
    ("S7 Prueba intensiva (2 d/sem, 8 sem, abuso x3, conv 5%, 100% por prueba)", {"dias": 2, "sem": 8, "abuso": 3, "conv": 0.05, "trial": 1.0}),
    ("S8 Combinado adverso", {"refund": 0.15, "fraud": 0.08, "cierre": 5, "cesa": 0, "mult": 2, "churn": 0.20, "dias": 2, "sem": 8, "abuso": 3, "conv": 0.05, "trial": 1.0, "pausa": 0.25}),
]
NSC = len(SC)
SCOL = [L(4 + i) for i in range(NSC)]  # D..K
wsI.cell(row=4, column=1, value="Parámetros por escenario (celdas amarillas = estrés; las demás ligadas a Parametros Base)").font = BOLD
for i, (nm, ov) in enumerate(SC):
    c = wsI.cell(row=5, column=4 + i, value=nm); c.font = BOLD; c.fill = HFILL; c.alignment = Alignment(wrap_text=True)
prow = {}
plist = [
    ("conv", "Conversiones pagadas totales del influencer", 2000, None, NUM),
    ("pct_os", "Fracción que compra suscripción OS (resto compra Personal)", 0.80, None, PCT),
    ("refund", "Reembolso (fracción de altas y ventas)", "=" + P("refund_os"), "refund", PCT),
    ("fraud", "Fraude/contracargo", "=" + P("fraud"), "fraud", PCT),
    ("churn", "Cancelación mensual de la cohorte (referida)", "=" + P("churn_ref"), "churn", PCT),
    ("impago", "Impago mensual", "=" + P("impago"), None, PCT),
    ("pausa", "Fracción de meses calendario sin pago entre sobrevivientes (pausa/impago temporal)", 0.05, "pausa", PCT),
    ("cierre", "Mes de cierre/retiro del afiliado (0 = no cierra)", 0, "cierre", '0'),
    ("cesa", "1 = al cierre cesa la comisión futura; 0 = se sigue pagando (regla 'mientras continúe pagando')", 0, "cesa", '0'),
    ("mult", "Multiplicador de churn tras el cierre", 1, "mult", '0.0'),
    ("dias", "Días de prueba por semana efectivamente usados", "=" + P("dias_prueba"), "dias", '0.0'),
    ("sem", "Semanas de prueba", "=" + P("sem_prueba"), "sem", '0'),
    ("abuso", "Factor de abuso de prueba (cuentas múltiples)", "=" + P("abuso_prueba"), "abuso", '0.0'),
    ("conv_p", "Conversión prueba->pago", "=" + P("conv_prueba"), "conv", PCT),
    ("trial", "Fracción de altas OS que vienen por prueba", "=" + P("share_trial"), "trial", PCT),
    ("K", "K: meses calendario con comisión tramo 1 = ROUND(n/(1-pausa),0)", None, None, '0'),
    ("c_trial", "Costo por usuario de prueba (CLP) = días x semanas x costo/día", None, None, NUM),
    ("cobrado", "Cobrado por cliente OS con descuento medio (con IVA)", None, None, NUM),
]
r = 6
for key, lab, base, ovk, fmt in plist:
    prow[key] = r
    wsI.cell(row=r, column=1, value=lab)
    for i, (nm, ov) in enumerate(SC):
        col = SCOL[i]
        if key == "K":
            f = "=ROUND(%s/(1-%s%d),0)" % (P("n_t1"), col, prow["pausa"])
        elif key == "c_trial":
            f = "=%s%d*%s%d*%s" % (col, prow["dias"], col, prow["sem"], P("costo_dia_ef"))
        elif key == "cobrado":
            f = "=ROUND(%s*(1-%s*%s),0)" % (P("lista_os"), P("desc_share"), P("desc_pct"))
        else:
            ovkey = ovk
            if ovk and ovk in ov:
                f = ov[ovk]
                c = wsI.cell(row=r, column=4 + i, value=f); c.fill = INFILL; c.font = BLUE; c.number_format = fmt
                continue
            f = base
        wsI.cell(row=r, column=4 + i, value=f).number_format = fmt
    r += 1
# distribución por mes de alta
r += 1
wsI.cell(row=r, column=1, value="Distribución de las conversiones por mes calendario de alta (campaña): debe sumar 100%").font = BOLD
DR = r + 1
dist = [0.35, 0.25, 0.18, 0.12, 0.06, 0.04]
wsI.cell(row=DR, column=1, value="Mes de alta 1..6")
for i, d in enumerate(dist):
    c = wsI.cell(row=DR, column=4 + i, value=d); c.fill = INFILL; c.font = BLUE; c.number_format = PCT
wsI.cell(row=DR, column=10, value="=SUM(D%d:I%d)" % (DR, DR)).number_format = PCT
wsI.cell(row=DR, column=11, value='=IF(ROUND(J%d,6)=1,"OK suma 100%%","ERROR: no suma 100%%")' % DR)
DIST = "$D$%d:$I$%d" % (DR, DR)
# fijos del bloque
SUMR = DR + 3  # inicio de la tabla resumen
sum_items = [
    ("alta_os", "Altas OS brutas (conversiones)"), ("net_os", "Altas OS netas tras reembolso/fraude"),
    ("lic_net", "Licencias Personal netas"), ("pagos", "Pagos OS cobrados en 24 meses (meses PAGADOS totales)"),
    ("mp_per", "Meses pagados por alta OS neta (promedio 24 m)"), ("mp_cal", "Meses calendario del horizonte"),
    ("neto", "Ingreso neto 24 m (sin IVA)"), ("com1", "Comisión tramo 1 (1.000) 24 m"), ("com2", "Comisión posterior (500) 24 m"),
    ("comP", "Comisión Personal 24 m"), ("com", "Comisión total 24 m"), ("com_pct", "Comisión / ingreso neto"),
    ("vcom1", "VARIANTE pagos efectivos: comisión tramo 1 (1.000) 24 m"), ("vcom2", "VARIANTE pagos efectivos: comisión posterior (500) 24 m"),
    ("vcom", "VARIANTE pagos efectivos: comisión total 24 m (incl. Personal)"), ("vdif", "Diferencia variante - método K (CLP)"),
    ("plat", "Cargos plataforma + contracargos 24 m"), ("cloud", "Costo IA/cloud (pago+prueba+gratuitos) 24 m"), ("trialc", "  de ello: costo de pruebas"),
    ("sop", "Soporte/infra 24 m"), ("margen", "Margen de contribución 24 m (antes de costos fijos)"),
    ("pico", "Pico de financiamiento del programa (-mínimo del margen acumulado)"), ("mes_pico", "Mes del mínimo"),
    ("act_m12", "Clientes OS activos al mes 12"), ("act_m24", "Clientes OS activos al mes 24"),
]
SUMROW = {}
wsI.cell(row=SUMR - 1, column=1, value="RESUMEN POR ESCENARIO (24 meses)").font = BOLD
for i, (k, lab) in enumerate(sum_items):
    SUMROW[k] = SUMR + i
    wsI.cell(row=SUMR + i, column=1, value=lab)
BLK0 = SUMR + len(sum_items) + 3

NC = 6
blk_start = BLK0
IRW = {}
for si, (snm, ov) in enumerate(SC):
    sc = SCOL[si]
    def pp(k): return "$%s$%d" % (sc, prow[k])
    b = blk_start
    wsI.cell(row=b, column=1, value="BLOQUE " + snm).font = BOLD
    wsI.cell(row=b, column=1).fill = HFILL
    wsI.cell(row=b + 1, column=1, value="Mes").font = BOLD
    for i in range(NM):
        wsI.cell(row=b + 1, column=3 + i, value=i + 1).font = BOLD
    rowsI = {}
    cur = b + 2
    def newrow(key, label):
        global cur
        rowsI[key] = cur
        wsI.cell(row=cur, column=1, value=label)
        cur += 1
        return rowsI[key]
    newrow("alta", "Altas OS brutas del mes (cohorte)")
    newrow("lost", "Altas devueltas/contracargadas")
    for c_ in range(1, NC + 1):
        newrow("act%d" % c_, "Activos cohorte alta mes %d" % c_)
    newrow("act", "Clientes OS activos (todas las cohortes)")
    for c_ in range(1, NC + 1):
        newrow("t1_%d" % c_, "Pagos tramo 1 cohorte %d (activos x (1-pausa), edad < K)" % c_)
    for c_ in range(1, NC + 1):
        newrow("t2_%d" % c_, "Pagos tramo 2 cohorte %d (edad >= K)" % c_)
    for c_ in range(1, NC + 1):
        newrow("v1_%d" % c_, "VARIANTE pagos efectivos: pagos tramo 1 cohorte %d (esperanza de que sea uno de los 3 primeros pagos)" % c_)
    newrow("v1", "VARIANTE: pagos tramo 1 total")
    newrow("vpay", "VARIANTE: pagos efectivos totales del mes (el alta paga con certeza)")
    newrow("vcom1", "VARIANTE: comisión tramo 1")
    newrow("vcom2", "VARIANTE: comisión posterior")
    newrow("t1", "Pagos tramo 1 total")
    newrow("t2", "Pagos tramo 2 total")
    newrow("pay", "Pagos OS cobrados (meses pagados del mes)")
    newrow("lic_b", "Licencias Personal brutas")
    newrow("lic_n", "Licencias Personal netas")
    newrow("own", "Propietarios Personal acumulados")
    newrow("fcom", "Factor de comisión (0 si el afiliado cesó y la comisión cesa)")
    newrow("chg", "Nº cobros OS (pagos + altas luego devueltas)")
    newrow("cargos", "OS cobrado bruto incl. IVA")
    newrow("cash", "OS cobrado neto de devoluciones incl. IVA")
    newrow("neto_os", "OS ingreso neto sin IVA")
    newrow("p_cargos", "Personal cobrado bruto")
    newrow("p_cash", "Personal cobrado neto de devoluciones")
    newrow("neto_p", "Personal ingreso neto sin IVA")
    newrow("fee", "Cargos plataforma + contracargos")
    newrow("com1", "Comisión tramo 1")
    newrow("com2", "Comisión tramo 2 (posterior)")
    newrow("comP", "Comisión Personal")
    newrow("trials", "Usuarios de prueba")
    newrow("trialc", "Costo de pruebas")
    newrow("cloud", "Costo IA/cloud OS (pago + gratuitos)")
    newrow("sop", "Soporte + infra Personal")
    newrow("marg", "Margen de contribución del mes")
    newrow("marg_ac", "Margen acumulado")
    blk_start = cur + 2
    IRW[si] = rowsI
    R_ = rowsI
    for i, c in enumerate(MC):
        t = i + 1
        pc = MC[i - 1] if i >= 1 else None
        def X(k, col=c): return "%s%d" % (col, R_[k])
        def Xp(k): return "%s%d" % (pc, R_[k]) if pc else "0"
        churn_t = "%s*IF(AND(%s>0,%d>%s),%s,1)" % (pp("churn"), pp("cierre"), t, pp("cierre"), pp("mult"))
        wsI.cell(row=R_["alta"], column=3 + i, value="=IF(%d<=%d,ROUND(%s*%s*INDEX(%s,1,%d),0),0)" % (t, NC, pp("conv"), pp("pct_os"), DIST, min(t, NC)))
        wsI.cell(row=R_["lost"], column=3 + i, value="=%s*(%s+%s)" % (X("alta"), pp("refund"), pp("fraud")))
        for c_ in range(1, NC + 1):
            if t < c_:
                f = "=0"
            elif t == c_:
                f = "=%s-%s" % (X("alta"), X("lost"))
            else:
                f = "=%s*(1-%s-%s)" % (Xp("act%d" % c_), churn_t, pp("impago"))
            wsI.cell(row=R_["act%d" % c_], column=3 + i, value=f).number_format = '#,##0.00'
            age = t - c_
            wsI.cell(row=R_["t1_%d" % c_], column=3 + i, value="=IF(AND(%d>=%d,%d-%d<%s),%s*(1-%s),0)" % (t, c_, t, c_, pp("K"), X("act%d" % c_), pp("pausa"))).number_format = '#,##0.00'
            wsI.cell(row=R_["t2_%d" % c_], column=3 + i, value="=IF(AND(%d>=%d,%d-%d>=%s),%s*(1-%s),0)" % (t, c_, t, c_, pp("K"), X("act%d" % c_), pp("pausa"))).number_format = '#,##0.00'
        for c_ in range(1, NC + 1):
            a_ = "(%d-%d)" % (t, c_)
            q_ = "(1-%s)" % pp("pausa")
            f = "=IF(%d<%d,0,IF(%s=0,%s,%s*%s*IF(%s=1,1,IF(%s=1,IF(%s<=2,1,0),(1-%s)^(%s-1)+(%s-1)*%s*(1-%s)^(%s-2)))))" % (
                t, c_, a_, X("act%d" % c_), X("act%d" % c_), q_, a_, q_, a_, q_, a_, a_, q_, q_, a_)
            wsI.cell(row=R_["v1_%d" % c_], column=3 + i, value=f).number_format = '#,##0.00'
        wsI.cell(row=R_["v1"], column=3 + i, value="=SUM(%s:%s)" % (X("v1_1"), X("v1_%d" % NC))).number_format = '#,##0.00'
        wsI.cell(row=R_["vpay"], column=3 + i, value="=%s+%s*(%s-%s)" % (X("pay"), pp("pausa"), X("alta"), X("lost"))).number_format = '#,##0.00'
        wsI.cell(row=R_["act"], column=3 + i, value="=SUM(%s:%s)" % (X("act1"), X("act%d" % NC))).number_format = '#,##0.00'
        wsI.cell(row=R_["t1"], column=3 + i, value="=SUM(%s:%s)" % (X("t1_1"), X("t1_%d" % NC))).number_format = '#,##0.00'
        wsI.cell(row=R_["t2"], column=3 + i, value="=SUM(%s:%s)" % (X("t2_1"), X("t2_%d" % NC))).number_format = '#,##0.00'
        wsI.cell(row=R_["pay"], column=3 + i, value="=%s+%s" % (X("t1"), X("t2"))).number_format = '#,##0.00'
        # Personal: ventas brutas en meses 1..6
        wsI.cell(row=R_["lic_b"], column=3 + i, value="=IF(%d<=%d,ROUND(%s*(1-%s)*INDEX(%s,1,%d),0),0)" % (t, NC, pp("conv"), pp("pct_os"), DIST, min(t, NC))).number_format = '#,##0.00'
        wsI.cell(row=R_["lic_n"], column=3 + i, value="=%s*(1-%s-%s)" % (X("lic_b"), pp("refund"), pp("fraud"))).number_format = '#,##0.00'
        wsI.cell(row=R_["own"], column=3 + i, value="=%s+%s" % (Xp("own"), X("lic_n"))).number_format = '#,##0.00'
        wsI.cell(row=R_["fcom"], column=3 + i, value="=IF(AND(%s>0,%s=1,%d>%s),0,1)" % (pp("cierre"), pp("cesa"), t, pp("cierre")))
        wsI.cell(row=R_["chg"], column=3 + i, value="=%s+%s" % (X("pay"), X("lost"))).number_format = '#,##0.00'
        wsI.cell(row=R_["cargos"], column=3 + i, value="=ROUND(%s*%s,0)" % (X("chg"), pp("cobrado"))).number_format = NUM
        wsI.cell(row=R_["cash"], column=3 + i, value="=%s-ROUND(%s*%s,0)" % (X("cargos"), X("lost"), pp("cobrado"))).number_format = NUM
        wsI.cell(row=R_["neto_os"], column=3 + i, value="=ROUND(%s/(1+%s),0)" % (X("cash"), P("iva_ef"))).number_format = NUM
        wsI.cell(row=R_["p_cargos"], column=3 + i, value="=ROUND(%s*%s,0)" % (X("lic_b"), P("lista_p"))).number_format = NUM
        wsI.cell(row=R_["p_cash"], column=3 + i, value="=%s-ROUND(%s*(%s+%s)*%s,0)" % (X("p_cargos"), X("lic_b"), pp("refund"), pp("fraud"), P("lista_p"))).number_format = NUM
        wsI.cell(row=R_["neto_p"], column=3 + i, value="=ROUND(%s/(1+%s),0)" % (X("p_cash"), P("iva_ef"))).number_format = NUM
        fee_pct = "(%s*%s+(1-%s)*%s)" % (P("share_tienda"), P("tienda_pct_ef"), P("share_tienda"), P("pas_pct_ef"))
        fee_fijo = "((1-%s)*%s)" % (P("share_tienda"), P("pas_fijo_ef"))
        wsI.cell(row=R_["fee"], column=3 + i, value="=ROUND(%s*((%s+%s)*%s+(%s+%s)*%s),0)+ROUND((%s*%s+%s*%s)*%s,0)" % (
            P("asume"), X("cargos"), X("p_cargos"), fee_pct, X("chg"), X("lic_b"), fee_fijo, X("alta"), pp("fraud"), X("lic_b"), pp("fraud"), P("cb_fee"))).number_format = NUM
        wsI.cell(row=R_["com1"], column=3 + i, value="=ROUND(%s*%s*%s+(1-%s)*%s*(%s+%s)*%s*%s,0)" % (P("com_t1"), X("t1"), X("fcom"), P("clawback"), X("alta"), pp("refund"), pp("fraud"), P("com_t1"), X("fcom"))).number_format = NUM
        wsI.cell(row=R_["com2"], column=3 + i, value="=ROUND(%s*%s*%s,0)" % (P("com_t2"), X("t2"), X("fcom"))).number_format = NUM
        wsI.cell(row=R_["vcom1"], column=3 + i, value="=ROUND(%s*%s*%s+(1-%s)*%s*(%s+%s)*%s*%s,0)" % (P("com_t1"), X("v1"), X("fcom"), P("clawback"), X("alta"), pp("refund"), pp("fraud"), P("com_t1"), X("fcom"))).number_format = NUM
        wsI.cell(row=R_["vcom2"], column=3 + i, value="=ROUND(%s*(%s-%s)*%s,0)" % (P("com_t2"), X("vpay"), X("v1"), X("fcom"))).number_format = NUM
        wsI.cell(row=R_["comP"], column=3 + i, value="=ROUND((%s*%s+(1-%s)*%s*(%s+%s)*%s)*%s,0)" % (P("com_p"), X("lic_n"), P("clawback"), P("com_p"), pp("refund"), pp("fraud"), X("lic_b"), X("fcom"))).number_format = NUM
        wsI.cell(row=R_["trials"], column=3 + i, value="=%s*%s/%s*%s" % (X("alta"), pp("trial"), pp("conv_p"), pp("abuso"))).number_format = '#,##0.00'
        wsI.cell(row=R_["trialc"], column=3 + i, value="=ROUND(%s*%s,0)" % (X("trials"), pp("c_trial"))).number_format = NUM
        wsI.cell(row=R_["cloud"], column=3 + i, value="=ROUND(%s*(%s+%s*%s)+%s,0)" % (X("pay"), P("costo_os_ef"), P("ratio_gratis"), P("costo_gratis_ef"), X("trialc"))).number_format = NUM
        wsI.cell(row=R_["sop"], column=3 + i, value="=ROUND(%s*%s+%s*%s+%s*(%s+%s),0)" % (X("pay"), P("sop_os"), X("lic_n"), P("sop_p_alta"), X("own"), P("sop_p_mes"), P("costo_pers_ef"))).number_format = NUM
        wsI.cell(row=R_["marg"], column=3 + i, value="=%s+%s-%s-%s-%s-%s-%s-%s-%s" % (X("neto_os"), X("neto_p"), X("fee"), X("com1"), X("com2"), X("comP"), X("cloud"), X("sop"), "0")).number_format = NUM
        wsI.cell(row=R_["marg_ac"], column=3 + i, value="=%s+%s" % (Xp("marg_ac"), X("marg"))).number_format = NUM
    def rg(k, a=0, bb=NM): return "%s%d:%s%d" % (MC[a], R_[k], MC[bb - 1], R_[k])
    summ_f = {
        "alta_os": "=SUM(%s)" % rg("alta"),
        "net_os": "=SUM(%s)-SUM(%s)" % (rg("alta"), rg("lost")),
        "lic_net": "=SUM(%s)" % rg("lic_n"),
        "pagos": "=SUM(%s)" % rg("pay"),
        "mp_per": "=IF(%s%d=0,0,%s%d/%s%d)" % (sc, SUMROW["net_os"], sc, SUMROW["pagos"], sc, SUMROW["net_os"]),
        "mp_cal": "=%d" % NM,
        "neto": "=SUM(%s)+SUM(%s)" % (rg("neto_os"), rg("neto_p")),
        "com1": "=SUM(%s)" % rg("com1"), "com2": "=SUM(%s)" % rg("com2"), "comP": "=SUM(%s)" % rg("comP"),
        "com": "=%s%d+%s%d+%s%d" % (sc, SUMROW["com1"], sc, SUMROW["com2"], sc, SUMROW["comP"]),
        "com_pct": "=IF(%s%d=0,0,%s%d/%s%d)" % (sc, SUMROW["neto"], sc, SUMROW["com"], sc, SUMROW["neto"]),
        "vcom1": "=SUM(%s)" % rg("vcom1"), "vcom2": "=SUM(%s)" % rg("vcom2"),
        "vcom": "=%s%d+%s%d+%s%d" % (sc, SUMROW["vcom1"], sc, SUMROW["vcom2"], sc, SUMROW["comP"]),
        "vdif": "=%s%d-%s%d" % (sc, SUMROW["vcom"], sc, SUMROW["com"]),
        "plat": "=SUM(%s)" % rg("fee"), "cloud": "=SUM(%s)" % rg("cloud"), "trialc": "=SUM(%s)" % rg("trialc"),
        "sop": "=SUM(%s)" % rg("sop"), "margen": "=SUM(%s)" % rg("marg"),
        "pico": "=-MIN(0,MIN(%s))" % rg("marg_ac"),
        "mes_pico": "=MATCH(MIN(%s),%s,0)" % (rg("marg_ac"), rg("marg_ac")),
        "act_m12": "=%s%d" % (MC[11], R_["act"]), "act_m24": "=%s%d" % (MC[23], R_["act"]),
    }
    for k, f in summ_f.items():
        c = wsI.cell(row=SUMROW[k], column=4 + si, value=f)
        c.number_format = PCT if k == "com_pct" else ('0.00' if k in ("mp_per",) else NUM)
wsI.column_dimensions["A"].width = 66
wsI.column_dimensions["B"].width = 4
for i in range(NM + 2):
    wsI.column_dimensions[L(3 + i)].width = 13
wsI.row_dimensions[5].height = 75

# ---------------------------------------------------------------- Reparto
wsR = wb.create_sheet("Reparto")
wsR["A1"] = "REPARTO 1.000 / 1.000 / 1.000: qué queda realmente por unidad vendida (canal pasarela; GENIO asume cargos según Parametros). No decide por el fundador."
wsR["A1"].font = BOLD
cases = [("OS referido, pagos 1-3", "os", "com_t1"), ("OS referido, pago 4+", "os", "com_t2"), ("OS no referido", "os", None),
         ("Personal referido", "p", "com_p"), ("Personal no referido", "p", None)]
labels = ["Precio de lista (CLP)", "Cobrado al cliente, IVA incluido", "IVA débito", "Neto sin IVA", "Cargo pasarela (asumido por GENIO)",
          "Comisión afiliado", "Costo IA/cloud (OS: pago + gratuitos prorrateados; Personal: infra mensual 1 mes)", "Soporte (OS por mes; Personal: alta)",
          "REMANENTE tras IVA, cargos, comisión y costos variables", "  menos objetivo fundador", "OPERACIÓN DISPONIBLE (tras fundador)",
          "  objetivo operación (incluye impuestos/cargos)", "Diferencia vs objetivo operación (negativo = déficit)", "Remanente como % del precio cobrado",
          "Memo: objetivo vendedor (nominal)"]
RR = {k: 4 + i for i, k in enumerate(["lista", "cobrado", "iva", "neto", "fee", "com", "cloud", "sop", "rem", "fund", "op", "objop", "dif", "pct", "vend"])}
for i, lab in enumerate(labels):
    wsR.cell(row=4 + i, column=1, value=lab)
RCOL = {}
col = 2
for pm, pml in [(1, "PRECIO FINAL (3.000 incl. IVA)"), (0, "PRECIO NETO + IVA")]:
    wsR.cell(row=2, column=col, value=pml).font = BOLD
    for (cn, pr, ck) in cases:
        cl = L(col)
        RCOL[(pm, cn)] = cl
        h = wsR.cell(row=3, column=col, value=cn); h.font = BOLD; h.fill = HFILL; h.alignment = Alignment(wrap_text=True)
        pk = "precio_os" if pr == "os" else "precio_p"
        wsR["%s%d" % (cl, RR["lista"])] = "=" + P(pk)
        wsR["%s%d" % (cl, RR["cobrado"])] = ("=%s%d" % (cl, RR["lista"])) if pm == 1 else "=ROUND(%s%d*(1+%s),0)" % (cl, RR["lista"], P("iva_ef"))
        wsR["%s%d" % (cl, RR["neto"])] = "=ROUND(%s%d/(1+%s),0)" % (cl, RR["cobrado"], P("iva_ef"))
        wsR["%s%d" % (cl, RR["iva"])] = "=%s%d-%s%d" % (cl, RR["cobrado"], cl, RR["neto"])
        wsR["%s%d" % (cl, RR["fee"])] = "=ROUND((%s%d*%s+%s)*%s,0)" % (cl, RR["cobrado"], P("pas_pct_ef"), P("pas_fijo_ef"), P("asume"))
        wsR["%s%d" % (cl, RR["com"])] = ("=" + P(ck)) if ck else "=0"
        wsR["%s%d" % (cl, RR["cloud"])] = ("=ROUND(%s+%s*%s,0)" % (P("costo_os_ef"), P("ratio_gratis"), P("costo_gratis_ef"))) if pr == "os" else "=ROUND(%s,0)" % P("costo_pers_ef")
        wsR["%s%d" % (cl, RR["sop"])] = ("=" + P("sop_os")) if pr == "os" else "=" + P("sop_p_alta")
        wsR["%s%d" % (cl, RR["rem"])] = "=%s%d-%s%d-%s%d-%s%d-%s%d" % (cl, RR["neto"], cl, RR["fee"], cl, RR["com"], cl, RR["cloud"], cl, RR["sop"])
        wsR["%s%d" % (cl, RR["fund"])] = "=" + P("obj_fund")
        wsR["%s%d" % (cl, RR["op"])] = "=%s%d-%s%d" % (cl, RR["rem"], cl, RR["fund"])
        wsR["%s%d" % (cl, RR["objop"])] = "=" + P("obj_op")
        wsR["%s%d" % (cl, RR["dif"])] = "=%s%d-%s%d" % (cl, RR["op"], cl, RR["objop"])
        wsR["%s%d" % (cl, RR["pct"])] = "=%s%d/%s%d" % (cl, RR["rem"], cl, RR["cobrado"])
        wsR["%s%d" % (cl, RR["vend"])] = "=" + P("obj_vend")
        for k in RR:
            wsR["%s%d" % (cl, RR[k])].number_format = PCT if k == "pct" else NUM
        col += 1
    col += 1
base_r = 4 + len(labels) + 2
wsR.cell(row=base_r, column=1, value="OPCIONES para el incremento de 500 cuando la comisión baja de 1.000 a 500 (suscripción OS referida, pago 4+). Informativo: NO decide el fundador.").font = BOLD
opts = [("A. +500 al fundador", 500, 0, 0), ("B. +500 a operación GENIO", 0, 500, 0), ("C. +500 a reserva (reembolsos/contracargos/cloud)", 0, 0, 500),
        ("D. 250 fundador + 250 operación", 250, 250, 0), ("E. 500 sin asignar (queda en remanente)", 0, 0, 0)]
hdr = base_r + 1
wsR.cell(row=hdr, column=1, value="Opción").font = BOLD
heads = ["Fundador (precio final)", "Operación disp. (precio final)", "Reserva (precio final)", "Fundador (neto+IVA)", "Operación disp. (neto+IVA)", "Reserva (neto+IVA)"]
for j, h in enumerate(heads):
    c = wsR.cell(row=hdr, column=2 + j, value=h); c.font = BOLD; c.fill = HFILL; c.alignment = Alignment(wrap_text=True)
cl1 = RCOL[(1, "OS referido, pago 4+")]; cl0 = RCOL[(0, "OS referido, pago 4+")]
for i, (nm, f_, o_, rs_) in enumerate(opts):
    rr_ = hdr + 1 + i
    wsR.cell(row=rr_, column=1, value=nm)
    for j, (clx) in enumerate([cl1, cl0]):
        base = 2 + 3 * j
        # remanente en columna pago4+ ya incluye comisión 500. Opción: el fundador recibe obj_fund + f_ ; operación = rem - obj_fund - f_ - rs_ ; reserva rs_
        wsR.cell(row=rr_, column=base, value="=%s+%d" % (P("obj_fund"), f_)).number_format = NUM
        # operación: remanente - fundador(base+f_) - reserva
        wsR.cell(row=rr_, column=base + 1, value="=%s%d-%s%d-%d-%d" % (clx, RR["rem"], "", 0, 0, 0) if False else "=%s%d-%s-%d-%d" % (clx, RR["rem"], P("obj_fund"), f_, rs_)).number_format = NUM
        wsR.cell(row=rr_, column=base + 2, value=rs_).number_format = NUM
    # nota: opción B suma 500 a la operación: se interpreta como remanente asignado a operación; ya computado como (rem - fund - f - rs); para B f=0 y rs=0 => op incluye los 500 liberados
wsR.cell(row=hdr + len(opts) + 2, column=1, value="Lectura: 'Operación disp.' = remanente (que ya descuenta comisión 500, IVA, cargos y costos variables) - lo asignado a fundador y reserva. En A, C y D los 500 liberados salen de operación; en B y E permanecen en operación/remanente. 'Fundador' = objetivo 1.000 + la parte de los 500 asignada.")
wsR.cell(row=hdr + len(opts) + 3, column=1, value="Para ventas NO referidas el destino de la parte de comisión (1.000 / 500) no está fijado: la columna 'no referido' muestra el remanente completo sin asignar. Comparar con 'OS referido' para ver el tamaño de esa decisión pendiente.")
cq = RCOL[(1, "OS referido, pagos 1-3")]
cr = hdr + len(opts) + 6
wsR.cell(row=cr, column=1, value="CONCILIACIÓN con el contable (OS referido pagos 1-3, precio final 3.000, canal pasarela)").font = BOLD
conc = [
    ("Neto - pasarela neta de IVA - comisión - fundador (sin nube ni soporte)", "=%s%d-ROUND(%s%d*%s,0)-%s%d-%s%d" % (cq, RR["neto"], cq, RR["cobrado"], P("pasarela_pct"), cq, RR["com"], cq, RR["fund"])),
    ("(-) nube prorrateada original (400 + 2 x 30)", "=-ROUND(%s+%s*%s,0)" % (P("costo_os"), P("ratio_gratis"), P("costo_gratis"))),
    ("(-) soporte", "=-%s%d" % (cq, RR["sop"])),
    ("-> Operación disponible con supuestos ORIGINALES (esperado -164)", None),
    ("(-) IVA no recuperable de la pasarela (125 vs 105)", "=-(%s%d-ROUND(%s%d*%s,0))" % (cq, RR["fee"], cq, RR["cobrado"], P("pasarela_pct"))),
    ("(-) IVA de nube sin crédito sobre el costo por usuario OS (19% de 400)", "=-ROUND(%s*%s,0)" % (P("costo_os"), P("k_nube"))),
    ("-> Operación disponible tras ajustes pedidos (remanente 836 -> 740 antes de fundador: -20 y -76)", None),
    ("(-) extensión consistente: IVA de nube sobre usuarios gratuitos prorrateados", "=-(ROUND(%s+%s*%s,0)-ROUND(%s+%s*%s,0)-ROUND(%s*%s,0))" % (P("costo_os_ef"), P("ratio_gratis"), P("costo_gratis_ef"), P("costo_os"), P("ratio_gratis"), P("costo_gratis"), P("costo_os"), P("k_nube"))),
    ("-> Operación disponible MODELO ACTUAL (debe igualar Reparto fila 'OPERACIÓN DISPONIBLE')", None),
    ("Control: diferencia con la celda del modelo", None),
]
for i, (lab, f) in enumerate(conc):
    rr_ = cr + 1 + i
    wsR.cell(row=rr_, column=1, value=lab)
    if f: wsR.cell(row=rr_, column=2, value=f).number_format = NUM
b0 = cr + 1
wsR.cell(row=b0 + 3, column=2, value="=SUM(B%d:B%d)" % (b0, b0 + 2)).number_format = NUM
wsR.cell(row=b0 + 6, column=2, value="=B%d+B%d+B%d" % (b0 + 3, b0 + 4, b0 + 5)).number_format = NUM
wsR.cell(row=b0 + 8, column=2, value="=B%d+B%d" % (b0 + 6, b0 + 7)).number_format = NUM
wsR.cell(row=b0 + 9, column=2, value="=B%d-%s%d" % (b0 + 8, cq, RR["op"])).number_format = NUM
wsR.column_dimensions["A"].width = 70
for j in range(2, 16):
    wsR.column_dimensions[L(j)].width = 16
wsR.row_dimensions[3].height = 48

# ---------------------------------------------------------------- Equilibrio
wsQ = wb.create_sheet("Equilibrio")
wsQ["A1"] = "EQUILIBRIO, CAJA MÍNIMA, PÉRDIDA MÁXIMA Y SENSIBILIDAD (cálculos de régimen estable, OS de pago, canal pasarela, base de Parametros)"
wsQ["A1"].font = BOLD
wsQ["A3"] = "A. Contribución unitaria mensual OS por suscriptor (pago 4+ salvo indicación) y punto de equilibrio de costos fijos"
wsQ["A3"].font = BOLD
wsQ["A4"] = "Costos fijos recurrentes mensuales (hosting base + asesoría + otros)"
wsQ["B4"] = "=%s+%s+%s" % (P("host_base"), P("asesoria"), P("otros_fijos"))
wsQ["B4"].number_format = NUM
hd = ["Precio final, no referido", "Precio final, referido pago 4+ (500)", "Precio final, referido pago 1-3 (1.000)", "Neto+IVA, no referido", "Neto+IVA, referido pago 4+ (500)", "Neto+IVA, referido pago 1-3 (1.000)"]
for j, h in enumerate(hd):
    c = wsQ.cell(row=5, column=2 + j, value=h); c.font = BOLD; c.fill = HFILL; c.alignment = Alignment(wrap_text=True)
qlab = ["Cobrado con IVA", "Neto", "Cargo pasarela", "Comisión", "Cloud + gratuitos", "Soporte", "CONTRIBUCIÓN por suscriptor-mes", "Suscriptores OS para cubrir costos fijos (ROUNDUP)", "Contribución % del neto"]
for i, lab in enumerate(qlab):
    wsQ.cell(row=6 + i, column=1, value=lab)
spec = [(1, None), (1, "com_t2"), (1, "com_t1"), (0, None), (0, "com_t2"), (0, "com_t1")]
for j, (pm, ck) in enumerate(spec):
    cl = L(2 + j)
    wsQ["%s6" % cl] = "=" + P("lista_os") if pm == 1 else "=ROUND(%s*(1+%s),0)" % (P("precio_os"), P("iva_ef"))
    wsQ["%s7" % cl] = "=ROUND(%s6/(1+%s),0)" % (cl, P("iva_ef"))
    wsQ["%s8" % cl] = "=ROUND((%s6*%s+%s)*%s,0)" % (cl, P("pas_pct_ef"), P("pas_fijo_ef"), P("asume"))
    wsQ["%s9" % cl] = ("=" + P(ck)) if ck else "=0"
    wsQ["%s10" % cl] = "=ROUND(%s+%s*%s,0)" % (P("costo_os_ef"), P("ratio_gratis"), P("costo_gratis_ef"))
    wsQ["%s11" % cl] = "=" + P("sop_os")
    wsQ["%s12" % cl] = "=%s7-%s8-%s9-%s10-%s11" % (cl, cl, cl, cl, cl)
    wsQ["%s13" % cl] = '=IF(%s12<=0,"no cubre",ROUNDUP($B$4/%s12,0))' % (cl, cl)
    wsQ["%s14" % cl] = "=%s12/%s7" % (cl, cl)
    for rr_ in range(6, 14): wsQ["%s%d" % (cl, rr_)].number_format = NUM
    wsQ["%s14" % cl].number_format = PCT
wsQ["A16"] = "Nota: el punto de equilibrio dinámico (con costo inicial, hosting por tramos, cohortes y Personal) está en 'Escenarios' (primer mes con resultado >= 0, caja mínima, pérdida máxima)."
# B. Sensibilidad
wsQ["A18"] = "B. Sensibilidad de la contribución por suscriptor OS referido pago 4+ (precio final) a multiplicador de costo IA/cloud (filas) y comisión de plataforma % (columnas); IVA efectivo de Parametros"
wsQ["A18"].font = BOLD
fees = [0.0, 0.035, 0.05, 0.15, 0.30]
mults = [0.5, 1, 2, 3, 5, 8]
wsQ["A19"] = "Mult. cloud \\ comisión plataforma"
for j, fv in enumerate(fees):
    c = wsQ.cell(row=19, column=2 + j, value=fv); c.number_format = PCT; c.fill = INFILL; c.font = BLUE
for i, mv in enumerate(mults):
    c = wsQ.cell(row=20 + i, column=1, value=mv); c.fill = INFILL; c.font = BLUE
    for j in range(len(fees)):
        cl = L(2 + j)
        wsQ["%s%d" % (cl, 20 + i)] = "=ROUND($B$7,0)-ROUND(%s$19*$B$6,0)-%s-ROUND($A%d*(%s+%s*%s),0)-%s" % (cl, P("com_t2"), 20 + i, P("costo_os_ef"), P("ratio_gratis"), P("costo_gratis_ef"), P("sop_os"))
        wsQ["%s%d" % (cl, 20 + i)].number_format = NUM
wsQ["A27"] = "C. Sensibilidad a IVA (neto por cobro de 3.000 precio final) y mezcla de precio"
wsQ["A27"].font = BOLD
ivas = [0.0, 0.19]
wsQ["A28"] = "IVA aplicado"; wsQ["A29"] = "Neto precio final 3.000"; wsQ["A30"] = "Neto con precio neto 3.000 (se agrega IVA)"
for j, iv in enumerate(ivas):
    cl = L(2 + j)
    c = wsQ["%s28" % cl]; c.value = iv; c.number_format = PCT; c.fill = INFILL; c.font = BLUE
    wsQ["%s29" % cl] = "=ROUND(%s/(1+%s28),0)" % (P("precio_os"), cl)
    wsQ["%s30" % cl] = "=%s" % P("precio_os")
    wsQ["%s29" % cl].number_format = NUM; wsQ["%s30" % cl].number_format = NUM
# D. limites comerciales
wsQ["A33"] = "D. Límites comerciales posibles: comisión total esperada por suscriptor referido según tope de meses comisionables (supervivencia s = 1-churn_ref-impago, base)"
wsQ["A33"].font = BOLD
wsQ["A34"] = "Supervivencia mensual s"; wsQ["B34"] = "=1-%s-%s" % (P("churn_ref"), P("impago")); wsQ["B34"].number_format = '0.0000'
lh = ["Tope de pagos comisionables L", "Pagos esperados (1-s^L)/(1-s)", "Pagos esperados en tramo 1", "Pagos esperados en tramo 2 (hasta L)", "Comisión esperada por referido (CLP)", "Neto esperado por referido (precio final)", "Comisión / neto"]
for j, h in enumerate(lh):
    c = wsQ.cell(row=35, column=1 + j, value=h); c.font = BOLD; c.fill = HFILL; c.alignment = Alignment(wrap_text=True)
for i, Lv in enumerate([3, 6, 12, 24, 60]):
    rr_ = 36 + i
    c = wsQ.cell(row=rr_, column=1, value=Lv); c.fill = INFILL; c.font = BLUE
    wsQ["B%d" % rr_] = "=IF($B$34=1,A%d,(1-$B$34^A%d)/(1-$B$34))" % (rr_, rr_)
    wsQ["C%d" % rr_] = "=IF($B$34=1,MIN(A%d,%s),(1-$B$34^MIN(A%d,%s))/(1-$B$34))" % (rr_, P("n_t1"), rr_, P("n_t1"))
    wsQ["D%d" % rr_] = "=B%d-C%d" % (rr_, rr_)
    wsQ["E%d" % rr_] = "=ROUND(C%d*%s+D%d*%s,0)" % (rr_, P("com_t1"), rr_, P("com_t2"))
    wsQ["F%d" % rr_] = "=ROUND(B%d*ROUND(%s/(1+%s),0),0)" % (rr_, P("lista_os"), P("iva_ef"))
    wsQ["G%d" % rr_] = "=E%d/F%d" % (rr_, rr_)
    for cc in "BCD": wsQ["%s%d" % (cc, rr_)].number_format = '0.00'
    for cc in "EF": wsQ["%s%d" % (cc, rr_)].number_format = NUM
    wsQ["G%d" % rr_].number_format = PCT
wsQ["A42"] = "Interpretación: un tope de L pagos acota el desembolso por referido; las comisiones sobre pagos tardíos (500) son pequeñas por la supervivencia, pero son lo que erosiona el margen en cohortes longevas."
wsQ["A44"] = "E. Cupo de prueba: costo de 1.000 usuarios de prueba según días/semana, semanas y factor de abuso (costo/día de Parametros, NO VERIFICADO)"
wsQ["A44"].font = BOLD
for j, h in enumerate(["Días/sem", "Semanas", "Abuso (x cuentas)", "Costo por usuario", "Costo 1.000 usuarios reales", "Costo si 1.000 'conversiones' requieren pruebas (conv. base)"]):
    c = wsQ.cell(row=45, column=1 + j, value=h); c.font = BOLD; c.fill = HFILL; c.alignment = Alignment(wrap_text=True)
combos = [(1, 2, 1), (1, 4, 1), (2, 4, 1), (2, 8, 1), (2, 8, 3), (2, 12, 3)]
for i, (d, s_, a_) in enumerate(combos):
    rr_ = 46 + i
    for j, v in enumerate([d, s_, a_]):
        c = wsQ.cell(row=rr_, column=1 + j, value=v); c.fill = INFILL; c.font = BLUE
    wsQ["D%d" % rr_] = "=A%d*B%d*%s" % (rr_, rr_, P("costo_dia_ef"))
    wsQ["E%d" % rr_] = "=ROUND(1000*C%d*D%d,0)" % (rr_, rr_)
    wsQ["F%d" % rr_] = "=ROUND(1000/%s*C%d*D%d,0)" % (P("conv_prueba"), rr_, rr_)
    for cc in "DEF": wsQ["%s%d" % (cc, rr_)].number_format = NUM
wsQ["A54"] = "F. Caja mínima y pérdida máxima (de las hojas del motor)"
wsQ["A54"].font = BOLD
for j, (m, n) in enumerate(cols):
    c = wsQ.cell(row=55, column=2 + j, value="%s %d" % (m, n)); c.font = BOLD; c.fill = HFILL
for i, (k, lab) in enumerate([("caja_min", "Caja mínima"), ("mes_min", "Mes de la caja mínima"), ("perd_max", "Pérdida acumulada máxima"), ("fin_nec", "Financiamiento necesario"), ("libre_min", "Caja libre mínima tras reserva"), ("mes_eq", "Primer mes resultado >= 0")]):
    wsQ.cell(row=56 + i, column=1, value=lab)
    for j, (m, n) in enumerate(cols):
        sh = ("Esc_%d" if m == "Base" else "Adv_%d") % n
        if m == "Adverso" and n == 0: sh = "Esc_0"
        c = wsQ.cell(row=56 + i, column=2 + j, value="=" + ENG[sh][0][k]); c.number_format = NUM
wsQ.column_dimensions["A"].width = 60
for j in range(2, 13): wsQ.column_dimensions[L(j)].width = 17
wsQ.row_dimensions[5].height = 48

# hoja LEEME
wsL = wb.create_sheet("LEEME", 0)
lines = [
    "MODELO FINANCIERO GENIO.OS / GENIO Personal - Misión N22, Equipo C. Fecha base 2026-11-28. Chile, CLP.",
    "Estado: SIMULACIÓN. Ningún valor es tarifa aprobada, dictamen legal ni compromiso. Solo el IVA 19% (DL 825 art. 14) está VERIFICADO en fuente oficial; el resto son supuestos/NO VERIFICADOS/PENDIENTES (ver columna F de Parametros).",
    "Hojas: Parametros (entradas) | Escenarios (0, 50, 1000, 2000, 10000 base y adverso) | Mensual (escenario activo, 24 meses por producto) | Esc_* y Adv_* (mismo motor, N fijo) | Influencer (2.000 conversiones, cohortes, estrés) | Equilibrio | Reparto.",
    "Todos los cálculos son fórmulas de Excel. Cambie solo celdas amarillas de Parametros (y amarillas en Influencer/Equilibrio).",
    "Redondeo: importes en CLP con ROUND(x,0); número de clientes se mantiene fraccionario (esperanza matemática) y se redondea al convertir a CLP.",
    "No se modelan: impuesto a la renta (régimen pendiente), IVA con rezago de pago, tarifas reales de pasarela/tienda, PulgaMercado (GENIO no recauda dinero de terceros en el escenario inicial).",
    "Definición de N: clientes ÚNICOS de pago al cierre del mes 12; quien compra OS y Personal cuenta una vez.",
]
for i, t in enumerate(lines):
    wsL.cell(row=1 + i, column=1, value=t)
wsL.column_dimensions["A"].width = 180

wb.save(OUT)
print("OK", OUT, "hojas:", wb.sheetnames)
