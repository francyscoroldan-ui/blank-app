# Conciliaciones pasarela → banco → libro (reproducible)

Estado: simulación con datos sintéticos. Ninguna pasarela real fue consultada; comisiones hipotéticas (3,5% neto + IVA 19% por cobro, CLP 5.000 por disputa). La tasa de IVA es VERIFICADA (DL 825 art. 14, BCN 2026-11-28); el resto es parámetro.

## Cómo reproducir
```
python3 -I generar_asientos.py     # crea ASIENTOS.csv, pasarela_export.csv, banco_extracto.csv, lotes_declarados.csv
python3 -I verificar_asientos.py   # cuadre de asientos, balance y ESTADOS.md
python3 -I conciliar.py            # genera este cálculo (CONCILIACIONES_calculo.md y conciliacion_lotes.csv)
```
Entradas: `pasarela_export.csv` (id_tx, tipo, cliente, fecha_evento, bruto, comision, iva_comision, neto, lote, fecha_liq_declarada, estado), `banco_extracto.csv` y `lotes_declarados.csv`. Son los formatos que habría que pedir a la pasarela y al banco (a confirmar con la pasarela real: NO VERIFICADO que entregue estos campos).

## Método (tres vías)
1. **Pasarela vs libro por transacción**: el neto de cada id_tx del export debe igualar lo registrado en la cuenta 1103 con la misma referencia. Cobro: neto = bruto − comisión − IVA de comisión (3.000 − 105 − 20 = 2.875). Reembolso: neto = −bruto (la comisión no se devuelve, SUPUESTO). Contracargo: −bruto retenido, más un cargo de disputa (4.202 neto + 798 IVA = 5.000).
2. **Pasarela vs banco por lote**: cada liquidación (lote) agrupa movimientos y su neto debe igualar el abono (o cargo) bancario con la referencia del lote.
3. **Libro vs banco**: el libro registra la liquidación el día del abono bancario; el saldo del extracto debe igualar la cuenta 1102.

## Criterio de fecha de corte
- El cobro se registra en la fecha del evento de la pasarela (aprobación), no en la del abono: por eso existe 1103 (saldo por liquidar).
- La liquidación se registra en la fecha en que el dinero aparece en el banco (evidencia externa), aunque la pasarela declare otra fecha.
- Desfase de corte (caso real del ejemplo): el lote L-004 está declarado el 2026-12-31 pero el banco abona el 2027-01-04. Al 31-dic la pasarela dice "pendiente 0", el libro dice 1.875 en 1103 y el banco no muestra el dinero: son **1.875 de depósito en tránsito**, que explica la diferencia (sección E, chequeo "pendiente pasarela + tránsito = saldo libro").
- El corte del mes se hace con los reportes descargados después del primer día hábil siguiente, y se guarda copia con fecha de descarga.

## Qué hacer ante una diferencia
1. Identificar el nivel (transacción, lote o banco).
2. Clasificar: error del libro (corregir por reversa), error o retraso de pasarela (reclamo con ticket y fecha), partida en tránsito (se explica y se deja pendiente con fecha esperada), hallazgo de fraude (detener y escalar).
3. Nada se corrige borrando; se agrega un asiento de reversa con referencia al original.
4. Toda diferencia mayor que cero queda registrada hasta cerrarse; el cierre mensual no se firma con diferencias sin explicar (el script `conciliar.py` falla con código 1).

---

# Resultado del cálculo (salida de conciliar.py)

## A. Integridad del export de la pasarela

- 17 movimientos, 17 id unicos; 1 rechazado(s) sin efecto (PG-0017) excluido(s).

## B. Resumen por tipo de movimiento (todo el periodo)

| Tipo | N | Bruto | Comision | IVA comision | Neto |
|---|---:|---:|---:|---:|---:|
| cobro | 9 | 27.000 | 945 | 180 | 25.875 |
| reembolso | 3 | -6.032 | 0 | 0 | -6.032 |
| contracargo | 2 | -6.000 | 0 | 0 | -6.000 |
| cargo_disputa | 1 | 0 | 4.202 | 798 | -5.000 |
| contracargo_ganado | 1 | 3.000 | 0 | 0 | 3.000 |
| **Total** | 16 | 17.968 | 5.147 | 978 | **11.843** |

## C. Lotes de liquidacion: pasarela vs banco

| Lote | Fecha declarada pasarela | Fecha abono banco | Neto segun pasarela | Monto en banco | Dif. |
|---|---|---|---:|---:|---:|
| L-001 | 2026-12-12 | 2026-12-12 | 2.875 | 2.875 | 0 |
| L-002 | 2026-12-21 | 2026-12-21 | 2.750 | 2.750 | 0 |
| L-003 | 2026-12-29 | 2026-12-29 | 9.468 | 9.468 | 0 |
| L-004 | 2026-12-31 | 2027-01-04 | 1.875 | 1.875 | 0 |
| L-005 | 2027-01-14 | 2027-01-14 | 2.875 | 2.875 | 0 |
| L-006 | 2027-01-30 | 2027-01-30 | -8.000 | -8.000 | 0 |

Un lote negativo (L-006) significa que la pasarela debita el banco (contracargo + cargo de disputa superan lo liberado).

## D. Libro (cuenta 1103) vs export de la pasarela, por transaccion

- 17 transacciones comparadas; diferencias: 0.

## E. Fecha de corte

### Corte 2026-12-31

| Concepto | CLP |
|---|---:|
| (a) Neto de movimientos de la pasarela hasta el corte | 16.968 |
| (b) Abonos/cargos de lotes efectivamente en el banco hasta el corte | 15.093 |
| (c) = (a)-(b) Saldo por liquidar segun libro/banco | 1.875 |
| Saldo cuenta 1103 en el libro al corte | 1.875 |
| Saldo pendiente segun la pasarela (lotes declarados hasta el corte descontados) | 0 |
| Deposito en transito (declarado por la pasarela <= corte, abonado en banco > corte) | 1.875 |
| Chequeo: pendiente pasarela + transito = saldo libro | 1.875 |

### Corte 2027-01-31

| Concepto | CLP |
|---|---:|
| (a) Neto de movimientos de la pasarela hasta el corte | 11.843 |
| (b) Abonos/cargos de lotes efectivamente en el banco hasta el corte | 11.843 |
| (c) = (a)-(b) Saldo por liquidar segun libro/banco | 0 |
| Saldo cuenta 1103 en el libro al corte | 0 |
| Saldo pendiente segun la pasarela (lotes declarados hasta el corte descontados) | 0 |
| Deposito en transito (declarado por la pasarela <= corte, abonado en banco > corte) | 0 |
| Chequeo: pendiente pasarela + transito = saldo libro | 0 |

## F. Conciliacion bancaria al corte

- 2026-12-31: saldo extracto 104.093; saldo libro 1102 104.093; diferencia 0.
- 2027-01-31: saldo extracto 320.219; saldo libro 1102 320.219; diferencia 0.

Politica: el libro registra la liquidacion de la pasarela en la fecha del abono bancario (evidencia externa), por eso no hay partida conciliatoria banco-libro; el desfase queda visible en la cuenta 1103 y en el deposito en transito de la seccion E.

## G. Prueba de deteccion (se inyectan errores en memoria, no se modifican archivos)

- Abono duplicado de L-002: diferencia pasarela-banco = -2.750 -> detectada.
- Si la pasarela cobrara 1 peso mas de comision en PG-0003: neto 2.874 vs libro 2.875 -> diferencia 1 detectada en la seccion D.
- Reembolso PG-0010 omitido del libro: libro 0 vs pasarela -2.032 -> detectada en la seccion D.
