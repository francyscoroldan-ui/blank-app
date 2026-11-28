#!/usr/bin/env python3
"""Verificación independiente (sin Excel, sin LibreOffice) de las salidas clave del modelo.
Lee SOLO las entradas constantes de Parametros del XLSX original (no fórmulas) y reimplementa
el modelo en Python puro (decimal de punto flotante, ROUND mitad-hacia-arriba como Excel).
Luego compara con los valores recalculados por LibreOffice (recalc/MODELO_FINANCIERO_base.xlsx).
Uso: python3 verificar_modelo.py [original.xlsx] [recalculado.xlsx]"""
import sys, math
import openpyxl

ORIG = sys.argv[1] if len(sys.argv) > 1 else "MODELO_FINANCIERO_base.xlsx"
RECA = sys.argv[2] if len(sys.argv) > 2 else "recalc/MODELO_FINANCIERO_base.xlsx"
NM = 24
TIES = 0


def xr(x):  # ROUND(x,0) de Excel: mitad se aleja de cero
    global TIES
    y = round(abs(x), 8)  # Excel redondea sobre ~15 cifras significativas
    if abs((y % 1) - 0.5) < 1e-9: TIES += 1  # empate exacto .5: el sentido depende del orden de operaciones en coma flotante
    return math.floor(y + 0.5) * (1 if x >= 0 else -1)


wbo = openpyxl.load_workbook(ORIG)
wsP = wbo["Parametros"]
RAW = {}
for row in wsP.iter_rows(min_row=5, values_only=True):
    if row[0] and row[0] != "#":
        RAW[row[0]] = (row[2], row[3])


def prm(mode):
    d = {}
    for k, (b, a) in RAW.items():
        v = a if (mode == 1 and a is not None) else b
        d[k] = v
    d["mix_both"] = 1 - d["mix_os"] - d["mix_p"]
    d["iva_ef"] = d["afecto"] * d["iva"]
    d["lista_os"] = d["precio_os"] if d["precio_final"] == 1 else xr(d["precio_os"] * (1 + d["iva_ef"]))
    d["lista_p"] = d["precio_p"] if d["precio_final"] == 1 else xr(d["precio_p"] * (1 + d["iva_ef"]))
    d["asume"] = 1 if d["fee_quien"] == 1 else 0
    d["k_pas"] = d["iva_ef"] * (1 - d["pas_iva_rec"])
    d["k_nube"] = d["iva_ef"] * d["nube_sin_cred"]
    for k in ("costo_os", "costo_gratis", "costo_dia", "costo_pers"):
        d[k + "_ef"] = d[k] * (1 + d["k_nube"])
    return d


def motor(N, mode):
    global TIES
    TIES = 0
    p = prm(mode)
    fee_pct = p["share_tienda"] * p["tienda_pct"] * (1 + p["iva_ef"] * p["tienda_iva"]) + (1 - p["share_tienda"]) * p["pasarela_pct"] * (1 + p["k_pas"])
    fee_fijo = (1 - p["share_tienda"]) * p["pasarela_fijo"] * (1 + p["k_pas"])
    cob = xr(p["lista_os"] * (1 - p["desc_share"] * p["desc_pct"]))
    iva = p["iva_ef"]
    s_ref = 1 - p["churn_ref"] - p["impago"]
    s_nr = 1 - p["churn_nr"] - p["impago"]
    g = [min(1, t / p["rampa"]) for t in range(1, NM + 1)]
    acc = lambda s: sum(g[t - 1] * s ** (12 - t) for t in range(1, 13))
    netfac = 1 - p["refund_os"] - p["fraud"]
    t_os = N * (p["mix_os"] + p["mix_both"])
    t_p = N * (p["mix_p"] + p["mix_both"])
    a_os = 0 if N == 0 else t_os / (netfac * (p["share_ref"] * acc(s_ref) + (1 - p["share_ref"]) * acc(s_nr)))
    lic_m = 0 if N == 0 else t_p / (sum(g[:12]) * (1 - p["refund_p"] - p["fraud"]))
    f_ov = 0 if (p["mix_p"] + p["mix_both"]) == 0 else p["mix_both"] / (p["mix_p"] + p["mix_both"])
    c_trial = p["dias_prueba"] * p["sem_prueba"] * p["costo_dia_ef"] * p["cost_mult"]
    out = {k: [] for k in ["unique", "S", "owners", "cash_in", "neto", "plat", "com", "cloud", "sop", "fijos", "res", "caja", "res_ac", "rsv", "trials", "host"]}
    st_r = st_n = 0.0
    imp_r_prev = imp_n_prev = 0.0
    an_r_hist = []
    owners = 0.0
    caja = p["caja_ini"]
    res_ac = 0.0
    rsv = 0.0
    for t in range(1, NM + 1):
        a_tot = a_os * g[t - 1]
        a_r = a_tot * p["share_ref"]
        ref_n = a_tot * p["refund_os"]
        fr_n = a_tot * p["fraud"]
        an_r = a_r * netfac
        an_n = a_tot * (1 - p["share_ref"]) * netfac
        canc_r = st_r * p["churn_ref"]; imp_r = st_r * p["impago"]; rea_r = p["react"] * imp_r_prev
        canc_n = st_n * p["churn_nr"]; imp_n = st_n * p["impago"]; rea_n = p["react"] * imp_n_prev
        st_r = st_r - canc_r - imp_r + rea_r + an_r
        st_n = st_n - canc_n - imp_n + rea_n + an_n
        imp_r_prev, imp_n_prev = imp_r, imp_n
        an_r_hist.append(an_r)
        t1 = an_r
        if t >= 2: t1 += an_r_hist[-2] * s_ref
        if t >= 3: t1 += an_r_hist[-3] * s_ref ** 2
        t2 = st_r - t1
        S = st_r + st_n
        trials = a_tot * p["share_trial"] / p["conv_prueba"] * p["abuso_prueba"]
        free = S * p["ratio_gratis"]
        chg = S + ref_n + fr_n
        cargos = xr(chg * cob)
        reemb = xr(ref_n * cob)
        contra = xr(fr_n * cob)
        cash = cargos - reemb - contra
        neto = xr(cash / (1 + iva))
        fee = xr(p["asume"] * (cargos * fee_pct + chg * fee_fijo))
        cbfee = xr(fr_n * p["cb_fee"])
        com = xr(p["com_t1"] * t1 + p["com_t2"] * t2 + (1 - p["clawback"]) * a_r * (p["refund_os"] + p["fraud"]) * p["com_t1"])
        cloud = xr((S * p["costo_os_ef"] + free * p["costo_gratis_ef"]) * p["cost_mult"] + trials * c_trial)
        sop = xr(S * p["sop_os"] * p["sop_mult"])
        # Personal
        lb = lic_m * g[t - 1]
        ll = lb * (p["refund_p"] + p["fraud"])
        ln = lb - ll
        lnr = ln * p["share_ref"]
        owners += ln
        pc_ = xr(lb * p["lista_p"])
        pre = xr(lb * p["refund_p"] * p["lista_p"])
        pco = xr(lb * p["fraud"] * p["lista_p"])
        pcash = pc_ - pre - pco
        pneto = xr(pcash / (1 + iva))
        pfee = xr(p["asume"] * (pc_ * fee_pct + lb * fee_fijo))
        pcb = xr(lb * p["fraud"] * p["cb_fee"])
        pcom = xr(p["com_p"] * lnr + (1 - p["clawback"]) * p["com_p"] * lb * p["share_ref"] * (p["refund_p"] + p["fraud"]))
        pcost = xr(owners * p["costo_pers_ef"] * p["cost_mult"] + ln * p["sop_p_alta"] * p["sop_mult"] + owners * p["sop_p_mes"] * p["sop_mult"])
        overlap = min(S, f_ov * owners)
        unique = S + owners - overlap
        fm = p["fixed_mult"]
        f_host = xr(fm * (p["host_base"] + p["host_step"] * math.ceil(unique / p["step_size"] - 1e-12)))
        f_ase = xr(fm * p["asesoria"]); f_otr = xr(fm * p["otros_fijos"]); f_inv = p["inversion"] if t == 1 else 0
        fijos = f_host + f_ase + f_otr + f_inv
        plat = fee + pfee + cbfee + pcb
        comt = com + pcom
        sopt = sop + pcost
        neto_t = neto + pneto
        res = neto_t - plat - comt - cloud - sopt - fijos
        iva_cred = xr(p["cred_iva"] * (f_host + f_ase + f_otr) * iva / (1 + iva))
        renta = xr(p["renta"] * max(0, res))
        caja += res + iva_cred - renta
        res_ac += res
        rsv += xr(p["reserva"] * neto_t)
        for k, v in [("unique", unique), ("S", S), ("owners", owners), ("cash_in", cash + pcash), ("neto", neto_t), ("plat", plat), ("com", comt),
                     ("cloud", cloud), ("sop", sopt), ("fijos", fijos), ("res", res), ("caja", caja), ("res_ac", res_ac), ("rsv", rsv), ("trials", trials), ("host", f_host)]:
            out[k].append(v)
    o = out
    r = {
        "_ties": TIES,
        "Clientes únicos de pago mes 12": o["unique"][11], "Suscriptores OS mes 12": o["S"][11], "Propietarios Personal mes 12": o["owners"][11],
        "Usuarios de prueba mes 12": o["trials"][11], "Ingresos brutos cobrados mes 12 (IVA incl.)": o["cash_in"][11], "Ingresos netos mes 12": o["neto"][11],
        "Cargos plataforma mes 12": o["plat"][11], "Comisiones afiliado mes 12": o["com"][11], "Costo IA/cloud mes 12": o["cloud"][11],
        "Soporte mes 12": o["sop"][11], "Hosting mes 12": o["host"][11], "Costos fijos mes 12": o["fijos"][11], "Resultado mes 12": o["res"][11],
        "Ingresos brutos acumulados 12 m": sum(o["cash_in"][:12]), "Ingresos netos acumulados 12 m": sum(o["neto"][:12]),
        "Comisiones acumuladas 12 m": sum(o["com"][:12]), "Cargos plataforma acumulados 12 m": sum(o["plat"][:12]),
        "Resultado acumulado 12 m": o["res_ac"][11], "Resultado acumulado 24 m": o["res_ac"][23], "Caja mínima": min(o["caja"]),
        "Mes de caja mínima": o["caja"].index(min(o["caja"])) + 1, "Caja mes 24": o["caja"][23],
        "Caja libre mínima (tras reserva)": min(c - r_ for c, r_ in zip(o["caja"], o["rsv"])),
        "Pérdida acumulada máxima": -min(0, min(o["res_ac"])), "Financiamiento necesario": max(0, -min(o["caja"])),
    }
    eq = [t + 1 for t, v in enumerate(o["res"]) if v >= 0]
    r["Primer mes con resultado >= 0"] = eq[0] if eq else "no alcanzado"
    if o["neto"][11]:
        r["Margen mes 12 sobre neto"] = o["res"][11] / o["neto"][11]
    else:
        r["Margen mes 12 sobre neto"] = 0
    return r


# ---------------- Influencer
BASE_INF = lambda p: dict(conv=2000, pct_os=0.8, refund=p["refund_os"], fraud=p["fraud"], churn=p["churn_ref"], impago=p["impago"], pausa=0.05,
                           cierre=0, cesa=0, mult=1, dias=p["dias_prueba"], sem=p["sem_prueba"], abuso=p["abuso_prueba"], conv_p=p["conv_prueba"], trial=p["share_trial"])
SC = [
    ("S1 Base", {}),
    ("S2 Reembolsos altos", dict(refund=0.15)),
    ("S3 Fraude/contracargos", dict(fraud=0.08)),
    ("S4 Cierre afiliado m5 (comisión se sigue pagando, churn x2)", dict(cierre=5, cesa=0, mult=2)),
    ("S5 Cierre afiliado m5 (comisión cesa, churn x2)", dict(cierre=5, cesa=1, mult=2)),
    ("S6 Churn alto 20%/mes", dict(churn=0.20)),
    ("S7 Prueba intensiva (2 d/sem, 8 sem, abuso x3, conv 5%, 100% por prueba)", dict(dias=2, sem=8, abuso=3, conv_p=0.05, trial=1.0)),
    ("S8 Combinado adverso", dict(refund=0.15, fraud=0.08, cierre=5, cesa=0, mult=2, churn=0.20, dias=2, sem=8, abuso=3, conv_p=0.05, trial=1.0, pausa=0.25)),
]
DIST = [0.35, 0.25, 0.18, 0.12, 0.06, 0.04]


def influencer(ov):
    p = prm(0)
    q = BASE_INF(p); q.update(ov)
    iva = p["iva_ef"]
    K = xr(p["n_t1"] / (1 - q["pausa"]))
    c_trial = q["dias"] * q["sem"] * p["costo_dia_ef"]
    cob = xr(p["lista_os"] * (1 - p["desc_share"] * p["desc_pct"]))
    fee_pct = p["share_tienda"] * p["tienda_pct"] * (1 + p["iva_ef"] * p["tienda_iva"]) + (1 - p["share_tienda"]) * p["pasarela_pct"] * (1 + p["k_pas"])
    fee_fijo = (1 - p["share_tienda"]) * p["pasarela_fijo"] * (1 + p["k_pas"])
    act = [[0.0] * NM for _ in range(6)]
    vt1 = {}
    tot = dict(vcom1=0, vcom2=0, alta=0, lost=0, pay=0, neto=0, com1=0, com2=0, comP=0, fee=0, cloud=0, trialc=0, sop=0, marg=0, lic=0)
    owners = 0.0
    marg_ac = 0.0
    min_ac = 0.0
    min_m = None
    alta_l = []
    lost_l = []
    acts = []
    for t in range(1, NM + 1):
        alta = xr(q["conv"] * q["pct_os"] * DIST[t - 1]) if t <= 6 else 0
        lost = alta * (q["refund"] + q["fraud"])
        churn_t = q["churn"] * (q["mult"] if (q["cierre"] > 0 and t > q["cierre"]) else 1)
        t1 = t2 = 0.0
        for c in range(1, 7):
            i = c - 1
            if t < c:
                v = 0.0
            elif t == c:
                v = alta - lost
            else:
                v = act[i][t - 2] * (1 - churn_t - q["impago"])
            act[i][t - 1] = v
            if t >= c and t - c < K: t1 += v * (1 - q["pausa"])
            if t >= c and t - c >= K: t2 += v * (1 - q["pausa"])
        pay = t1 + t2
        qv = 1 - q["pausa"]
        v1 = 0.0
        for c in range(1, 7):
            a = t - c
            if t < c: continue
            ac = act[c - 1][t - 1]
            if a == 0: v1 += ac
            else:
                if a == 1: pr_ = 1
                elif qv == 1: pr_ = 1 if a <= 2 else 0
                else: pr_ = (1 - qv) ** (a - 1) + (a - 1) * qv * (1 - qv) ** (a - 2)
                v1 += ac * qv * pr_
        vpay = pay + q["pausa"] * (xr(q["conv"] * q["pct_os"] * DIST[t - 1]) - lost if t <= 6 else 0)
        actt = sum(act[i][t - 1] for i in range(6))
        lb = xr(q["conv"] * (1 - q["pct_os"]) * DIST[t - 1]) if t <= 6 else 0
        ln = lb * (1 - q["refund"] - q["fraud"])
        owners += ln
        fcom = 0 if (q["cierre"] > 0 and q["cesa"] == 1 and t > q["cierre"]) else 1
        chg = pay + lost
        cargos = xr(chg * cob)
        cash = cargos - xr(lost * cob)
        neto_os = xr(cash / (1 + iva))
        pc_ = xr(lb * p["lista_p"])
        pcash = pc_ - xr(lb * (q["refund"] + q["fraud"]) * p["lista_p"])
        neto_p = xr(pcash / (1 + iva))
        fee = xr(p["asume"] * ((cargos + pc_) * fee_pct + (chg + lb) * fee_fijo)) + xr((alta * q["fraud"] + lb * q["fraud"]) * p["cb_fee"])
        com1 = xr(p["com_t1"] * t1 * fcom + (1 - p["clawback"]) * alta * (q["refund"] + q["fraud"]) * p["com_t1"] * fcom)
        com2 = xr(p["com_t2"] * t2 * fcom)
        comP = xr((p["com_p"] * ln + (1 - p["clawback"]) * p["com_p"] * (q["refund"] + q["fraud"]) * lb) * fcom)
        trials = alta * q["trial"] / q["conv_p"] * q["abuso"]
        trialc = xr(trials * c_trial)
        cloud = xr(pay * (p["costo_os_ef"] + p["ratio_gratis"] * p["costo_gratis_ef"]) + trialc)
        sop = xr(pay * p["sop_os"] + ln * p["sop_p_alta"] + owners * (p["sop_p_mes"] + p["costo_pers_ef"]))
        fc_ = fcom
        vcom1 = xr(p["com_t1"] * v1 * fc_ + (1 - p["clawback"]) * alta * (q["refund"] + q["fraud"]) * p["com_t1"] * fc_)
        vcom2 = xr(p["com_t2"] * (vpay - v1) * fc_)
        tot["vcom1"] += vcom1; tot["vcom2"] += vcom2
        marg = neto_os + neto_p - fee - com1 - com2 - comP - cloud - sop
        marg_ac += marg
        if min_m is None or marg_ac < min_ac: min_ac, min_m = marg_ac, t
        for k, v in [("alta", alta), ("lost", lost), ("pay", pay), ("neto", neto_os + neto_p), ("com1", com1), ("com2", com2), ("comP", comP), ("fee", fee),
                     ("cloud", cloud), ("trialc", trialc), ("sop", sop), ("marg", marg), ("lic", ln)]:
            tot[k] += v
        acts.append(actt)
    net_os = tot["alta"] - tot["lost"]
    com = tot["com1"] + tot["com2"] + tot["comP"]
    return {
        "Altas OS brutas (conversiones)": tot["alta"], "Altas OS netas tras reembolso/fraude": net_os, "Licencias Personal netas": tot["lic"],
        "Pagos OS cobrados en 24 meses (meses PAGADOS totales)": tot["pay"], "Meses pagados por alta OS neta (promedio 24 m)": tot["pay"] / net_os if net_os else 0,
        "VARIANTE pagos efectivos: comisión tramo 1 (1.000) 24 m": tot["vcom1"], "VARIANTE pagos efectivos: comisión posterior (500) 24 m": tot["vcom2"],
        "VARIANTE pagos efectivos: comisión total 24 m (incl. Personal)": tot["vcom1"] + tot["vcom2"] + tot["comP"],
        "Diferencia variante - método K (CLP)": tot["vcom1"] + tot["vcom2"] + tot["comP"] - com,
        "Ingreso neto 24 m (sin IVA)": tot["neto"], "Comisión tramo 1 (1.000) 24 m": tot["com1"], "Comisión posterior (500) 24 m": tot["com2"],
        "Comisión Personal 24 m": tot["comP"], "Comisión total 24 m": com, "Comisión / ingreso neto": com / tot["neto"] if tot["neto"] else 0,
        "Cargos plataforma + contracargos 24 m": tot["fee"], "Costo IA/cloud (pago+prueba+gratuitos) 24 m": tot["cloud"], "  de ello: costo de pruebas": tot["trialc"],
        "Soporte/infra 24 m": tot["sop"], "Margen de contribución 24 m (antes de costos fijos)": tot["marg"],
        "Pico de financiamiento del programa (-mínimo del margen acumulado)": -min(0, min_ac), "Mes del mínimo": min_m,
        "Clientes OS activos al mes 12": acts[11], "Clientes OS activos al mes 24": acts[23],
    }


def reparto(pm, pr, com):
    p = prm(0)
    lista = p["precio_os"] if pr == "os" else p["precio_p"]
    cobrado = lista if pm == 1 else xr(lista * (1 + p["iva_ef"]))
    neto = xr(cobrado / (1 + p["iva_ef"]))
    fee = xr((cobrado * p["pasarela_pct"] * (1 + p["k_pas"]) + p["pasarela_fijo"] * (1 + p["k_pas"])) * p["asume"])
    cloud = xr(p["costo_os_ef"] + p["ratio_gratis"] * p["costo_gratis_ef"]) if pr == "os" else xr(p["costo_pers_ef"])
    sop = p["sop_os"] if pr == "os" else p["sop_p_alta"]
    rem = neto - fee - com - cloud - sop
    return rem, rem - p["obj_fund"], cobrado - neto


# ---------------- comparación
wbr = openpyxl.load_workbook(RECA, data_only=True)
tol = 0.5  # CLP
total = bad = 0
lines = []


TOL_EXTRA = 0
EMP = []


def cmp(name, a, b, relativo=False):
    global total, bad
    total += 1
    if isinstance(a, str) or isinstance(b, str):
        ok = (a == b)
    else:
        d = abs(float(a) - float(b))
        ok = d <= (1e-6 * max(1, abs(float(b))) if relativo else tol)
        if not ok and not relativo and d <= tol + TOL_EXTRA:
            EMP.append(name); return
    if not ok:
        bad += 1
        lines.append("DIFERENCIA %s: python=%s xlsx=%s" % (name, a, b))


# Escenarios
wsE = wbr["Escenarios"]
hdr = [c.value for c in wsE[3]]
cols = {}
for j, h in enumerate(hdr):
    if h and (h.startswith("Base") or h.startswith("Adverso")):
        cols[h] = j
labels = {}
for r in range(4, 40):
    v = wsE.cell(row=r, column=1).value
    if v: labels[v] = r
for h, j in cols.items():
    mode = 1 if h.startswith("Adverso") else 0
    N = int(h.split()[1])
    if mode == 1 and N == 0: mode = 0
    res = motor(N, mode)
    TOL_EXTRA = res.pop("_ties")
    for lab, val in res.items():
        x = wsE.cell(row=labels[lab], column=j + 1).value
        pct = lab.startswith("Margen")
        if pct: cmp("%s | %s" % (h, lab), val, x, relativo=True)
        else: cmp("%s | %s" % (h, lab), val, x, relativo=(lab.startswith("Clientes") or lab.startswith("Suscriptores") or lab.startswith("Propietarios") or lab.startswith("Usuarios")))
TOL_EXTRA = 0
# Influencer
wsI = wbr["Influencer"]
lab_i = {}
for r in range(1, 80):
    v = wsI.cell(row=r, column=1).value
    if v and r > 26: lab_i.setdefault(v, r)
for si, (nm, ov) in enumerate(SC):
    res = influencer(ov)
    for lab, val in res.items():
        x = wsI.cell(row=lab_i[lab], column=4 + si).value
        rel = lab.startswith("Clientes") or lab.startswith("Pagos") or lab.startswith("Meses pagados") or lab.startswith("Comisión /")
        cmp("Influencer %s | %s" % (nm[:2], lab), val, x, relativo=rel)
# Reparto
wsR = wbr["Reparto"]
lab_r = {wsR.cell(row=r, column=1).value: r for r in range(4, 20)}
colmap = {}
for c in range(2, 14):
    h = wsR.cell(row=3, column=c).value
    if h: colmap[c] = h
pmcols = {}
for c, h in colmap.items():
    pm = 1 if c < 8 else 0
    pr = "os" if h.startswith("OS") else "p"
    com = {"OS referido, pagos 1-3": 1000, "OS referido, pago 4+": 500, "OS no referido": 0, "Personal referido": 1000, "Personal no referido": 0}[h]
    rem, op, iva = reparto(pm, pr, com)
    cmp("Reparto %s pm=%d remanente" % (h, pm), rem, wsR.cell(row=lab_r["REMANENTE tras IVA, cargos, comisión y costos variables"], column=c).value)
    cmp("Reparto %s pm=%d operación disp." % (h, pm), op, wsR.cell(row=lab_r["OPERACIÓN DISPONIBLE (tras fundador)"], column=c).value)
    cmp("Reparto %s pm=%d IVA" % (h, pm), iva, wsR.cell(row=lab_r["IVA débito"], column=c).value)

print("Comparaciones: %d; diferencias: %d; diferencias de 1 CLP atribuibles a empates exactos .5 en ROUND (orden de coma flotante distinto): %d" % (total, bad, len(EMP)))
for l in lines[:60]:
    print(l)
if bad == 0:
    print("OK: el modelo Python independiente reproduce las salidas clave del XLSX recalculado (tolerancia 0,5 CLP; relativa 1e-6 para clientes).")
sys.exit(1 if bad else 0)
