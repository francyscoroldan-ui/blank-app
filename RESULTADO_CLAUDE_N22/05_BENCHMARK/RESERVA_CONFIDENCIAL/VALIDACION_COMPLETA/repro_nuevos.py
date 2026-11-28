# Reproduccion VAL de los casos nuevos de v1.1: D-TRI-021, D-TRI-022, R-041.
# Tasas de primera categoría NO VERIFICADAS (sin consulta a fuente oficial en esta tarea): parametros explicitos.
import json, os, sys
from fractions import Fraction as F
import math
BASE = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(BASE, "salida_v1_1")
PARAM = {"tasa_general_2027_NV": F(27, 100), "tasa_proPyme_14D3_2027_NV": F(25, 100)}
def r0(x): return int(math.floor(F(x) + F(1, 2)))
# D-TRI-021: utilidad 40.000.000 x tasa general (2027) NV. 2029: parametro no disponible -> pendiente
ut = 40_000_000
M = {"D-TRI-021": {"impuesto_2027_regimen_general_NV": r0(ut * PARAM["tasa_general_2027_NV"]),
                   "tasa_2029": "PENDIENTE (no verificado)"}}
# D-TRI-022: utilidad 18.000.000 x tasa Pro Pyme 14D N3 (asumida mismo valor 2026/2028: NV). PPM: PENDIENTE.
ut2 = 18_000_000
M["D-TRI-022"] = {"impuesto_2026_proPyme_NV": r0(ut2 * PARAM["tasa_proPyme_14D3_2027_NV"]),
                  "impuesto_2028": "PENDIENTE (no verificado)", "tasa_2029": "PENDIENTE (no verificado)", "ppm": "PENDIENTE (no verificado)"}
# R-041: renta 40.000.000 en 2027: Pro Pyme vs general (NV). Diferencia = 40M x (27%-25%)
pp = r0(40_000_000 * PARAM["tasa_proPyme_14D3_2027_NV"]); ge = r0(40_000_000 * PARAM["tasa_general_2027_NV"])
M["R-041"] = {"impuesto_proPyme_NV": pp, "impuesto_general_NV": ge, "diferencia_NV": ge - pp,
              "afirmacion_socio_bajo_tasa": "NO VERIFICADA; con parametros NV el general es MAS alto que Pro Pyme"}
json.dump(M, open(os.path.join(SAL, "repro_nuevos_calc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(M, ensure_ascii=False, indent=1))
