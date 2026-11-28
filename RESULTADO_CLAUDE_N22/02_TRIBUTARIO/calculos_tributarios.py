#!/usr/bin/env python3
"""Calculos ilustrativos Mision N22 / Equipo A. Reproducible: python3 -I calculos_tributarios.py
Criterio de redondeo: ROUND_HALF_UP a peso entero en cada paso de documento (neto, IVA, retencion).
El redondeo oficial SII por documento NO VERIFICADO: se declara como parametro.
Todos los parametros marcados SUPUESTO son ilustrativos, NO datos del fundador ni de mercado."""
from decimal import Decimal as D, ROUND_HALF_UP, getcontext
getcontext().prec = 28
def r(x): return int(D(x).quantize(D(1), rounding=ROUND_HALF_UP))

IVA = D("0.19")            # DL 825 art. 14 (VERIFICADO)
RET_HON_2026 = D("0.1525") # SII tabla aumento gradual (VERIFICADO) ; 2027=16%, 2028=17%
UF_28NOV2026 = D("41426.11")  # SII uf2026 (VERIFICADO, dato diario)
UTM_NOV2026 = 72440        # SII utm2026 (VERIFICADO)
UTA_DIC2025 = 834504       # derivada de tabla AT2026 SII (VERIFICADO por cociente)
UTA_DIC2026 = 873624       # SII utm2026: UTA diciembre 2026 (VERIFICADO)

def desglose_incl(final):   # precio final con IVA incluido -> neto, iva
    neto = r(D(final)/(1+IVA)); return neto, final-neto
def desglose_neto(neto):    # precio neto -> iva, final
    iva = r(D(neto)*IVA); return iva, neto+iva

print("== 1. Desglose precio 3.000 ==")
n,i = desglose_incl(3000); print(f"A) 3.000 IVA incluido: neto {n}, IVA {i}")
iva,f = desglose_neto(3000); print(f"B) 3.000 neto: IVA {iva}, precio final {f}")

print("\n== 2. Descuento (SUPUESTO 20%) y devolucion ==")
fin = 3000 - r(D(3000)*D("0.20")); n,i = desglose_incl(fin)
print(f"Precio final con 20% dto antes de facturar: {fin} -> neto {n}, IVA {i}")
n0,i0 = desglose_incl(3000)
print(f"Descuento posterior a la facturacion (NC por 600): debito original {i0}; NC rebaja IVA {600-r(D(600)/(1+IVA))}")
print(f"Devolucion total dentro de 6 meses: NC por 3000 rebaja debito {i0} y deja neto 0")

print("\n== 3. Comision del vendedor (1.000 y 500) ==")
for c in (1000, 500):
    ret = r(D(c)*RET_HON_2026)
    print(f"Comision {c} a persona natural con boleta de honorarios 2026: retencion {ret}, pago liquido {c-ret}, costo bruto GENIO {c}")
    print(f"  (2027 al 16%: retencion {r(D(c)*D('0.16'))})")
    n,i = desglose_incl(c); print(f"Comision {c} si vendedor es empresa afecta y el monto INCLUYE IVA: neto {n}, IVA {i}, credito fiscal GENIO {i}")
    iva,f = desglose_neto(c); print(f"Comision {c} si el monto es NETO: IVA {iva}, total factura {f}, credito {iva}")

print("\n== 4. Prueba de la distribucion 1.000/1.000/1.000 sobre un precio de 3.000 ==")
n,i = desglose_incl(3000)
print(f"Precio 3.000 IVA incluido: IVA {i}; neto disponible {n}; destinos pedidos 3.000 -> brecha {3000-n} antes de costos de pago/cloud/impuesto a la renta")
iva,f = desglose_neto(3000)
print(f"Precio 3.000 neto (final {f}): neto {3000}; destinos 3.000 -> brecha 0 antes de costos de pago/cloud/renta; el cliente paga {f}")

print("\n== 5. Canal tienda movil (SUPUESTO fee 15% sobre el precio final; base del fee NO VERIFICADA) ==")
fee = r(D(3000)*D("0.15")); print(f"Fee 15% de 3000 = {fee}; liquidacion bruta a GENIO {3000-fee} (IVA de la venta {desglose_incl(3000)[1]} segun quien lo recaude: NO VERIFICADO para Apple; Google: desarrollador en Chile 'responsable de determinar, cobrar y remesar' segun su ayuda)")

print("\n== 6. Gasto cloud/API extranjero (SUPUESTO USD 10 y TC 950, ilustrativo) ==")
usd, tc = D(10), D(950); monto = r(usd*tc); iva = r(D(monto)*IVA)
print(f"Monto {monto} CLP; IVA autoliquidado via factura de compra {iva}; debito {iva} y credito {iva} el mismo periodo si el gasto se vincula 100% a operaciones gravadas")
print("Tipo de cambio a usar: NO VERIFICADO (oficio SII 1794/2017 cita Circ. 12/1991: TC a la emision del documento; hay FAQ con otro criterio)")

print("\n== 7. Umbrales en CLP (UF 28-nov-2026 = 41.426,11; la ley usa UF al ultimo dia del ejercicio) ==")
for uf in (1000, 50000, 75000, 85000, 100000):
    print(f"{uf:>7} UF = {r(D(uf)*UF_28NOV2026):,} CLP".replace(",","."))
print(f"5 UTM (nov-2026) = {5*UTM_NOV2026:,} CLP".replace(",","."))

print("\n== 8. Global Complementario: tabla AT2026 (SII, VERIFICADA) y tabla derivada AT2027 (NO VERIFICADA oficialmente) ==")
FACT=[(D("13.5"),D(0),D(0)),(D(30),D("0.04"),None),(D(50),D("0.08"),None),(D(70),D("0.135"),None),(D(90),D("0.23"),None),(D(120),D("0.304"),None),(D(310),D("0.35"),None),(None,D("0.40"),None)]
def tabla(uta):
    lim=[D(x)*uta for x in ("13.5","30","50","70","90","120","310")]
    facs=[D(0),D("0.04"),D("0.08"),D("0.135"),D("0.23"),D("0.304"),D("0.35"),D("0.40")]
    rebajas=[D(0)]; 
    for k in range(1,8): rebajas.append(rebajas[-1]+ (facs[k]-facs[k-1])*lim[k-1])
    return lim,facs,rebajas
def igc(base,uta):
    lim,facs,reb=tabla(D(uta)); k=sum(1 for l in lim if D(base)>l)
    return max(0, r(D(base)*facs[k]-reb[k]))
lim,facs,reb=tabla(D(UTA_DIC2025))
print("Chequeo tabla AT2026 (limite superior tramo 2, rebaja tramo 2):", r(lim[1]), r(reb[1]), "(SII: 25.035.120 / 450.632,16 -> rebaja se contrasta decimal)")
print("Rebajas AT2026 derivadas:", [r(x) for x in reb])
lim,facs,reb=tabla(D(UTA_DIC2026))
print("Exento AT2027 derivado (13,5 UTA dic-2026):", r(lim[0]))

print("\n== 9. Escenario anual ilustrativo, ano comercial 2027, suscripcion 3.000 IVA incl., N pagadores constantes 12 meses ==")
print("Parametros SUPUESTO ilustrativos: comision vendedor prom/mes/pagador=CV, cloud neto/mes/pagador=CC, fee de cobro=0 (NO VERIFICADO; parametrizar). Gastos pagados el mismo periodo.")
def escenario(N, CV, CC, tasa_idpc, ppm_tasa, retira_todo=True):
    ingresos_netos = n0*12*N
    gastos = (CV+CC)*12*N
    base = max(0, ingresos_netos-gastos)
    idpc = r(D(base)*tasa_idpc)
    ppm = r(D(ingresos_netos)*ppm_tasa)
    iva_deb = i0*12*N
    iva_cred_cloud = r(D(CC*12*N)*IVA)
    iva_a_pagar = iva_deb - iva_cred_cloud
    # propietario: credito IDPC integro (supuesto sin restitucion) -> base IGC = base; credito = idpc
    igc_ = igc(base, UTA_DIC2026)  # aproximacion: usa UTA dic-2026 para el ano comercial 2027? (UTA dic-2027 NO conocida): SUPUESTO
    igc_neto = max(0, igc_-idpc)
    return dict(N=N,ingresos_netos=ingresos_netos,gastos=gastos,base=base,IDPC=idpc,PPM_total_ano=ppm,IVA_debito=iva_deb,IVA_credito_cloud=iva_cred_cloud,IVA_neto_ano=iva_a_pagar,IGC_bruto_dueno_retira_todo=igc_,IGC_tras_credito=igc_neto)
for (CV,CC) in ((0,0),(500,300)):
    print(f"\n-- CV={CV}, CC={CC} --")
    for N in (0,50,500,1000,2000):
        e=escenario(N,CV,CC,D("0.125"),D("0.00125"))
        print({k:f"{v:,}".replace(",",".") for k,v in e.items()})
print("\nNota: IDPC 12,5% (Pro Pyme 2027, Ley 21.755 art. 25, condicionado a cotizacion) y PPM 0,125% (inicio actividades) VERIFICADOS en circ. SII 53/2025; regimen general 2027: 25,5% (Ley 21.850 sexto transitorio).")
print("Comparacion regimen A 2027 (25,5%), mismo base: ")
for N in (500,1000,2000):
    e=escenario(N,500,300,D("0.255"),D("0.01")); print(N, "IDPC", f"{e['IDPC']:,}".replace(",","."), "PPM ano (1% primer ano)", f"{e['PPM_total_ano']:,}".replace(",","."))
print("\n== 10. Escenario sin ventas (ano 0) ==")
print("IVA: F29 'sin movimiento' o con credito acumulado; PPM = 0 (sin ingresos); renta: perdida tributaria del ejercicio (Pro Pyme: gastos pagados; perdida arrastrable como egreso art. 14 D N3 f ii); costo fijo patente/contador/firma = parametros del fundador.")
