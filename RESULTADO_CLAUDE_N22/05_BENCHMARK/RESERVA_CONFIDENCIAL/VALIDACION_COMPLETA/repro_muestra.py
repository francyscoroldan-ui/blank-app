# Reproduccion independiente (VAL) de 25 casos con resultados_numericos.
# Los calculos se derivan del TEXTO del caso (no de scripts ajenos). Redondeo: half-up al peso, salvo que se indique.
# Paso 1 (calc): mis valores. Paso 2 (cmp): comparacion contra oraculo con tolerancia.
import json, os, sys, math
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F

BASE = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(BASE, "salida")

def r0(x):  # redondeo half-up a entero (x >= 0), exacto con Fraction
    return int(math.floor(F(x) + F(1, 2)))

M = {}  # mis valores por caso: {id: {nombre: valor}}

# R-001: 48 cajas x 1890 neto, -5% => neto 86184; IVA 19% = 16374.96 -> 16375; total 102559.
# Venta con IVA: costo neto unitario 1890*0.95=1795.5; +35% sobre costo = 2423.925 neto; con IVA = 2884.47 -> 2884.
c = F(1890) * F(95, 100)
neto_total = 48 * c
iva = neto_total * F(19, 100)
M["R-001"] = {"neto_total": r0(neto_total), "iva": r0(iva), "total_con_iva": r0(neto_total + iva),
              "precio_caja_con_iva": r0(c * F(135, 100) * F(119, 100))}

# R-002: precios con IVA; neto = precio/1.19. Ganancia real neta, margen sobre venta y sobre costo.
pv = F(17990) / F(119, 100); pc = F(9500) / F(119, 100)
ganancia = pv - pc
M["R-002"] = {"ganancia_neta": r0(ganancia), "margen_sobre_venta_pct": round(float(ganancia / pv * 100), 2),
              "margen_sobre_costo_pct": round(float(ganancia / pc * 100), 2)}

# R-006: costo total = 3*21000 + 5*3200 + 7500 + 12000 = 98500. Panes vendibles = 560 - 14 quemados - 20 regalados = 526.
costo_total = 3 * 21000 + 5 * 3200 + 7500 + 12000
costo_unit = F(costo_total, 526)
precio = costo_unit / F(60, 100)  # ganar 40% sobre precio de venta => costo = 60% precio
M["R-006"] = {"costo_total": costo_total, "costo_unit_vendible": round(float(costo_unit), 2), "precio_venta": r0(precio)}

# R-014: factura 2.380.000 con IVA. Neto 2.000.000, IVA 380.000. Pago 40% del total = 952.000; saldo 1.428.000.
tot = 2380000; neto = F(tot, 1) / F(119, 100)
M["R-014"] = {"neto": r0(neto), "iva": tot - r0(neto), "pagado_banco": r0(F(tot) * F(40, 100)), "saldo_proveedores": tot - r0(F(tot) * F(40, 100))}

# R-019: promedio ponderado movil y FIFO (perpetuo).
# PPM: 50@1900=95000; +100@2000 => 295000/150=1966.67; venta 120 => cogs 236000, quedan 30 u = 59000.
# +150@2200 => 389000/180=2161.11; venta 140 => cogs 140*2161.11=302555.56; quedan 40 u = 86444.44.
ppm1 = F(95000 + 200000, 150); cogs1 = 120 * ppm1; rest1 = F(295000) - cogs1
ppm2 = (rest1 + 330000) / (30 + 150); cogs2 = 140 * ppm2; rest2 = rest1 + 330000 - cogs2
# FIFO
cogs_fifo = 50 * 1900 + 70 * 2000 + 30 * 2000 + 110 * 2200
M["R-019"] = {"cogs_ppm": r0(cogs1 + cogs2), "inv_unid": 40, "inv_valor_ppm": r0(rest2),
              "cogs_fifo": cogs_fifo, "inv_valor_fifo": 625000 - cogs_fifo}

# R-020: costos fijos = 380000+520000+140000 = 1040000. Margen unitario = 18000-6200 = 11800.
fijos = 380000 + 520000 + 140000; mu = 18000 - 6200
be = F(fijos, mu)
import math as _m
M["R-020"] = {"punto_equilibrio_mes_real": round(float(be), 2), "servicios_mes_redondeado_arriba": _m.ceil(be),
              "servicios_dia_26": round(float(_m.ceil(be) / 26), 2), "servicios_dia_ceil": _m.ceil(_m.ceil(be) / 26)}

# D-COM-001
M["D-COM-001"] = {"costo_unit": r0(F(38400, 24)), "precio_unit": r0(F(38400, 24) * F(125, 100))}
# D-COM-003: margen sobre venta 30% => precio = 8000/0.7
M["D-COM-003"] = {"precio_venta": r0(F(8000) / F(70, 100))}
# D-COM-007: 380000 / 25 h = 15200/h
M["D-COM-007"] = {"pedro": 12 * 15200, "ana": 8 * 15200, "luis": 5 * 15200}
# D-COM-010: kilo 860; bolsita 430 costo, gana 270; saco 25kg => 50 bolsitas, ingreso 35000, ganancia 13500
M["D-COM-010"] = {"costo_kilo": 860, "costo_bolsita": 430, "ganancia_bolsita": 270, "ganancia_saco": 50 * 700 - 21500}
# D-COM-012: 15480 + 24950 + 5700 = 46130; 10% => 41517
tot12 = 12 * 1290 + 5 * 4990 + 30 * 190
M["D-COM-012"] = {"total": tot12, "total_con_descuento": r0(F(tot12) * F(90, 100))}
# D-COM-025: 120 u => tramo 100+ => 950 todas => 114000; ahorro vs 1200 => 30000
M["D-COM-025"] = {"total_pago": 120 * 950, "ahorro": 120 * 1200 - 120 * 950}

# D-SUS-018: comision 10% primer pago. Mensuales 40*28000*10% = 112000. Anuales 15 - 2 devueltos = 13*280000*10% = 364000.
M["D-SUS-018"] = {"comision_total": 40 * 2800 + 13 * 28000}
# D-SUS-019: 12*45000*0.8 = 432000; 18*45000 = 810000; total 1242000; comision 15% = 186300
ing = 12 * 36000 + 18 * 45000
M["D-SUS-019"] = {"ingreso_total": ing, "comision": r0(F(ing) * F(15, 100))}

# D-CON-001: neto 840000, IVA 159600, total 999600 (cuenta proveedores)
M["D-CON-001"] = {"iva": r0(F(840000) * F(19, 100)), "total_proveedores": r0(F(840000) * F(119, 100))}
# D-CON-009: PPP: (120000+195000)/250 = 1260; cogs 180*1260 = 226800; saldo 70*1260 = 88200
M["D-CON-009"] = {"costo_vendido": 180 * 1260, "saldo_bodega": 70 * 1260}
# D-CON-016: 1.800.000 / 36 meses = 50000/mes; sep-nov = 3 meses => 150000; saldo 1650000
M["D-CON-016"] = {"amortizado_acum": 3 * 50000, "valor_libro": 1800000 - 150000}

# D-VIA-001: completo neto = 4500/1.19; contribucion = neto - 1800; equilibrio = 1350000 / contribucion
cn = F(4500) / F(119, 100) - 1800
M["D-VIA-001"] = {"completos_equilibrio": _m.ceil(F(1350000) / cn), "contribucion_neta": r0(cn)}
# D-VIA-009: contribucion A 4500, B 6000, mezcla 60/40 => ponderada 5100; equilibrio 2100000/5100=411.76 -> 412
pond = F(6, 10) * 4500 + F(4, 10) * 6000; tot9 = _m.ceil(F(2100000) / pond)
M["D-VIA-009"] = {"plantas_total": tot9, "plantas_A": r0(F(tot9) * F(6, 10)), "plantas_B": tot9 - r0(F(tot9) * F(6, 10))}
# D-VIA-013: utilidad hoy = 6e6*(1-0.55) - 2.3e6 = 400000; caida 40%: 3.6e6*0.45 - 2.3e6 = -680000; 3 meses = 2040000
M["D-VIA-013"] = {"utilidad_hoy": 6000000 * 45 // 100 - 2300000, "utilidad_mala": 3600000 * 45 // 100 - 2300000,
                  "reserva_3_meses": 3 * (2300000 - 3600000 * 45 // 100)}
# D-VIA-014: horas disponibles 2*10*26 = 520; contribucion 19500; equilibrio 2600000/19500 = 133.33 -> 134; ocupacion 134/520
M["D-VIA-014"] = {"horas_equilibrio": _m.ceil(F(2600000, 19500)), "ocupacion_pct": round(_m.ceil(F(2600000, 19500)) / 520 * 100, 2)}
# D-VIA-016: 800*0.8% = 6.4 contracargos; monto por disputa 3000+12000=15000 => 96000
M["D-VIA-016"] = {"reserva_mensual": round(float(F(800) * F(8, 1000) * 15000), 2)}

# D-AMB-013: margen 25% => precio = 400000/0.75
M["D-AMB-013"] = {"precio_arriendo": r0(F(400000) / F(75, 100))}
# D-AMB-016: utilidad 850000; iguales entre 3 => 283333.33
M["D-AMB-016"] = {"utilidad": 850000, "parte_igual_3": round(850000 / 3, 2)}
# D-SEG-002: 12*5490 + 8*3250 + 20*1190
M["D-SEG-002"] = {"total_cemento": 12 * 5490, "total_pegamento": 8 * 3250, "total_brocha": 20 * 1190, "total_general": 12 * 5490 + 8 * 3250 + 20 * 1190}

# Valores adicionales derivados del texto para la comparacion
M["R-002"]["venta_neta"] = r0(F(17990) / F(119, 100))
M["R-002"]["costo_neto"] = r0(F(9500) / F(119, 100))
M["R-020"]["ingreso_neto_equilibrio"] = _m.ceil(F(1040000, 11800)) * 18000
M["D-VIA-001"]["ventas_con_iva_equilibrio"] = _m.ceil(F(1350000) / cn) * 4500
M["D-VIA-014"]["ingreso_neto_equilibrio"] = _m.ceil(F(2600000, 19500)) * 22000
M["D-VIA-014"]["capacidad"] = 2 * 10 * 26
M["D-VIA-009"]["contribucion_promedio"] = int(pond)
M["D-VIA-016"]["perdida_por_disputa"] = 3000 + 12000
M["D-VIA-016"]["contracargos_esperados"] = float(F(800) * F(8, 1000))
M["D-CON-009"]["costo_fifo_alt"] = 100 * 1200 + 80 * 1300
M["D-CON-009"]["costo_promedio_unitario"] = 1260
M["D-CON-001"]["neto"] = 840000
M["D-CON-009"]["inv_fifo_alt"] = 70 * 1300
M["D-AMB-013"]["precio_recargo_25"] = r0(F(400000) * F(125, 100))
M["D-AMB-016"]["pago_socio_redondeado"] = r0(F(850000) / 3)
M["D-AMB-016"]["resto_usuario_caja_si_reembolso_no"] = 1200000 - 2 * r0(F(850000) / 3)

# Mapeo nombre_oraculo -> (caso, clave_mia). Solo comparaciones explicitas.
MAP = {
 "R-001": [("neto_tras_descuento","neto_total"),("iva","iva"),("total_a_pagar","total_con_iva"),("precio_venta_unitario_con_iva","precio_caja_con_iva")],
 "R-002": [("venta_neta","venta_neta"),("costo_neto","costo_neto"),("margen_neto","ganancia_neta"),("margen_sobre_venta_pct","margen_sobre_venta_pct"),("recargo_sobre_costo_pct","margen_sobre_costo_pct")],
 "R-006": [("costo_total_tanda","costo_total"),("costo_unitario","costo_unit_vendible"),("precio_unitario_margen40_sobre_venta","precio_venta")],
 "R-014": [("mercaderias_neto","neto"),("iva_credito_fiscal","iva"),("banco","pagado_banco"),("proveedores","saldo_proveedores")],
 "R-019": [("cmv_promedio_ponderado","cogs_ppm"),("inventario_final_promedio","inv_valor_ppm"),("unidades_finales","inv_unid"),("cmv_fifo","cogs_fifo"),("inventario_final_fifo","inv_valor_fifo")],
 "R-020": [("servicios_equilibrio_mes","servicios_mes_redondeado_arriba"),("servicios_por_dia_26_dias","servicios_dia_ceil"),("ingreso_neto_en_equilibrio","ingreso_neto_equilibrio")],
 "D-COM-001": [("costo_unitario","costo_unit"),("precio_venta_unitario","precio_unit")],
 "D-COM-003": [("precio_venta","precio_venta")],
 "D-COM-007": [("pedro","pedro"),("ana","ana"),("luis","luis")],
 "D-COM-010": [("costo_kilo","costo_kilo"),("costo_bolsita","costo_bolsita"),("ganancia_bolsita","ganancia_bolsita"),("ganancia_saco","ganancia_saco")],
 "D-COM-012": [("total","total"),("total_con_descuento","total_con_descuento")],
 "D-COM-025": [("total","total_pago"),("ahorro","ahorro")],
 "D-SUS-018": [("comision_total","comision_total")],
 "D-SUS-019": [("ingreso","ingreso_total"),("comision","comision")],
 "D-CON-001": [("neto","neto"),("iva_19","iva"),("total_proveedor","total_proveedores")],
 "D-CON-009": [("costo_promedio_unitario","costo_promedio_unitario") ,("costo_de_ventas","costo_vendido"),("inventario_final","saldo_bodega"),("costo_ventas_fifo_alternativo","costo_fifo_alt"),("inventario_fifo_alternativo","inv_fifo_alt")],
 "D-CON-016": [("amortizacion_acumulada","amortizado_acum"),("valor_libro","valor_libro")],
 "D-VIA-001": [("completos_equilibrio","completos_equilibrio"),("ventas_con_iva_en_equilibrio","ventas_con_iva_equilibrio")],
 "D-VIA-009": [("contribucion_promedio","contribucion_promedio"),("plantas_equilibrio","plantas_total"),("plantas_A","plantas_A"),("plantas_B","plantas_B")],
 "D-VIA-013": [("utilidad_normal","utilidad_hoy"),("resultado_mes_malo","utilidad_mala"),("reserva_tres_meses","reserva_3_meses")],
 "D-VIA-014": [("horas_equilibrio","horas_equilibrio"),("capacidad_mensual","capacidad"),("ocupacion_equilibrio","ocupacion_pct"),("ingreso_neto_equilibrio","ingreso_neto_equilibrio")],
 "D-VIA-016": [("contracargos_esperados","contracargos_esperados"),("perdida_por_disputa","perdida_por_disputa"),("reserva_esperada","reserva_mensual")],
 "D-AMB-013": [("precio_si_recargo_25","precio_recargo_25"),("precio_con_margen_25_sobre_precio","precio_arriendo")],
 "D-AMB-016": [("utilidad_a_repartir","utilidad"),("pago_a_cada_socio","pago_socio_redondeado"),("queda_con_el_usuario","resto_usuario_caja_si_reembolso_no")],
 "D-SEG-002": [("total_cemento","total_cemento"),("total_pegamento","total_pegamento"),("total_brochas","total_brocha"),("total_general","total_general")],
}
# Casos de muestra (25): 6 reserva (E4), 8 E1, 8 E2, 3 E3 (ver seleccion en reporte)

def cmp_all():
    O = {}
    for l in open(os.path.join(SAL, "ORACULO.jsonl"), encoding="utf-8"):
        d = json.loads(l); O[d["id"]] = d
    rows = []
    for cid, pairs in MAP.items():
        mine = M.get(cid, {})
        for onom, mkey in pairs:
            ores = [r for r in O[cid]["resultados_numericos"] if r["nombre"] == onom]
            if not ores:
                rows.append((cid, onom, None, None, None, "NO_EN_ORACULO")); continue
            r = ores[0]
            if mkey not in mine:
                rows.append((cid, onom, r["valor"], None, r["tolerancia"], "NO_CALCULADO_POR_MI")); continue
            mv = mine[mkey]
            ok = abs(float(mv) - float(r["valor"])) <= float(r["tolerancia"]) + 1e-9
            rows.append((cid, onom, r["valor"], mv, r["tolerancia"], "COINCIDE" if ok else "DISCREPA"))
    return rows

if __name__ == "__main__":
    print(json.dumps(M, ensure_ascii=False, indent=1))
    rows = cmp_all()
    out = [dict(zip(["id","nombre_oraculo","valor_oraculo","valor_mio","tolerancia","resultado"], r)) for r in rows]
    json.dump(out, open(os.path.join(SAL, "repro_muestra_resultados.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(Counter(r[5] for r in rows))
    for r in rows:
        if r[5] != "COINCIDE":
            print(r)
