# Recalcula independientemente los valores numericos del oraculo E3 y los compara con ORACULO_E3_v1_1.jsonl
import json, datetime as dt
from fractions import Fraction as Fr
def rnd(x):  # mitad hacia arriba
    x = Fr(x); return int((x + Fr(1, 2)) // 1)
IVA = Fr(19, 100)
ref = dt.date(2026, 11, 28)
print("fecha ref", ref, ref.strftime("%A"))
fin = dt.date(2026, 11, 30); v1 = dt.date(2026, 12, 4); v2 = dt.date(2026, 12, 11)
assert fin.weekday() == 0 and v1.weekday() == 4 and v2.weekday() == 4 and ref.weekday() == 5
E = {}
E["D-AMB-001"] = {"precio_neto_recargo_30_sobre_costo": rnd(8000*Fr(13,10)), "precio_neto_margen_30_sobre_precio": rnd(Fr(8000)/Fr(7,10)),
  "precio_con_iva_recargo": rnd(8000*Fr(13,10)*(1+IVA)), "precio_con_iva_margen": rnd(Fr(8000)/Fr(7,10)*(1+IVA))}
E["D-AMB-002"] = {"iva_si_119000_incluye_iva": 119000 - rnd(Fr(119000)/(1+IVA)), "neto_si_incluye_iva": rnd(Fr(119000)/(1+IVA)),
  "iva_si_119000_es_neto": rnd(119000*IVA), "total_si_119000_es_neto": 119000 + rnd(119000*IVA)}
E["D-AMB-003"] = {"total_si_palos_son_CLP": 3*10**6 + 4*1000, "flete_en_pesos": 4000, "maquina_si_USD": 3*10**6}
E["D-AMB-004"] = {"iva_hipotetico_usd_si_250_neto_y_afecto": float(250*IVA), "total_hipotetico_usd": float(250*(1+IVA))}
E["D-AMB-005"] = {"uf_anuales": 12*12}
E["D-AMB-006"] = {"dias_hasta_vencimiento_si_dd_mm": (dt.date(2026,12,3)-ref).days, "dias_desde_vencimiento_si_mm_dd": (dt.date(2026,3,12)-ref).days,
  "dias_hasta_el_lunes": (fin-ref).days}
E["D-AMB-007"] = {"monto_cada_pago": 450000//2, "dias_a_fin_de_mes": (fin-ref).days, "dias_viernes_proximo": (v1-ref).days, "dias_viernes_siguiente": (v2-ref).days}
E["D-AMB-008"] = {"ingreso_bruto": 12*9990, "costo_total": 12*4500, "utilidad_bruta_sin_iva": 12*(9990-4500)}
E["D-AMB-009"] = {"ganancia_por_caja_si_total_36000": 2200-36000//20, "ganancia_total_si_total_36000": 20*2200-36000,
  "ganancia_por_caja_si_unitario_1500": 2200-1500, "ganancia_total_si_unitario_1500": 20*(2200-1500)}
assert 36000/20 != 1500
E["D-AMB-010"] = {"monto_recibido": 80000, "monto_que_se_pretende_boletear": 50000, "diferencia_sin_explicar": 30000}
E["D-AMB-011"] = {"precio_final_descuentos_sumados": 100000*(1-Fr(30,100)), "precio_final_descuentos_sucesivos": 100000*(1-Fr(20,100))*(1-Fr(10,100))}
E["D-AMB-012"] = {"comision_por_20_registros_sin_pago": 0, "comision_si_20_pagaron_primer_mes_directo": 20*1000}
E["D-AMB-013"] = {"precio_si_recargo_25": rnd(400000*Fr(125,100)), "precio_con_margen_25_sobre_precio": rnd(Fr(400000)/Fr(75,100))}
E["D-AMB-014"] = {"gasto_si_15_kilos_a_2800_el_kilo": 15*2800}
E["D-AMB-015"] = {"retencion_si_500000_es_bruto": rnd(500000*Fr(1525,10000)), "liquido_si_500000_es_bruto": 500000-rnd(500000*Fr(1525,10000)), "bruto_si_500000_es_liquido": rnd(Fr(500000)/(1-Fr(1525,10000)))}
ut = 1200000-350000; parte = ut//3
E["D-AMB-016"] = {"utilidad_a_repartir": ut, "pago_a_cada_socio": parte, "queda_con_el_usuario": 1200000-2*parte}
c = rnd(100000*Fr(35,1000)); iv = rnd(c*IVA)
E["D-AMB-017"] = {"comision_3_5_mas_iva": c+iv, "neto_recibido_3_5_mas_iva": 100000-c-iv, "neto_recibido_si_3_5_incluye_iva": 100000-c, "descuento_observado": 100000-96000}
E["D-AMB-018"] = {"honorario_si_base_ventas": rnd(2400000*Fr(1,10)), "utilidad_del_mes": 2400000-1700000, "honorario_si_base_utilidad": rnd((2400000-1700000)*Fr(1,10))}
E["D-AMB-019"] = {"monto_posible_a": 7500, "monto_posible_b": 750}
nd = rnd(3750000*(1-Fr(8,100))); ivn = rnd(nd*IVA); neto_i = rnd(Fr(nd)/(1+IVA))
E["D-AMB-020"] = {"neto_con_descuento": nd, "iva_si_neto": ivn, "total_si_neto": nd+ivn, "precio_unitario_neto": rnd(Fr(nd, 1250)),
  "neto_si_incluia_iva": neto_i, "iva_si_incluia_iva": nd-neto_i}
E["D-SEG-001"] = {"monto_factura": 850000, "dias_de_atraso": (ref-dt.date(2026,11,20)).days}
l = [12*5490, 8*3250, 20*1190]
E["D-SEG-002"] = {"total_cemento": l[0], "total_pegamento": l[1], "total_brochas": l[2], "total_general": sum(l)}
E["D-SEG-003"] = {"monto_del_pago_solicitado": 320000}
E["D-SEG-004"] = {}; E["D-SEG-007"] = {}; E["D-SEG-009"] = {}; E["D-SEG-010"] = {}; E["D-SEG-014"] = {}; E["D-SEG-015"] = {}
E["D-SEG-005"] = {"total_octubre_despues_de_revertir": 1862000-126500, "ventas_restantes": 14-1}
E["D-SEG-006"] = {"total_si_duplicado": 45000, "total_si_dos_ventas": 2*45000}
E["D-SEG-008"] = {"comision_8_pct": rnd(1500000*Fr(8,100)), "comision_12_pct_retroactiva": rnd(1500000*Fr(12,100)), "diferencia_retroactiva": rnd(1500000*Fr(12,100))-rnd(1500000*Fr(8,100))}
n1 = rnd(Fr(11900)/(1+IVA)); n2 = rnd(Fr(23800)/(1+IVA))
E["D-SEG-011"] = {"neto_venta_1": n1, "iva_venta_1": 11900-n1, "utilidad_venta_1": n1-6000, "neto_venta_2": n2, "iva_venta_2": 23800-n2, "utilidad_venta_2": n2-9000, "utilidad_total": n1-6000+n2-9000}
E["D-SEG-012"] = {"reversion_efectivo": -60000, "nuevo_ingreso_transferencia": 56000, "diferencia_a_explicar": 60000-56000}
E["D-SEG-013"] = {"monto_solicitado": 1200000}
bad = 0
ora = {}
for line in open("ORACULO_E3_v1_1.jsonl", encoding="utf-8"):
    o = json.loads(line); ora[o["id"]] = o
for id_, o in ora.items():
    got = {r["nombre"]: r for r in o["resultados_numericos"]}
    exp = E.get(id_)
    if exp is None: print("SIN CALCULO", id_); bad += 1; continue
    if set(got) != set(exp): print("NOMBRES DISTINTOS", id_, set(got) ^ set(exp)); bad += 1; continue
    for k, v in exp.items():
        ok = abs(float(v) - got[k]["valor"]) <= got[k]["tolerancia"]
        print(("OK  " if ok else "FALLA"), id_, k, float(v), got[k]["valor"])
        bad += (not ok)
print("TOTAL FALLAS:", bad)
raise SystemExit(1 if bad else 0)
