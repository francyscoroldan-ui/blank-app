# Recalcula cada valor numerico del oraculo con formulas independientes (Fraction) y falla si alguno difiere.
import json, sys, math
from fractions import Fraction as F
def rnd(x): return int(math.floor(F(x)+F(1,2)))   # al peso mas cercano
def up(x): return int(math.ceil(F(x)))
def sub(pagos, extra=0): # comision suscripcion: 1000 x primeros 3 pagos, 500 despues
    return 1000*min(pagos,3)+500*max(pagos-3,0)
R = {
"D-COM-001":{"costo_unitario":F(38400,24),"precio_venta_unitario":F(38400,24)*F(125,100)},
"D-COM-002":{"ingresos":36*7500,"costo":3*54000,"utilidad":36*7500-3*54000,"margen_sobre_ventas_pct":F(36*7500-3*54000,36*7500)*100},
"D-COM-003":{"precio_venta":rnd(F(8000)/F(70,100))},
"D-COM-004":{"iva":F(235000*19,100),"total_con_iva":235000+F(235000*19,100)},
"D-COM-005":{"neto":F(83300)/F(119,100),"iva":83300-F(83300)/F(119,100)},
"D-COM-006":{"precio_final":F(45000)*F(8,10)*F(9,10),"descuento_efectivo_pct":(1-F(8,10)*F(9,10))*100,"ahorro":45000-F(45000)*F(8,10)*F(9,10)},
"D-COM-007":{"pedro":F(380000*12,25),"ana":F(380000*8,25),"luis":F(380000*5,25)},
"D-COM-008":{"parte_base":100000//3,"resto":100000%3},
"D-COM-009":{"comision_inicial":F(4350000*6,100),"comision_final":F((4350000-150000)*6,100)},
"D-COM-010":{"costo_kilo":F(21500,25),"costo_bolsita":F(21500,25)/2,"ganancia_bolsita":700-F(21500,25)/2,"ganancia_saco":50*700-21500},
"D-COM-011":{"kilos_vendibles":F(40*92,100),"costo_kg_vendible":rnd(F(40*5200)/F(40*92,100)),"precio_venta_kg":rnd(F(40*5200)/F(40*92,100)*F(135,100))},
"D-COM-012":{"total":12*1290+5*4990+30*190,"total_con_descuento":F((12*1290+5*4990+30*190)*9,10)},
"D-COM-013":{"deposito_25000":25000-F(25000*35,1000)-150,"precio_para_30000":up(F(30150)/F(965,1000))},
"D-COM-014":{"ingredientes":2400+1100+3200+2500,"costo_total":9200+1500,"ganancia":18000-10700,"margen_sobre_precio_pct":F(18000-10700,18000)*100},
"D-COM-015":{"total_si_unitario_correcto":10*2500,"unitario_si_total_correcto":F(22000,10),"precio_si_unitario_2500":F(2500*12,10),"precio_si_total_22000":F(2200*12,10)},
"D-COM-016":{},
"D-COM-017":{"ingresos":2*10**6+350*1000,"gastos":10**6+80*1000+220*1000,"resultado":2350000-1300000},
"D-COM-018":{"iva":F(48500*19,100),"total":48500+F(48500*19,100)},
"D-COM-019":{"consultoria_con_descuento":F(40*35000*95,100),"visitas":3*18500,"neto":F(40*35000*95,100)+55500,"iva":(F(40*35000*95,100)+55500)*F(19,100),"total":(F(40*35000*95,100)+55500)*F(119,100)},
"D-COM-020":{"precio_litro_pack":F(5940,9),"precio_litro_suelta":F(1350,2),"diferencia_por_litro":F(1350,2)-F(5940,9)},
"D-COM-021":{"flete_A":F(45000*200000,10**6),"flete_B":F(45000*300000,10**6),"flete_C":F(45000*500000,10**6),"costo_A":200000+F(45000*200000,10**6),"costo_B":300000+F(45000*300000,10**6),"costo_C":500000+F(45000*500000,10**6)},
"D-COM-022":{"monto_pesos":120*940,"comision":F(120*940*25,1000),"total":120*940+F(120*940*25,1000)},
"D-COM-023":{"total_inicial":3500+9900+6000,"total_final":F((3500+9900)*9,10)+6000},
"D-COM-024":{"recargo_simple":F(15000*1029,1000),"precio_neto_exacto":up(F(15000)/F(971,1000))},
"D-COM-025":{"total":120*950,"ahorro":120*1200-120*950},
"D-COM-026":{"necesidad_total":18*14,"faltante":18*14-40,"cajas":up(F(18*14-40,24)),"sobrantes":up(F(18*14-40,24))*24-(18*14-40)},
"D-COM-027":{"total":F(240000*109,100),"cuota":F(240000*109,100)/6},
"D-COM-028":{"unidades_pagadas":(7//3)*2+7%3,"total":((7//3)*2+7%3)*2490,"ahorro":7*2490-((7//3)*2+7%3)*2490},
"D-COM-029":{"costo_promedio":F(100*800+50*920,150),"costo_vendido":120*F(100*800+50*920,150),"utilidad_bruta":120*1100-120*F(100*800+50*920,150)},
"D-COM-030":{"iva_si_incluido":119000-F(119000)/F(119,100),"neto_si_incluido":F(119000)/F(119,100),"iva_si_neto":F(119000*19,100)},
"D-SUS-001":{"comision":sub(5),"ingreso_cliente":5*3000},
"D-SUS-002":{"pagos":120+75+60+48,"comision":(120+75+60)*1000+48*500,"ingreso_bruto":(120+75+60+48)*3000},
"D-SUS-003":{"comision_inicial":sub(5),"comision_final":sub(4)},
"D-SUS-004":{"comision_neta":sub(3)-1000,"ingreso_neto":3*3000-3000},
"D-SUS-005":{"comision":1000+1000,"ingreso":3000+3000},
"D-SUS-006":{"comision":1000,"cobrado":2*3000,"ingreso_neto":3000},
"D-SUS-007":{"comision_total_maxima":1000},
"D-SUS-008":{"comision":0},
"D-SUS-009":{"comision_mia":sub(4)},
"D-SUS-010":{"comision":sub(5)},
"D-SUS-011":{"ingreso":2*1500+4*3000,"comision":sub(6),"remanente":2*1500+4*3000-sub(6)},
"D-SUS-012":{"comision_inicial":sub(2),"comision_neta":sub(2)-1000,"ingreso_neto":2*3000-3000},
"D-SUS-013":{"comision_sin_reinicio":sub(7),"comision_con_reinicio":sub(3)+sub(4)},
"D-SUS-014":{"pagos_totales":F(2000*25,100)+F(2000*25,100)*F(6,10)+F(2000*25,100)*F(6,10)*F(5,10),
             "ingreso_total":3000*(500+300+150),"comision_total":1000*(500+300+150),"queda_empresa":2000*(500+300+150)},
"D-SUS-015":{"costo_base":500*2*4*120,"costo_duplicados":50*2*4*120,"costo_total":550*2*4*120,"ingreso_conversion":F(500*8,100)*3000,"comision_conversion":F(500*8,100)*1000},
"D-SUS-016":{"comision_inicial":37*1000,"comision_neta":(37-2-5)*1000,"ingreso_neto":(37-5)*3000},
"D-SUS-017":{"ingreso":40*3000,"comision":40*500,"remanente":40*3000-40*500},
"D-SUS-018":{"comision_total":15*F(28000)+40*F(28000,10)-2*28000},
"D-SUS-019":{"ingreso":12*F(45000*80,100)+18*45000,"comision":(12*F(45000*80,100)+18*45000)*F(15,100)},
"D-SUS-020":{"ret_m2":F(64,80),"ret_m3":F(56,64),"ret_m4":F(49,56),"ret_acum_m4":F(49,80),"pagos_totales":80+64+56+49,"ingreso":(80+64+56+49)*4990},
"D-SUS-021":{"comision":1000,"ingreso_neto":3000},
"D-SUS-022":{"comision_inicial":sub(6),"comision_neta":sub(6)-500},
"D-SUS-023":{"comision_inicial":12*1000+8*1000,"comision_final":(12-3)*1000+8*2*1000},
"D-SUS-024":{"dias_por_usuario":300*2*3,"dias_por_campana":2*3},
"D-SUS-025":{"comision_total":sub(4)+1000},
}
bad=0; n=0
orac=[json.loads(l) for l in open("ORACULO_E1_v1_1.jsonl",encoding="utf-8")]
ids={o["id"] for o in orac}
if ids!=set(R): print("IDS DISTINTOS",ids^set(R)); bad+=1
for o in orac:
    exp=R[o["id"]]; got={r["nombre"]:r for r in o["resultados_numericos"]}
    if set(exp)!=set(got): print("NOMBRES",o["id"],set(exp)^set(got)); bad+=1; continue
    for k,v in exp.items():
        n+=1; val=F(got[k]["valor"]).limit_denominator(10**9) if isinstance(got[k]["valor"],float) else F(got[k]["valor"])
        tol=F(got[k]["tolerancia"]).limit_denominator(10**6)
        ok=abs(val-F(v))<=tol if tol>0 else val==F(v)
        print(("OK  " if ok else "FALLA"),o["id"],k,"oraculo=",got[k]["valor"],"calc=",float(F(v)))
        if not ok: bad+=1
print(f"{n} valores comprobados, {bad} fallos"); sys.exit(1 if bad else 0)
