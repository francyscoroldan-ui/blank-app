# -*- coding: utf-8 -*-
"""Recalculo independiente del auditor (Mision N22, equipo E/AUD).
Uso: python3 -I recalculo_auditor.py  (sin dependencias; aritmetica exacta con Fraction).
Redondeo: CLP entero, mitad hacia arriba (half-up), salvo que se indique.
Todas las tarifas de pasarela, cloud y soporte son SUPUESTOS de los equipos, no datos verificados.
"""
from fractions import Fraction as F

def r(x):
    """half-up al peso"""
    x = F(x)
    s = 1 if x >= 0 else -1
    x = abs(x)
    n = x.numerator // x.denominator
    if x - n >= F(1, 2):
        n += 1
    return s * n

IVA = F(19, 100)
out = []
def p(clave, valor, esperado=None, nota=""):
    ok = "" if esperado is None else ("OK" if valor == esperado else f"DIFERENCIA (equipo: {esperado})")
    out.append(f"{clave:62s} {valor!s:>14} {ok} {nota}")

# 1. Desglose IVA (A, B, C)
neto = r(F(3000) / (1 + IVA)); iva = 3000 - neto
p("1a neto 3.000 IVA incluido", neto, 2521)
p("1b IVA en 3.000 IVA incluido", iva, 479)
p("1c precio final si 3.000 es neto", 3000 + r(3000 * IVA), 3570)

# 2. Reparto: B (416) vs C (836)
pas = r(F(3000) * F(35, 1000))           # 3,5% SUPUESTO (B y C)
pas_iva = r(pas * IVA)                    # B lo trata como credito fiscal
p("2a pasarela 3,5% sobre 3.000 (neto de IVA)", pas, 105)
p("2b IVA de la comision de pasarela (B: credito)", pas_iva, 20)
rem_b = neto - pas - 1000
p("2c B: neto - pasarela - comision 1.000", rem_b, 1416)
p("2d B: tras 1.000 al fundador (antes de nube)", rem_b - 1000, 416)
p("2e B: idem con comision 500 (mes 4+)", neto - pas - 500 - 1000, 916)
cloud, soporte = 400 + 2 * 30, 120     # SUPUESTOS de C
rem_c = neto - pas - 1000 - cloud - soporte
p("2f C: remanente fundador+operacion (nube 460, soporte 120)", rem_c, 836)
p("2g C: operacion tras 1.000 al fundador", rem_c - 1000, -164)
p("2h conciliacion: 416 - 460 - 120 (B menos costos de C)", 416 - cloud - soporte, -164, "= C 2g")
p("2i C: remanente pago 4+ (comision 500)", neto - pas - 500 - cloud - soporte, 1336)
p("2j C: remanente no referido", neto - pas - cloud - soporte, 1836)
# Sensibilidades que ningun equipo cruzo explicitamente
p("2k C si IVA de pasarela NO es credito (sin inicio)", rem_c - pas_iva, None, "SUPUESTO auditor")
p("2l C si nube extranjera recarga IVA no recuperable (400*19%)", rem_c - r(400 * IVA), None, "regimen simplificado art. 35 A (A 5.3)")
p("2m C con ambos efectos", rem_c - pas_iva - r(400 * IVA), None, "")
# Canal Google Play: cuota 15% suscripciones (verificado, 'resto de mercados');
# desarrollador en Chile determina/cobra/remesa IVA (verificado); base de la cuota NO VERIFICADA
fee = r(F(3000) * F(15, 100))
p("2n Google: cuota 15% sobre 3.000 (base supuesta: precio final)", fee, 450)
p("2o Google: remanente tras IVA 479, cuota, comision, nube, soporte", 3000 - iva - fee - 1000 - cloud - soporte, None, "SUPUESTO auditor")
p("2p idem si Google recarga 19% IVA sobre la cuota (no registrado)", 3000 - iva - fee - r(fee * IVA) - 1000 - cloud - soporte, None, "")

# 3. Retencion honorarios (A/D verificado; B uso 10% hipotetico)
for anio, t in (("2026", F(1525, 10000)), ("2027", F(16, 100)), ("2028", F(17, 100))):
    p(f"3 retencion {anio} sobre 1.000 / 500", f"{r(1000*t)} / {r(500*t)}")
p("3b B: pago afiliado 4.000 el 2027-01-15, retencion usada", r(4000 * F(10, 100)), 400, "B: 10% hipotetico")
p("3c idem con 16% (boleta emitida en 2027)", r(4000 * F(16, 100)), None, "A/D: tasa verificada SII")
p("3d idem con 15,25% (boleta emitida en 2026)", r(4000 * F(1525, 10000)), None, "")

# 4. Cohortes afiliado: D CASO 5 y C L=12
def comision_cohorte(n, ret, meses, redondear_mes=True):
    tot = F(0)
    for m in range(1, meses + 1):
        pag = F(n) * F(ret) ** (m - 1)
        if redondear_mes:
            pag = r(pag)
        tot += pag * (1000 if m <= 3 else 500)
    return tot
p("4a D caso 5: 2.000 x 12 meses sin bajas", comision_cohorte(2000, 1, 12), 15000000)
p("4b D caso 5: retencion 0,9 (esperanza, sin redondear pagadores)", r(comision_cohorte(2000, F(9, 10), 12, False)), 9885705)
p("4c D caso 5: variante con pagadores enteros por mes", comision_cohorte(2000, F(9, 10), 12), None, "dif. +295 solo por redondeo de personas")
p("4d C: comision esperada por referido L=12, superv. 0,9", r(comision_cohorte(1, F(9, 10), 12, False)), 4943)
p("4e C: Influencer S1 tramo 1 = 1.528 x 0,95 x (1+0,9+0,81) x 1.000", r(F(1528) * F(95, 100) * (1 + F(9, 10) + F(81, 100)) * 1000), 3933836)
p("4f D caso 1: 6 meses = 3x1.000+3x500", 3 * 1000 + 3 * 500, 4500)
p("4g D caso 2: contracargo mes 2, contador no se reasigna (4 meses)", 1000 + 1000 + 500, 2500)

# 5. Tributario A (Pro Pyme 12,5% 2027 vs general 25,5% 2027; Ley 21.755 art. 25 / Ley 21.850 6to trans.)
for N in (50, 500, 1000, 2000):
    ing = N * neto * 12
    gas = N * (500 + 300) * 12
    base = ing - gas
    p(f"5 A N={N}: base / IDPC 12,5% / IDPC 25,5% / PPM 0,125%",
      f"{base} / {r(base*F(125,1000))} / {r(base*F(255,1000))} / {r(ing*F(125,100000))}")
p("5b A: IVA debito anual N=1.000", 1000 * iva * 12, 5748000)
UF = F(4142611, 100)
p("5c 75.000 UF en CLP (UF 28-11-2026)", r(75000 * UF), 3106958250)
p("5d 5 UTM nov-2026 (72.440)", 5 * 72440, 362200)

# 6. Examen: cifras legales recalculadas
p("6a R-028 art. 97 N11 literal 10%+3x2% sobre 380.000", r(380000 * F(16, 100)), 60800)
p("6b R-028 alternativa 14%", r(380000 * F(14, 100)), 53200)
p("6c R-028 tope 30%", r(380000 * F(30, 100)), 114000)
p("6d D-TRI-003 retencion 2026 sobre 800.000", r(800000 * F(1525, 10000)), 122000)
p("6e D-TRI-003 retencion 2027 sobre 800.000", r(800000 * F(16, 100)), 128000)
p("6f D-TRI-012 UTA nov-2026 = 12 x 72.440", 12 * 72440, 869280)
n21 = r(F(2400000) / (1 + IVA))
m21 = n21 - r(2400000 * F(319, 10000)) - 800 * 410 - 2400 * 95 - 350000
p("6g R-021 margen antes de fijos (2.400 gratuitos)", m21, 1034247)
p("6h R-021 maximo gratuitos", (n21 - r(2400000 * F(319, 10000)) - 800 * 410 - 350000) // 95, 13286)
p("6i R-012 costo pasarela no recuperable 3,19%+IVA sobre 3.000", r(3000 * F(319, 10000)) + r(r(3000 * F(319, 10000)) * IVA), 114)
p("6j R-018 caja total contracargo", 2875 - 3000 - 5950, -6075)
p("6k D-AMB-015 (alternativa verificada) retencion 15,25% sobre 500.000", r(500000 * F(1525, 10000)), None, "liquido 423.750")
p("6l R-026 DL 825 art. 58: facturas marzo-2022 conservar hasta", "2028-03", None, "6 anios (verificado)")

print("\n".join(out))
