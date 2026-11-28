#!/usr/bin/env python3
"""Cascada de reparto por unidad (suscripcion CLP 3.000 con IVA incluido). Parametros HIPOTETICOS salvo IVA (DL 825 art 14).
Nube 460 y soporte 120: cifras del economista/director, NO verificadas; se tratan como NETO de IVA (supuesto)."""
from fractions import Fraction
from math import floor
r=lambda x: floor(Fraction(x)+Fraction(1,2))
IVA=Fraction(19,100); BRUTO=3000; PASARELA=Fraction(35,1000); AFIL=1000; FUND=1000; NUBE=460; SOPORTE=120
neto=r(Fraction(BRUTO)/(1+IVA)); iva=BRUTO-neto
pas=r(BRUTO*PASARELA); pas_iva=r(pas*IVA)
def cascada(pas_cost, nube_cost):
    f=[("Precio bruto",BRUTO),("- IVA debito (19%)",-iva),("= Neto",neto),("- Pasarela "+("(3,5% del bruto, NETO de IVA)" if pas_cost==pas else "(3,5% + IVA no recuperable)"),-pas_cost),
       ("- Comision afiliado (mes 1-3)",-AFIL),("- Nube/API",-nube_cost),("- Soporte",-SOPORTE)]
    antes=neto-pas_cost-AFIL-nube_cost-SOPORTE
    return f,antes
for nombre,pc,nc in [("Base: IVA de pasarela recuperable, nube sin IVA efectivo",pas,NUBE),
                     ("IVA de pasarela NO recuperable",pas+pas_iva,NUBE),
                     ("Nube con IVA sin credito (IVA 19% sobre 460 neto)",pas,NUBE+r(NUBE*IVA))]:
    f,antes=cascada(pc,nc); print("##",nombre)
    for k,v in f: print(f"  {k:55s}{v:>8}")
    print(f"  {'= Resultado antes de fundador':55s}{antes:>8}\n  {'- Fundador':55s}{-FUND:>8}\n  {'= Operacion tras fundador':55s}{antes-FUND:>8}")
print("IVA nube si 400 neto (referencia del director -76):", r(400*IVA))
