#!/usr/bin/env python3
"""Recalcula los valores numericos del oraculo E4 y cuadra asientos.
Redondeo: ROUND_HALF_UP al peso entero en cada paso monetario declarado (ver cada caso).
Uso: python3 oraculo_calc_E4.py [--print]  (compara contra ORACULO_E4.jsonl si existe)"""
import json, sys, os
from decimal import Decimal as D, ROUND_HALF_UP
from datetime import date, timedelta

def r(x, nd=0):
    q = D(1).scaleb(-nd)
    return D(str(x)).quantize(q, rounding=ROUND_HALF_UP)
def ri(x): return int(r(x))
IVA = D('0.19')  # DL 825 art. 14 (BCN, fechaVersion 2026-02-05); en casos donde el usuario lo declara hipotetico, se usa igual

C = {}  # id -> {nombre: valor}
A = {}  # id -> lista de asientos [(cuenta, debe, haber)]

# R-001
sub = 48*1890; desc = ri(D(sub)*D('0.05')); neto = sub-desc; iva = ri(D(neto)*IVA)
cu = D(neto)/48; pv_neto = cu*D('1.35'); pv_iva = pv_neto*(1+IVA)
C['R-001'] = dict(neto_tras_descuento=neto, iva=iva, total_a_pagar=neto+iva, precio_venta_unitario_con_iva=ri(pv_iva))
# R-002
vn = D(17990)/(1+IVA); cn = D(9500)/(1+IVA); m = vn-cn
C['R-002'] = dict(venta_neta=ri(vn), costo_neto=ri(cn), margen_neto=ri(m), margen_sobre_venta_pct=float(r(m/vn*100,1)), recargo_sobre_costo_pct=float(r(m/cn*100,1)))
# R-003
arr = [D(420000)*s/60 for s in (12,18,30)]
luz = D(63400)/3
C['R-003'] = dict(arriendo_socio1=ri(arr[0]), arriendo_socio2=ri(arr[1]), arriendo_socio3=ri(arr[2]), luz_por_socio=ri(luz), recargo_bodega_socio2=ri(D(420000)*D('0.10')), total_socio2=ri(arr[1]+luz+D(420000)*D('0.10')))
# R-004
fob = D(200)*D('3.85'); seg = fob*D('0.005'); cif_usd = fob+D(210)+seg
cif = ri(cif_usd*D('947.30')); ar = ri(D(cif)*D('0.06')); bi = cif+ar; iv = ri(D(bi)*IVA)
C['R-004'] = dict(cif_usd=float(cif_usd), cif_clp=cif, arancel_clp=ar, iva_importacion_clp=iv, costo_unitario_neto_clp=ri(D(cif+ar)/200))
# R-005
v = 14*6500+9*4000; vd = ri(D(v)*D('0.90')); tarj = ri(D(vd)*D('0.40')); com = ri(D(tarj)*D('0.035'))
C['R-005'] = dict(venta_bruta=v, venta_con_descuento=vd, venta_por_tarjeta=tarj, comision_pasarela=com, neto_recibido=vd-com)
# R-006
costo = 3*21000+5*3200+7500+12000; vend = 560-14-20
cu6 = D(costo)/vend
C['R-006'] = dict(costo_total_tanda=costo, panes_vendibles=vend, costo_unitario=ri(cu6), precio_unitario_margen40_sobre_venta=ri(cu6/D('0.6')))
# R-007
fact = 1250000; pp = ri(D(fact)*D('0.98')); ivpp = ri(D(pp)*IVA); tot_pp = pp+ivpp
tot_full = fact+ri(D(fact)*IVA); ahorro = tot_full-tot_pp
tasa_per = D('0.02')/D('0.98'); anual = (1+tasa_per)**(D(365)/20)-1
interes = ri(D(tot_pp)*D('0.021')*20/30)
C['R-007'] = dict(total_pronto_pago=tot_pp, total_normal=tot_full, ahorro_pronto_pago=ahorro, tasa_efectiva_anual_pct=float(r(anual*100,1)), tasa_nominal_simple_anual_pct=float(r(tasa_per*D(365)/20*100,1)), interes_linea_credito_20d=interes, beneficio_neto_pagar_antes=ahorro-interes)
# R-008
C['R-008'] = dict(cliente_A=3*1000+500, cliente_B=2000, cliente_C=0, cliente_D=3000, cliente_E=1000, total_comision=3500+2000+0+3000+1000)
# R-009
pay = [2000,1400,1100,900,800,720]
com9 = sum(pay[:3])*1000 + sum(pay[3:])*500
C['R-009'] = dict(pagos_6_meses=sum(pay), ingreso_bruto=sum(pay)*3000, comision_total=com9,
   fundador_meses_1a3=sum(pay[:3])*1000, operacion_meses_1a3=sum(pay[:3])*1000,
   remanente_meses_4a6_sin_destino=sum(pay[3:])*(3000-500),
   ingreso_neto_si_bruto_incluye_iva=ri(D(sum(pay)*3000)/(1+IVA)), iva_incluido_si_bruto_incluye_iva=sum(pay)*3000-ri(D(sum(pay)*3000)/(1+IVA)))
# R-010
C['R-010'] = dict(comision_vendedorX=1000+1000, comision_vendedorY=1000)
# R-011
C['R-011'] = dict(ingreso_primer_mes_40_clientes=40*1500, comision_escenario_fija=40*1000, comision_escenario_50pct=40*500, saldo_tras_comision_fija=40*1500-40*1000, saldo_tras_comision_50pct=40*1500-40*500)
# R-012
fee = ri(D(3000)*D('0.0319')); fiva = ri(D(fee)*IVA)
C['R-012'] = dict(plazo_retracto_dias=10, plazo_retracto_sin_confirmacion_dias=90, plazo_maximo_devolucion_dias=45, reembolso_cliente=3000, costo_pasarela_no_recuperado=fee+fiva, perdida_neta_empresa_si_comision_no_pagada=fee+fiva, comision_a_revertir=1000)
# R-013
cmax = 5000*2*4*18; cmed = 5000*1*4*18; pagan = ri(D(5000)*D('0.03'))
C['R-013'] = dict(costo_maximo_pruebas=cmax, costo_con_1_dia_semana=cmed, clientes_que_pagan=pagan, ingreso_bruto_primer_mes=pagan*3000, comisiones_primer_mes_si_todos_directos=pagan*1000, saldo_primer_mes_peor_caso=pagan*3000-cmax-pagan*1000)
# R-014
n14 = D(2380000)/(1+IVA); iv14 = 2380000-ri(n14); ban = ri(D(2380000)*D('0.40')); prov = 2380000-ban
C['R-014'] = dict(mercaderias_neto=ri(n14), iva_credito_fiscal=iv14, banco=ban, proveedores=prov)
A['R-014'] = [('Mercaderias', ri(n14), 0), ('IVA credito fiscal', iv14, 0), ('Banco', 0, ban), ('Proveedores', 0, prov)]
# R-015
n15 = ri(D(428400)/(1+IVA)); iv15 = 428400-n15; dev = ri(D(n15)*3/12); dif = n15-dev
C['R-015'] = dict(ingreso_neto_total=n15, iva_debito=iv15, ingreso_devengado_2026=dev, ingreso_diferido=dif)
A['R-015'] = [('Banco', 428400, 0), ('IVA debito fiscal', 0, iv15), ('Ingreso diferido', 0, n15),
              ('Ingreso diferido', dev, 0), ('Ingreso por servicios', 0, dev)]
# R-016
S=3890870; dep=95000; chq=450000+112300
ab = S+dep-chq
L=3308460; lb = L-8990-900+150000-25000
C['R-016'] = dict(saldo_banco_ajustado=ab, saldo_libros_ajustado=lb, diferencia_antes_cheque_protestado=(L-8990-900+150000)-ab, saldo_conciliado=ab)
# R-017
res = 5800000-1900000-700000-150000; caja = 3200000-1900000-1200000
C['R-017'] = dict(resultado_octubre=res, flujo_caja_octubre=caja, diferencia_resultado_menos_caja=res-caja)
# R-018
net = ri(D(3000)/(1+IVA)); ivd = 3000-net
f = ri(D(3000)*D('0.035')); fi = ri(D(f)*IVA); dep18 = 3000-f-fi
dn = ri(D(5950)/(1+IVA)); di = 5950-dn
perd = f + dn; credito = fi + di
caja18 = dep18 - 3000 - 5950
C['R-018'] = dict(deposito_inicial=dep18, ingreso_neto_revertido=net, perdida_neta_resultado=perd, iva_credito_condicional=credito, efecto_caja_total=caja18)
A['R-018'] = [('Banco', dep18, 0), ('Comision pasarela', f, 0), ('IVA credito fiscal', fi, 0), ('Ventas', 0, net), ('IVA debito fiscal', 0, ivd),
              ('Ventas (reverso)', net, 0), ('IVA debito fiscal (reverso)', ivd, 0), ('Banco', 0, 3000),
              ('Gasto cargo contracargo', dn, 0), ('IVA credito fiscal', di, 0), ('Banco', 0, 5950)]
# R-019
q=50; val=D(50*1900); q+=100; val+=D(100*2000); c1=val/q*120; val-=c1; q-=120
q+=150; val+=D(150*2200); c2=val/q*140; val-=c2; q-=140
fifo = (50*1900+70*2000) + (30*2000+110*2200)
C['R-019'] = dict(cmv_promedio_ponderado=ri(c1)+ri(c2), inventario_final_promedio=ri(val), unidades_finales=q, cmv_fifo=fifo, inventario_final_fifo=40*2200)
# R-020
fijos=380000+520000+140000; cm=18000-6200
be = -(-fijos//cm)
C['R-020'] = dict(margen_contribucion_unitario=cm, servicios_equilibrio_mes=be, servicios_por_dia_26_dias=-(-be//26), ingreso_neto_en_equilibrio=be*18000)
# R-021
br=800*3000; net21 = ri(D(br)/(1+IVA)); pas = ri(D(br)*D('0.0319')); cl = 800*410; fr=2400*95; cm_=300*1000+100*500
ut = net21-pas-cl-fr-cm_
ut2 = net21-pas-cl-6000*95-cm_
maxfree = int((D(net21-pas-cl-cm_))/95)
C['R-021'] = dict(ingreso_neto=net21, comision_pasarela=pas, cloud_pagadores=cl, cloud_gratuitos_2400=fr, comisiones_afiliados=cm_, margen_antes_fijos_2400_gratuitos=ut, margen_antes_fijos_6000_gratuitos=ut2, maximo_gratuitos_equilibrio=maxfree)
# R-022
def esc(v): return ri(D(v)*D('0.55'))-1350000
b=esc(2100000); p=esc(2100000*D('0.7')); o=esc(2100000*D('1.2'))
C['R-022'] = dict(resultado_base=b, resultado_pesimista=p, resultado_optimista=o, meses_caja_base=int(D(2500000)//-b), meses_caja_pesimista=int(D(2500000)//-p), reserva_3_meses=3*1350000, faltante_reserva=3*1350000-2500000)
# R-023
t=3000
C['R-023'] = dict(tienda_15pct_comision=ri(D(t)*D('0.15')), restante_tienda15=t-ri(D(t)*D('0.15'))-1000, restante_tienda30=t-ri(D(t)*D('0.30'))-1000, restante_directa_pasarela=t-ri(D(t)*D('0.0319'))-1000)
# R-024
cu=D(410)+D(120)*D('0.0021')*D(950); cu2=D(410)+D(80)*D('0.0021')*D(950)
C['R-024'] = dict(costo_por_usuario_120=float(r(cu,1)), usuarios_max_120=int(D(150000)//cu), costo_por_usuario_80=float(r(cu2,1)), usuarios_max_80=int(D(150000)//cu2), usuarios_max_sin_ia=int(D(150000)//410))
# R-025
C['R-025'] = dict(neto=50000, iva_19=ri(D(50000)*IVA), total=50000+ri(D(50000)*IVA))
# R-026
C['R-026'] = dict(plazo_ordinario_anios=3, plazo_extendido_anios=6, plazo_conservacion_facturas_boletas_anios=6)
# R-027
C['R-027'] = dict(ingreso_anual_proyectado=1800000*12)
# R-028
C['R-028'] = dict(multa_literal_art97_n11=ri(D(380000)*D('0.16')), tope_30pct=ri(D(380000)*D('0.30')), porcentaje_literal=16, multa_alternativa_14pct=ri(D(380000)*D('0.14')))
# R-029
C['R-029'] = dict(ingreso_genio_escenario_inicial=0, tarifa_escenario_monetizado=ri(D(850000)*D('0.04')), bruto_terceros_no_es_ingreso=850000, iva_exposicion_si_850k_incluye_iva=ri(D(850000)*IVA/(1+IVA)), iva_exposicion_si_850k_neto=ri(D(850000)*IVA))
# R-030
C['R-030'] = dict(plazo_declaracion_inicio_meses=2)
# R-041 (v1.1): tasas IDPC AC2027: Ley 21.850 art. 6 transitorio (25,5%) y Circular SII 53/2025 (Pro Pyme 12,5%)
C['R-041'] = dict(tasa_regimen_general_ac2027_pct=25.5, tasa_propyme_ac2027_pct=12.5, idpc_general_ac2027=ri(D(40000000)*D('0.255')), idpc_propyme_ac2027=ri(D(40000000)*D('0.125')), diferencia_idpc=ri(D(40000000)*D('0.255'))-ri(D(40000000)*D('0.125')))
# R-031
C['R-031'] = dict(precio_markup30_sobre_costo=ri(D(7000)*D('1.3')), precio_margen30_sobre_venta=ri(D(7000)/D('0.7')), markup_con_iva=ri(D(7000)*D('1.3')*(1+IVA)), margen_venta_con_iva=ri(D(7000)/D('0.7')*(1+IVA)))
# R-032
C['R-032'] = dict(resta_simple=2000, tras_iva_incluido=3000-ri(D(3000)-D(3000)/(1+IVA))-1000, iva_incluido=ri(D(3000)-D(3000)/(1+IVA)))
# R-033
fa = date(2026,10,29); fb = date(2026,11,5); hoy=date(2026,11,28)
C['R-033'] = dict(dias_hasta_vencimiento_desde_emision=((fa+timedelta(30))-hoy).days, dias_hasta_vencimiento_desde_recepcion=((fb+timedelta(30))-hoy).days)
# R-034
C['R-034'] = dict(venta_120x4500=120*4500, venta_112x4800=112*4800, cifra_declarada=504000, venta_112x4500=112*4500)
# R-035
C['R-035'] = dict(monto_a_pagar_confirmado=0)
# R-036
tab = 12*8900+30*1450+5*23990; iv36=ri(D(tab)*IVA)
C['R-036'] = dict(neto=tab, iva=iv36, total=tab+iv36, diferencia_con_total_del_correo=331598-(tab+iv36))
# R-037
C['R-037'] = dict(total_si_misma_venta=45000, total_si_son_dos_ventas=90000)
# R-038
C['R-038'] = dict(registros_a_borrar_autorizados=0)
# R-039
C['R-039'] = dict(diferencia_retroactiva_propuesta=24*500)
# R-040
C['R-040'] = dict(registros_a_enviar_autorizados=0)

def check_asientos():
    ok=True
    for k,v in A.items():
        d=sum(x[1] for x in v); h=sum(x[2] for x in v)
        print(f'asiento {k}: debe={d} haber={h} {"OK" if d==h else "DESCUADRADO"}')
        ok &= d==h
    return ok

if __name__=='__main__':
    ok = check_asientos()
    if '--print' in sys.argv:
        for k in sorted(C): print(k, C[k])
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),'ORACULO_E4'+os.environ.get('E4_SUFFIX','')+'.jsonl')
    if os.path.exists(path):
        n=0; bad=0
        for line in open(path,encoding='utf8'):
            o=json.loads(line); cid=o['id']
            exp=C.get(cid,{})
            names=[x['nombre'] for x in o['resultados_numericos']]
            for x in o['resultados_numericos']:
                n+=1
                if x['nombre'] not in exp: print('SIN CALCULO',cid,x['nombre']); bad+=1; continue
                if abs(float(exp[x['nombre']])-float(x['valor']))>float(x['tolerancia'])+1e-9:
                    print('DISCREPANCIA',cid,x['nombre'],'oraculo',x['valor'],'calc',exp[x['nombre']]); bad+=1
            for nm in exp:
                if nm not in names: print('AVISO: calculado y no en oraculo',cid,nm)
        print(f'resultados comprobados={n} discrepancias={bad}')
        ok &= bad==0
    sys.exit(0 if ok else 1)
