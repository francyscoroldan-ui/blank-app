#!/usr/bin/env python3
"""Recalcula con código todos los valores numéricos del oráculo E2 y verifica
(a) que el ORACULO_E2.jsonl coincide con el recálculo (dentro de tolerancia) y
(b) que cada asiento declarado cuadra (debe == haber).
Criterio de redondeo: CLP entero, mitad hacia arriba (ROUND_HALF_UP), salvo que se declare otro.
Uso: python3 -I oraculo_calc_E2.py [ruta_oraculo]  (el builder importa compute())."""
import json, sys, math
from decimal import Decimal as D, ROUND_HALF_UP

def r(x):  # redondeo CLP half-up
    return int(D(str(x)).quantize(D('1'), rounding=ROUND_HALF_UP))

def compute():
    V = {}
    # ---------------- CONTABILIDAD ----------------
    neto = 840000; iva = r(D(neto) * D('0.19')); V['D-CON-001'] = dict(neto=neto, iva=iva, total=neto + iva)
    n = r(D(300000) / D('1.19')); V['D-CON-002'] = dict(neto=n, iva=300000 - n)
    V['D-CON-003'] = dict(res=4200000 - 1500000 - 900000 - 350000, caja=(4200000 - 600000) - 1000000 - 900000 - 350000)
    mens = D(2400000) / 96; V['D-CON-004'] = dict(mensual=r(mens), acum=r(mens * 4), libro=2400000 - r(mens * 4))
    V['D-CON-005'] = dict(ingreso=1200 * 950, cobro=1200 * 962, dif=1200 * 962 - 1200 * 950)
    ban = 2315400 + 120000 - 150000; lib = 2480900 - 8500 - 187000
    V['D-CON-006'] = dict(banco_aj=ban, libro_aj=lib, ajuste_total=8500 + 187000)
    com = r(D(5000000) * D('0.032')) + 80 * 100; esp = 5000000 - com
    com2 = r(com * D('1.19')); esp2 = 5000000 - com2
    V['D-CON-007'] = dict(comision=com, esperado=esp, diferencia=esp - 4820000, comision_iva=com2, esperado_iva=esp2, diferencia_iva=esp2 - 4820000)
    V['D-CON-008'] = dict(capital=2000000 + 600000)
    pmp = D(100 * 1200 + 150 * 1300) / 250
    V['D-CON-009'] = dict(pmp=int(pmp), cv=r(180 * pmp), inv=r(70 * pmp), cv_fifo=100 * 1200 + 80 * 1300, inv_fifo=70 * 1300)
    # utilidad aprox: variación caja 3.000.000 incl. préstamo 2.000.000 y arriendo anual 1.200.000
    oper = 3000000 - 2000000
    V['D-CON-010'] = dict(caja_operativa=oper, utilidad=oper + 1200000 - 1200000 // 12)
    V['D-CON-011'] = dict(mensual=1440000 // 12, ingreso_2m=1440000 // 12 * 2, diferido=1440000 - 1440000 // 12 * 2)
    cu = D(60000 + 25000 + 90000 + 15000) / 500
    V['D-CON-012'] = dict(costo_unit=int(cu), cv=r(400 * cu), ingresos=400 * 700, margen=400 * 700 - r(400 * cu), inv=r(100 * cu))
    base = 85 * 970; c = r(D(base) * D('0.015')); V['D-CON-013'] = dict(base=base, comision=c, gasto=base + c)
    V['D-CON-014'] = dict(neto=r(D(238000) / D('1.19')), iva=238000 - r(D(238000) / D('1.19')))
    lst = 10 * 20000 + 2 * 60000 + 280000; impl = r(D(595000) / D('1.19'))
    V['D-CON-015'] = dict(neto_factura=impl, iva_factura=595000 - impl, neto_lista=lst, discrepancia=lst - impl)
    V['D-CON-016'] = dict(mensual=1800000 // 36, acum=1800000 // 36 * 3, libro=1800000 - 1800000 // 36 * 3)
    nc = 3 * 12000; ivn = r(D(nc) * D('0.19')); V['D-CON-017'] = dict(neto=nc, iva=ivn, total=nc + ivn, costo=3 * 5000)
    dom = 18000 // 12; V['D-CON-018'] = dict(res=-(dom + 12500), caja=-(18000 + 12500), diferido=18000 - dom)
    cif = 2350 * 940; ar = r(D(cif) * D('0.06')); ivi = r(D(cif + ar) * D('0.19'))
    V['D-CON-019'] = dict(cif=cif, arancel=ar, iva=ivi, costo_inv=cif + ar, total_pagar=cif + ar + ivi)
    cm = r(D(3150000) * D('0.035')); ex = 3150000 - cm - 45000
    V['D-CON-020'] = dict(comision=cm, esperado=ex, no_explicado=ex - 2968350)
    # ---------------- VIABILIDAD ----------------
    pn = D(4500) / D('1.19'); cm1 = pn - 1800
    V['D-VIA-001'] = dict(unidades=math.ceil(D(1350000) / cm1), ventas_iva_inc=math.ceil(D(1350000) / cm1) * 4500)
    bruto = 150 * 3000; neto2 = r(D(bruto) / D('1.19')); pl = r(D(bruto) * D('0.15')); cl = 150 * 1100 + 500 * 250
    V['D-VIA-002'] = dict(neto=neto2, plataforma=pl, cloud=cl, margen=neto2 - pl - cl)
    V['D-VIA-003'] = dict(semana_peor=2000 * 2 * 120, mes_peor=2000 * 2 * 120 * 4, semana_30=r(D(2000) * D('0.3') * 2 * 120), mes_30=r(D(2000) * D('0.3') * 2 * 120) * 4)
    act = [2000]; 
    for _ in range(3): act.append(r(D(act[-1]) * D('0.8')))
    pag3 = sum(act[:3])
    V['D-VIA-004'] = dict(pagos_3m=pag3, ingreso_3m=pag3 * 3000, comision_3m=pag3 * 1000, activos_m4=act[3], comision_m4=act[3] * 500)
    V['D-VIA-005'] = dict(mes=30 * 960, anual=30 * 960 * 12, mes_dolar_mas10=r(D(30 * 960) * D('1.1')), subs_equilibrio=math.ceil(D(30 * 960) / 3000), subs_equilibrio_dolar_mas10=math.ceil(D(r(D(30 * 960) * D('1.1'))) / 3000))
    V['D-VIA-006'] = dict(neto_tienda=r(D(3000) * D('0.85')), neto_directo=r(D(3000) * D('0.965')), dif_unit=r(D(3000) * D('0.965')) - r(D(3000) * D('0.85')), dif_mes=1000 * (r(D(3000) * D('0.965')) - r(D(3000) * D('0.85'))))
    fl = [(600 - 850) * 1000, (900 - 850) * 1000] + [(1200 - 850) * 1000] * 4; cum = -3500000
    for f in fl: cum += f
    extra = math.ceil(D(-cum) / 350000)
    V['D-VIA-007'] = dict(acum_mes6=cum, payback_mes=6 + extra)
    mixc = D('0.6') * (8000 - 3500) + D('0.4') * (15000 - 9000); u = math.ceil(D(2100000) / mixc)
    V['D-VIA-009'] = dict(contrib_prom=int(mixc), unidades=u, unidades_A=r(D(u) * D('0.6')), unidades_B=u - r(D(u) * D('0.6')))
    V['D-VIA-010'] = dict(cuota_max=r(D(700000) * D('0.4')), exceso=310000 - r(D(700000) * D('0.4')), total_pagado=24 * 310000, recargo=24 * 310000 - 6000000)
    deb = 3000000 - r(D(3000000) / D('1.19')); V['D-VIA-011'] = dict(neto=r(D(3000000) / D('1.19')), debito=deb, credito=190000, a_pagar=deb - 190000)
    V['D-VIA-012'] = dict(comision=3 * 1000 + 5 * 500, ingreso=8 * 3000, cloud=8 * 1100, neto_cliente=24000 - 5500 - 8800)
    base_c = 6000000 * D('0.45') - 2300000; baja = 3600000 * D('0.45') - 2300000
    V['D-VIA-013'] = dict(util_normal=int(6000000 * D('0.45') - 2300000), util_baja=int(baja), reserva_3m=int(-baja * 3))
    h = math.ceil(D(2600000) / 19500); V['D-VIA-014'] = dict(horas=h, capacidad=2 * 10 * 26, ocupacion_pct=round(float(D(h) / 520 * 100), 1), ingreso_neto=h * 22000)
    V['D-VIA-015'] = dict(precio_neto=r(D(6000) / D('0.5')), precio_iva=r(D(r(D(6000) / D('0.5'))) * D('1.19')), markup50=r(D(6000) * D('1.5')), costo40=r(D(6000) / D('0.4')))
    V['D-VIA-016'] = dict(esperados=float(D(800) * D('0.008')), perdida_unit=3000 + 12000, reserva_esperada=r(D(800) * D('0.008') * 15000), reserva_conservadora=7 * 15000)
    # tasa implícita: 900000 = 165000 * (1-(1+i)^-6)/i
    lo, hi = 1e-9, 0.5
    for _ in range(200):
        mid = (lo + hi) / 2; pv = 165000 * (1 - (1 + mid) ** -6) / mid
        if pv > 900000: lo = mid
        else: hi = mid
    V['D-VIA-017'] = dict(total_cuotas=6 * 165000, recargo=6 * 165000 - 900000, tasa_mensual_pct=round(mid * 100, 2))
    V['D-VIA-018'] = dict(semana=500 * 2 * 25 * 35, mes4=500 * 2 * 25 * 35 * 4, exceso=500 * 2 * 25 * 35 * 4 - 2000000, max_usuarios=int(D(2000000) // (4 * 2 * 25 * 35)), max_consultas_dia=int(D(2000000) // (500 * 4 * 2 * 35)))
    sobra = 400000 - 18000 - 60000 - 80000 - 100000; V['D-VIA-019'] = dict(sobra=sobra, meses=sobra // 30000, resto=sobra - sobra // 30000 * 30000)
    V['D-VIA-020'] = dict(ingreso_bruto=1000 * 3000 + 400 * 5 * 3000, com_personal=600 * 1000, com_os=150 * (3 * 1000 + 2 * 500), com_total=600 * 1000 + 150 * 4000)
    # ---------------- TRIBUTARIO ----------------
    V['D-TRI-001'] = dict(iva=r(D(200000) * D('0.19')), total=200000 + r(D(200000) * D('0.19')))
    V['D-TRI-003'] = dict(ret_2026=r(D(800000) * D('0.1525')), liq_2026=800000 - r(D(800000) * D('0.1525')), ret_2027=r(D(800000) * D('0.16')), liq_2027=800000 - r(D(800000) * D('0.16')))
    uf = D('41426.11'); V['D-TRI-004'] = dict(ingreso_uf=float(round(D(85000000) / uf, 2)), limite_clp=int(D(75000) * uf))
    V['D-TRI-010'] = dict(iva=r(D(100000) * D('0.19')), total=100000 + r(D(100000) * D('0.19')))
    V['D-TRI-012'] = dict(utm=72440, uta=869280)
    V['D-TRI-013'] = dict(utm5=5 * 72440, uf120=r(120 * uf))
    n19 = r(D(29990) / D('1.19')); V['D-TRI-019'] = dict(neto_A=n19, iva_A=29990 - n19, iva_B=r(D(29990) * D('0.19')), total_B=29990 + r(D(29990) * D('0.19')))
    # v1.1
    V['D-TRI-021'] = dict(idpc_2026=r(D(40000000) * D('0.27')), idpc_2027=r(D(40000000) * D('0.255')), idpc_2028=r(D(40000000) * D('0.24')), idpc_2029=r(D(40000000) * D('0.23')))
    V['D-TRI-022'] = dict(idpc_pyme_2026=r(D(18000000) * D('0.125')), idpc_pyme_2028=r(D(18000000) * D('0.15')))
    return V

def check_asientos(orc):
    errs = []; n = 0
    for o in orc:
        for a in (o.get('pasos_intermedios') or {}).get('asientos', []):
            n += 1
            d = sum(l['debe'] for l in a['lineas']); h = sum(l['haber'] for l in a['lineas'])
            if d != h or d != a['total_debe'] or h != a['total_haber']:
                errs.append((o['id'], a.get('glosa'), d, h))
    return n, errs

def verify(path):
    V = compute(); orc = [json.loads(l) for l in open(path, encoding='utf-8')]
    byid = {o['id']: o for o in orc}; bad = 0; chk = 0
    for cid, vals in V.items():
        if cid not in byid:
            if cid in ('D-TRI-021', 'D-TRI-022') and 'v1_1' not in path: continue  # casos nuevos sólo existen en v1.1
            print('FALTA en oráculo', cid); bad += 1; continue
        pool = [(x['nombre'], x['valor'], x['tolerancia']) for x in byid[cid]['resultados_numericos']]
        for k, v in vals.items():
            chk += 1; hit = None
            for i, (nm, val, tol) in enumerate(pool):
                if abs(val - v) <= tol + 1e-9: hit = i; break
            if hit is None: print('RECÁLCULO SIN CONTRAPARTE EN ORÁCULO', cid, k, v); bad += 1
            else: pool.pop(hit)
        for nm, val, tol in pool: print('VALOR DEL ORÁCULO SIN RECÁLCULO', cid, nm, val); bad += 1
    for o in orc:
        if o['resultados_numericos'] and o['id'] not in V: print('NUM SIN RECÁLCULO', o['id']); bad += 1
    n, errs = check_asientos(orc)
    for e in errs: print('ASIENTO DESCUADRADO', e); bad += 1
    print(f'valores recalculados y comparados: {chk}; asientos verificados: {n}; incidencias: {bad}')
    return bad

if __name__ == '__main__':
    p = sys.argv[1] if len(sys.argv) > 1 else 'ORACULO_E2.jsonl'
    sys.exit(1 if verify(p) else 0)
