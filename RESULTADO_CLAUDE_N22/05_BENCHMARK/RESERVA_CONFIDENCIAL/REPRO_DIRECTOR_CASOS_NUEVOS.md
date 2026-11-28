# Reproducción del director (Opus) de los casos nuevos v1.1

El validador (haiku) reportó DISCREPANCIA porque usó tasas propias no verificadas (27% y 25%). El director recalculó con las tasas verificadas en texto primario: Ley 21.850 art. sexto transitorio (27% AC2026, 25,5% AC2027, 24% AC2028, 23% desde AC2029) y Circular SII 53/2025 (Pro Pyme 14 D: 12,5% AC2025-2027, 15% AC2028). Ver `02_TRIBUTARIO/VERIFICACION_TRIBUTARIA_DIRECTOR.md`.

> Contiene un caso de reserva (R-041): este archivo va en RESERVA_CONFIDENCIAL.

| id | resultado | director | oráculo | ok |
|---|---|---:|---:|---|
| D-TRI-021 | impuesto_2026 | 10800000 | 10800000 | COINCIDE |
| D-TRI-021 | impuesto_2027 | 10200000 | 10200000 | COINCIDE |
| D-TRI-021 | impuesto_2028 | 9600000 | 9600000 | COINCIDE |
| D-TRI-021 | impuesto_2029 | 9200000 | 9200000 | COINCIDE |
| D-TRI-022 | impuesto_2026 | 2250000 | 2250000 | COINCIDE |
| D-TRI-022 | impuesto_2028 | 2700000 | 2700000 | COINCIDE |
| R-041 | idpc_general_ac2027 | 10200000 | 10200000 | COINCIDE |
| R-041 | idpc_propyme_ac2027 | 5000000 | 5000000 | COINCIDE |
| R-041 | diferencia_idpc | 5200000 | 5200000 | COINCIDE |

Observación: la tasa Pro Pyme 12,5%/15% está condicionada (según Equipo A) a la cotización del art. 4° transitorio de la Ley 21.735, que el SII da por cumplida hasta 2028; los oráculos exigen verificación, lo que es coherente.
