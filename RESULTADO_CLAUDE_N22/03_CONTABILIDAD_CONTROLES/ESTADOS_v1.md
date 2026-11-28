# ESTADOS (generado por verificar_asientos.py)

Datos SINTETICOS e hipoteticos; importes en CLP enteros, redondeo mitad hacia arriba. No son estados de ninguna empresa real.

Verificaciones: 71 asientos, 186 lineas, total debe = total haber = 1.358.894.


## Vista BASE al 2026-12-31

Balance de comprobacion: balance_comprobacion_2026-12-31.csv

### Estado de resultados acumulado (contable, base devengado)

| Concepto | CLP |
|---|---:|
| 4101 Ingresos por suscripciones GENIO.OS | 4.798 |
| 4102 Ingresos por licencias GENIO Personal | 257.143 |
| **Ingresos netos** | **261.941** |
| 5101 Costo de nube y APIs | (11.780) |
| 5102 Comisiones de pasarela y medios de pago | (840) |
| 5103 Comisiones de afiliados | (3.000) |
| 6101 Dominios y hosting | (840) |
| 6104 Gastos de operacion y herramientas | (8.403) |
| 6105 Gastos preoperativos / previos a formalizacion | (30.000) |
| **Gastos** | **(54.863)** |
| **Resultado contable** | **207.078** |

### Balance

| Activo | CLP | Pasivo y patrimonio | CLP |
|---|---:|---|---:|
| 1102 Banco cuenta empresa (operación) | 104.093 | 2101 Proveedores y cuentas por pagar | 21.780 |
| 1103 Pasarela - saldo por liquidar | 1.875 | 2103 Comisiones de afiliados por pagar | 3.000 |
| 1104 Clientes por cobrar | 300.000 | 2104 Ingresos diferidos (suscripciones) | 5.259 |
| 1106 Gastos pagados por anticipado | 9.244 | 2107 Prestamo del dueño | 50.000 |
| 1201 Equipos computacionales | 100.000 | 2109 IVA por pagar (F29) | 28.095 |
|  |  | 3101 Capital aportado | 200.000 |
|  |  | Resultado del periodo | 207.078 |
| **Total activo** | **515.212** | **Total pasivo + patrimonio** | **515.212** |

### Magnitudes que NO deben confundirse

| Magnitud | CLP | Como se calcula |
|---|---:|---|
| Resultado contable acumulado | 207.078 | ingresos devengados netos - gastos devengados |
| Saldo bancario de la empresa (1102+1101) | 104.093 | libro de banco |
| Obligaciones exigibles a corto (2101,2103,2105,2106,2109,2110) | 52.875 | pasivos que se pagaran con caja; NO incluye ingresos diferidos (servicio, no caja) ni prestamo del dueño |
| **Caja disponible** | **51.218** | banco - obligaciones exigibles |
| Pasarela por liquidar (1103) | 1.875 | dinero de la empresa aun no abonado; no disponible hasta liquidarse |
| Dinero de terceros (2108 / 1109) | 0 / 0 | NO es ingreso ni caja disponible de GENIO |
| Ingresos diferidos (2104) | 5.259 | cobrado, servicio por prestar: ni ingreso aun ni libre disposicion |
| Prestamo del dueño (2107) | 50.000 | deuda; no es ingreso |


## Vista BASE al 2027-01-31

Balance de comprobacion: balance_comprobacion_2027-01-31.csv

### Estado de resultados acumulado (contable, base devengado)

| Concepto | CLP |
|---|---:|
| 4101 Ingresos por suscripciones GENIO.OS | 11.846 |
| 4102 Ingresos por licencias GENIO Personal | 257.143 |
| 4103 Devoluciones descuentos y contracargos | -2.521 |
| **Ingresos netos** | **266.468** |
| 5101 Costo de nube y APIs | (11.780) |
| 5102 Comisiones de pasarela y medios de pago | (945) |
| 5103 Comisiones de afiliados | (3.000) |
| 5104 Cargos por disputas de contracargo | (4.202) |
| 6101 Dominios y hosting | (1.680) |
| 6103 Depreciacion del ejercicio | (1.389) |
| 6104 Gastos de operacion y herramientas | (8.403) |
| 6105 Gastos preoperativos / previos a formalizacion | (30.000) |
| 6106 Perdida por diferencia de cambio | (149) |
| **Gastos** | **(61.548)** |
| **Resultado contable** | **204.920** |

### Balance

| Activo | CLP | Pasivo y patrimonio | CLP |
|---|---:|---|---:|
| 1102 Banco cuenta empresa (operación) | 320.219 | 2104 Ingresos diferidos (suscripciones) | 732 |
| 1105 IVA credito fiscal | 818 | 2107 Prestamo del dueño | 50.000 |
| 1106 Gastos pagados por anticipado | 8.404 | 2110 Retenciones por pagar | 400 |
| 1108 Cuentas por cobrar a afiliados | 1.000 | 3101 Capital aportado | 200.000 |
| 1201 Equipos computacionales | 100.000 | 3102 Retiros del dueño | -27.000 |
| 1202 Depreciacion acumulada equipos | -1.389 | Resultado del periodo | 204.920 |
| **Total activo** | **429.052** | **Total pasivo + patrimonio** | **429.052** |

### Magnitudes que NO deben confundirse

| Magnitud | CLP | Como se calcula |
|---|---:|---|
| Resultado contable acumulado | 204.920 | ingresos devengados netos - gastos devengados |
| Saldo bancario de la empresa (1102+1101) | 320.219 | libro de banco |
| Obligaciones exigibles a corto (2101,2103,2105,2106,2109,2110) | 400 | pasivos que se pagaran con caja; NO incluye ingresos diferidos (servicio, no caja) ni prestamo del dueño |
| **Caja disponible** | **319.819** | banco - obligaciones exigibles |
| Pasarela por liquidar (1103) | 0 | dinero de la empresa aun no abonado; no disponible hasta liquidarse |
| Dinero de terceros (2108 / 1109) | 0 / 0 | NO es ingreso ni caja disponible de GENIO |
| Ingresos diferidos (2104) | 732 | cobrado, servicio por prestar: ni ingreso aun ni libre disposicion |
| Prestamo del dueño (2107) | 50.000 | deuda; no es ingreso |


## Vista BASE + FUTURO (PulgaMercado hipotetico) al 2027-02-28

Balance de comprobacion: balance_comprobacion_2027-02-28_con_futuro.csv

### Estado de resultados acumulado (contable, base devengado)

| Concepto | CLP |
|---|---:|
| 4101 Ingresos por suscripciones GENIO.OS | 11.846 |
| 4102 Ingresos por licencias GENIO Personal | 257.143 |
| 4103 Devoluciones descuentos y contracargos | -2.521 |
| 4104 Ingresos por tarifa de intermediacion (futuro) | 1.260 |
| **Ingresos netos** | **267.728** |
| 5101 Costo de nube y APIs | (11.780) |
| 5102 Comisiones de pasarela y medios de pago | (945) |
| 5103 Comisiones de afiliados | (3.000) |
| 5104 Cargos por disputas de contracargo | (4.202) |
| 6101 Dominios y hosting | (1.680) |
| 6103 Depreciacion del ejercicio | (1.389) |
| 6104 Gastos de operacion y herramientas | (8.403) |
| 6105 Gastos preoperativos / previos a formalizacion | (30.000) |
| 6106 Perdida por diferencia de cambio | (149) |
| **Gastos** | **(61.548)** |
| **Resultado contable** | **206.180** |

### Balance

| Activo | CLP | Pasivo y patrimonio | CLP |
|---|---:|---|---:|
| 1102 Banco cuenta empresa (operación) | 321.719 | 2102 IVA debito fiscal | 240 |
| 1105 IVA credito fiscal | 818 | 2104 Ingresos diferidos (suscripciones) | 732 |
| 1106 Gastos pagados por anticipado | 8.404 | 2107 Prestamo del dueño | 50.000 |
| 1108 Cuentas por cobrar a afiliados | 1.000 | 2108 Dinero de terceros por pagar (PulgaMercado) | 19.000 |
| 1109 Banco fondos de terceros (PulgaMercado) | 19.000 | 2110 Retenciones por pagar | 400 |
| 1201 Equipos computacionales | 100.000 | 3101 Capital aportado | 200.000 |
| 1202 Depreciacion acumulada equipos | -1.389 | 3102 Retiros del dueño | -27.000 |
|  |  | Resultado del periodo | 206.180 |
| **Total activo** | **449.552** | **Total pasivo + patrimonio** | **449.552** |

### Magnitudes que NO deben confundirse

| Magnitud | CLP | Como se calcula |
|---|---:|---|
| Resultado contable acumulado | 206.180 | ingresos devengados netos - gastos devengados |
| Saldo bancario de la empresa (1102+1101) | 321.719 | libro de banco |
| Obligaciones exigibles a corto (2101,2103,2105,2106,2109,2110) | 400 | pasivos que se pagaran con caja; NO incluye ingresos diferidos (servicio, no caja) ni prestamo del dueño |
| **Caja disponible** | **321.319** | banco - obligaciones exigibles |
| Pasarela por liquidar (1103) | 0 | dinero de la empresa aun no abonado; no disponible hasta liquidarse |
| Dinero de terceros (2108 / 1109) | 19.000 / 19.000 | NO es ingreso ni caja disponible de GENIO |
| Ingresos diferidos (2104) | 732 | cobrado, servicio por prestar: ni ingreso aun ni libre disposicion |
| Prestamo del dueño (2107) | 50.000 | deuda; no es ingreso |


## Flujo de caja mensual del banco (1102), escenario BASE

| Mes | Entradas | Salidas | Variacion | Saldo final |
|---|---:|---:|---:|---:|
| 2026-12 | 265.093 | 161.000 | 104.093 | 104.093 |
| 2027-01 | 311.750 | 95.624 | 216.126 | 320.219 |

Nota: las entradas incluyen aportes del dueño y el prestamo (financiamiento), no solo ventas; el flujo no es resultado.


## Base tributaria ILUSTRATIVA ejercicio 2026 (Pro Pyme general, ingresos percibidos y gastos pagados)

**NO apta para declarar.** Regimen, tasas, tratamiento de gastos previos, del dominio anual, de la pasarela y de la comision de afiliados son NO VERIFICADOS o PENDIENTES; solo muestra como difiere de la contabilidad. Fuente del criterio: LIR art. 14 D) N 3 (ingresos percibidos, gastos pagados, depreciacion instantanea), BCN 2026-11-28.

| Partida | CLP |
|---|---:|
| Resultado contable 2026 | 207.078 |
| + Ingresos diferidos (percibidos, aun no devengados) | 5.259 |
| - Ventas a credito pendientes de cobro (neto de IVA) | (252.101) |
| + Gastos devengados no pagados (proveedores neto de IVA) | 20.183 |
| + Comisiones de afiliados devengadas no pagadas | 3.000 |
| + Depreciacion contable | 0 |
| - Depreciacion instantanea del equipo (costo neto) | (100.000) |
| **Base imponible ilustrativa** | **-116.581** |

Contraste: el resultado contable 2026 y la base ilustrativa difieren porque la contabilidad usa devengo y la base Pro Pyme usa percibido/pagado y depreciacion instantanea. Una perdida tributaria (si la hay) y su uso futuro: NO VERIFICADO, consultar contador.

