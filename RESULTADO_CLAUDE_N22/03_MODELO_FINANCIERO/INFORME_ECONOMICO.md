# INFORME ECONÓMICO v1.1 — GENIO.OS / GENIO Personal (Misión N22, Equipo C)

Fecha base 2026-11-28. Chile, CLP. Estado: **simulación**; ningún valor es tarifa aprobada, dictamen legal ni decisión del fundador. Precio y comisiones propuestos NO se modificaron en ningún cálculo base (3.000 / 3.000; 1.000 por los primeros 3 pagos, 500 después; 1.000 por venta única Personal).

Archivos: `MODELO_FINANCIERO.xlsx` (recalculado con LibreOffice; la versión anterior se conserva en `MODELO_FINANCIERO_v1.xlsx` e `INFORME_ECONOMICO_v1.md`), `gen_modelo.py` (generador), `verificar_modelo.py` (verificación independiente), `exportar_csv.py`, `sensibilidad.py`, `csv/*.csv`.

## 0. Cambios v1.1 (solo parámetros; precio y comisiones intactos)

1. **IVA**: `afecto`=1 en base (el equipo tributario del director informa hecho gravado, DL 825 art. 2 N°2; Equipo C no lo contrastó con el texto). El caso `afecto`=0 queda rotulado “solo aplicable si un contador confirma exención o exportación de servicios (NO VERIFICADO)”.
2. **Pasarela**: el 3,5% se declara **neto de IVA**. Nuevo parámetro `pas_iva_rec` (IVA de la comisión recuperable 1/0), base 0: la comisión sobre 3.000 cuesta 125 (105 + 19%) y no 105.
3. **Nube extranjera**: nuevo `nube_sin_cred` (1/0), base 1: +19% sobre los costos de IA/cloud (400 → 476; −76 por unidad). Se aplica de forma consistente a usuarios gratuitos, días de prueba y costo de infraestructura Personal.
4. **Tienda**: nuevo `tienda_iva` (base 1). VERIFICADO en Google Play Console Help (`support.google.com/googleplay/android-developer/answer/138000`, curl 2026-11-28, copia en `fuentes/google_138000.txt`): en Chile el desarrollador debe determinar, cobrar y remesar el IVA de las ventas, y si no está registrado Google aplica 19% de IVA sobre su cuota de servicio. Cuota efectiva al 15% = 17,85%. Apple: NO VERIFICADO.
5. **Meses pagados**: la hoja `Influencer` explica la regla de conteo y agrega la **variante de pagos efectivos** por cohorte (sección 6).
6. **Conciliación** del reparto con el contable (sección 4).

Efecto neto sobre N=1.000: resultado mes 12 de 913.031 (v1) a 827.898 (v1.1); caja mínima de −686.946 a −712.096.

## 1. Estado de las fuentes (qué es verificado y qué no)

| Dato | Estado | Fuente / nota |
|---|---|---|
| Tasa IVA 19% | **REQUISITO LEGAL VERIFICADO** | DL 825, art. 14 (“tasa de 19% sobre la base imponible”), BCN `https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6369`, consulta 2026-11-28 (copia en `fuentes/dl825.xml`). |
| Si la venta de GENIO está afecta a IVA | Informado por el equipo tributario del director (DL 825 art. 2 N°2); **no contrastado por Equipo C**; confirmar con contador | Base `afecto`=1; el caso 0 es NO VERIFICADO. |
| IVA 19% sobre la cuota de Google si el desarrollador no está registrado; desarrollador chileno cobra y remesa IVA de sus ventas | **VERIFICADO** | Google Play Console Help answer 138000, 2026-11-28. |
| Apple 15% (Small Business Program, hasta 1 M USD de proceeds) | VERIFICADO parcialmente | `developer.apple.com/app-store/small-business-program/`, 2026-11-28. La tarifa estándar NO figura en la página consultada → 30% queda NO VERIFICADO. |
| Google Play: suscripciones 15%; 15% sobre primeros 1 M USD y 30% sobre el exceso (programa de 15%) | VERIFICADO parcialmente | `support.google.com/googleplay/android-developer/answer/112622`, 2026-11-28. La página lista variantes por región; **aplicabilidad a Chile y a compra única no confirmada**. |
| Tarifa de pasarela local (3,5% **neto de IVA** + fijo) | **NO VERIFICADO** | Supuesto de trabajo; si el IVA no es recuperable el costo es 4,165%. |
| Costo IA/cloud (400 CLP/usuario OS/mes; 25 CLP/día de prueba; 30 CLP/usuario gratuito), hosting, asesoría contable, costo inicial | **NO VERIFICADO** | Entradas editables. No se supone cloud gratis ilimitado. |
| Fallidos: página SII de IVA (404), SII PDF DL825 (404), BCN `navegar` (página dinámica sin texto) | — | Se usó el XML de BCN. |

Todo lo demás (churn, impagos, reembolsos, mezcla de productos, 40% referido, etc.) es **SUPUESTO**; ver columna F de la hoja `Parametros`.

## 2. Estructura del modelo (cómo leerlo)

- `Parametros`: todas las entradas (columna Base y columna Adverso), con unidad y fuente/estado.
- `Mensual`: motor de 24 meses por producto para el escenario activo (`esc_N`, `esc_modo`). `Esc_0…Esc_10000` y `Adv_*` son el mismo motor con N fijo. **N = clientes únicos de pago al cierre del mes 12** (quien compra OS y Personal cuenta una vez; la fila “Clientes con ambos productos” lo descuenta). Las altas siguen una rampa de 6 meses (base) o 9 (adverso) y luego continúan a tasa plena hasta el mes 24. El N real difiere ~1,4% del nominal por reactivaciones.
- Cohortes: referidas vs no referidas (40% referidas en base, 70% en adverso; nunca 100%). Para las referidas se separan los suscriptores en tramo 1 (meses pagados 1–3, comisión 1.000) y tramo 2 (500). Cada importe en CLP usa `ROUND(x,0)`; los clientes quedan fraccionarios (esperanza matemática).
- IVA: la comisión de pasarela es neta; el IVA de ella y el de la nube se tratan como costo salvo que `pas_iva_rec`/`nube_sin_cred` indiquen crédito. Con precio final 3.000 el cliente paga 3.000, neto = ROUND(3000/1,19) = 2.521 e IVA 479. Con precio neto 3.000 el cliente paga 3.570 y GENIO retiene 3.000 netos. Las comisiones de plataforma se calculan sobre lo cobrado incluyendo IVA y se asumen por GENIO o por el consumidor según `fee_quien`; no son reembolsables al devolver (conservador).
- Fuera del modelo: impuesto a la renta (régimen pendiente), desfase de pago del IVA, PulgaMercado (GENIO no recauda dinero de terceros en el escenario inicial; **validar esa suposición**), IVA de comisiones de plataformas extranjeras.

## 3. Resultados por escenario (base) — CLP

| | 0 | 50 | 1.000 | 2.000 | 10.000 |
|---|---:|---:|---:|---:|---:|
| Clientes únicos mes 12 (real) | 0 | 51 | 1.014 | 2.028 | 10.142 |
| Ingresos brutos cobrados mes 12 (IVA incl.) | 0 | 110.518 | 2.210.339 | 4.420.679 | 22.103.393 |
| Ingresos netos mes 12 | 0 | 92.873 | 1.857.428 | 3.714.856 | 18.574.279 |
| Cargos plataforma mes 12 (con IVA no recuperable) | 0 | 4.828 | 96.558 | 193.118 | 965.588 |
| Comisiones afiliado mes 12 | 0 | 10.185 | 203.694 | 407.388 | 2.036.939 |
| IA/cloud mes 12 (con IVA de nube) | 0 | 21.704 | 434.087 | 868.174 | 4.340.870 |
| Soporte mes 12 | 0 | 5.509 | 110.191 | 220.382 | 1.101.909 |
| Costos fijos mes 12 | 105.000 | 145.000 | 185.000 | 225.000 | 545.000 |
| **Resultado mes 12** | −105.000 | −94.353 | 827.898 | 1.800.794 | 9.583.973 |
| Resultado acumulado 12 m | −1.760.000 | −1.943.461 | 3.650.638 | 9.341.265 | 54.866.355 |
| Resultado acumulado 24 m | −3.020.000 | −2.849.779 | 18.104.014 | 39.748.006 | 213.060.122 |
| **Caja mínima** (caja inicial 0) | −3.020.000 (mes 24) | −2.849.779 (mes 24) | −712.096 (mes 3) | −606.287 (mes 2) | −406.465 (mes 1) |
| Primer mes con resultado ≥ 0 | no | no | 4 | 3 | 2 |

Escenario **adverso** (churn 14%/10%, impago 5%, reembolso 12%, fraude 3%, 50% por tienda a 30% de cuota más IVA, pasarela 5%+50, descuentos 25% de 30%, conversión de prueba 8% con abuso x2, 2 días/semana x 6 semanas, cloud x2, soporte x1,5, gratuitos x5, fijos x1,3, 70% referido):

| | 50 | 1.000 | 2.000 | 10.000 |
|---|---:|---:|---:|---:|
| Resultado mes 12 | −287.138 | −2.213.270 | −4.238.041 | −20.436.204 |
| **Pérdida acumulada máxima (24 m)** = financiamiento necesario | 6.995.539 | 45.131.053 | 85.654.141 | 410.306.632 |

Lectura crítica: en el adverso apilado la contribución unitaria es **negativa**, por lo que la pérdida crece con el volumen (escalar sin controles empeora el resultado). Es un techo de estrés, no un pronóstico. Con costos fijos solos (N=0) la quema es 105.000/mes + 500.000 iniciales: 3.020.000 en 24 meses.

**Punto de equilibrio.** Estático (costos fijos recurrentes 105.000/mes, hoja `Equilibrio` A): 61 suscriptores OS no referidos, 86 referidos en pago 4+ y 145 referidos en pagos 1–3 con precio final; 49 / 63 / 89 con precio neto + IVA. Dinámico (motor, rampa 6 m): resultado mensual ≥ 0 en el mes 12 desde ≈ 145 clientes únicos al mes 12; acumulado 24 m ≥ 0 desde ≈ 175. Con 50 clientes no se cubre.

## 4. Reparto 1.000 / 1.000 / 1.000: ¿es viable? (hoja `Reparto`, canal pasarela, GENIO asume cargos)

| | Precio final: OS ref. pagos 1–3 | OS ref. pago 4+ | OS no ref. | Personal ref. | Neto+IVA: OS ref. 1–3 | OS ref. 4+ | OS no ref. |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cobrado al cliente | 3.000 | 3.000 | 3.000 | 3.000 | 3.570 | 3.570 | 3.570 |
| IVA | 479 | 479 | 479 | 479 | 570 | 570 | 570 |
| Neto | 2.521 | 2.521 | 2.521 | 2.521 | 3.000 | 3.000 | 3.000 |
| Pasarela (3,5% neto + IVA no recuperable) | 125 | 125 | 125 | 125 | 149 | 149 | 149 |
| Comisión | 1.000 | 500 | 0 | 1.000 | 1.000 | 500 | 0 |
| IA/cloud + gratuitos prorr. (con IVA de nube) | 547 | 547 | 547 | 18 | 547 | 547 | 547 |
| Soporte | 120 | 120 | 120 | 400 | 120 | 120 | 120 |
| **Remanente** | **729** | **1.229** | **1.729** | 978 | 1.184 | 1.684 | 2.184 |
| Operación disponible tras 1.000 al fundador | −271 | 229 | 729 | −22 | 184 | 684 | 1.184 |
| Diferencia vs. objetivo operación 1.000 | −1.271 | −771 | −271 | −1.022 | −816 | −316 | +184 |

**Conciliación con el contable** (OS referido pagos 1–3, precio final, canal pasarela; hoja `Reparto`, bloque “CONCILIACIÓN”, con control = 0):

| Paso | CLP |
|---|---:|
| Neto 2.521 − pasarela neta 105 − comisión 1.000 − fundador 1.000 | 416 |
| − nube original (400 + 2×30) | −460 |
| − soporte | −120 |
| **= Operación disponible con supuestos originales (v1)** | **−164** |
| − IVA no recuperable de pasarela (125 vs 105) | −20 |
| − IVA de nube sin crédito sobre los 400 por usuario OS (19%) | −76 |
| **= Tras los ajustes pedidos** (equivale a remanente 836 → 740 antes de descontar al fundador) | **−260** |
| − extensión consistente: IVA de nube sobre los gratuitos prorrateados (60 → +11) | −11 |
| **= Operación disponible del modelo v1.1** (remanente 729) | **−271** |

La diferencia de 11 respecto al 740 pedido se debe a que el IVA de nube se aplica también al costo de usuarios gratuitos (60 → 71); si el director prefiere limitarlo a los 400, basta fijar el costo de gratuitos fuera del alcance (no se hizo para no dejar el modelo inconsistente).

Conclusiones (supuestos NO VERIFICADOS, sensibles a cloud):
1. Con **precio final 3.000 IVA incluido**, el 1.000/1.000/1.000 **no cierra**: IVA (479) + pasarela + nube + soporte consumen 1.271 CLP; quedan 729 para fundador + operación en pagos 1–3 (objetivo 2.000) y 1.229 desde el pago 4.
2. Con **precio neto + IVA** (cliente paga 3.570) quedan 1.184 / 1.684; solo cubre el objetivo de 2.000 en no referidos (2.184).
3. Para las ventas **no referidas** la parte de 1.000 (o 500) no tiene destino fijado: esa decisión vale 1.000 por venta (remanente 729 → 1.729).
4. Venta única Personal referida: remanente 978; soporte de alta 400 pesa.

**Opciones para el incremento de 500 cuando la comisión baja a 500** (informativas, **decide el fundador**), pago 4+, precio final / neto+IVA:

| Opción | Fundador | Operación disponible | Reserva |
|---|---:|---:|---:|
| A. +500 al fundador | 1.500 | −271 / 184 | 0 |
| B. +500 a operación | 1.000 | 229 / 684 | 0 |
| C. +500 a reserva (reembolsos, contracargos, cloud) | 1.000 | −271 / 184 | 500 |
| D. 250 fundador + 250 operación | 1.250 | −21 / 434 | 0 |
| E. sin asignar (queda en remanente) | 1.000 | 229 / 684 | 0 |

Criterio sugerido (RECOMENDACIÓN): priorizar que “operación disponible” no sea negativa antes de aumentar al fundador; C se justifica si reembolsos/contracargos reales superan lo supuesto.

## 5. Sensibilidad (una variable a la vez, N=1.000; `csv/sensibilidad.csv`)

| Caso | Resultado mes 12 | Caja mínima | Primer mes ≥ 0 |
|---|---:|---:|---|
| Base v1.1 | 827.898 | −712.096 | 4 |
| Supuestos originales sin IVA de pasarela ni nube | 913.031 | −686.946 | 3 |
| Pasarela IVA recuperable | 842.726 | −707.981 | 4 |
| Nube con crédito de IVA | 898.203 | −690.515 | 4 |
| Comisión posterior 0 / 250 / 750 / 1.000 | 904.316 / 866.107 / 789.689 / 751.480 | ≈ igual | 4 |
| Precio neto + IVA | 1.163.390 | −659.566 | 3 |
| **NO VERIFICADO**: no afecto a IVA (solo si contador confirma exención/exportación) | 1.265.942 | −646.300 | 3 |
| Cloud x2 / x3 / x5 | 487.928 / 147.959 / **−531.981** | −798.078 / −1.019.080 / −12.075.713 | 5 / 7 / no |
| 20% / 70% / 100% referidos | 933.096 / 661.119 / 482.466 | −682.571 / −769.520 / −864.833 | 3 / 4 / 5 |
| 100% por tienda 15% (+IVA) / 30% (+IVA) | 522.731 / 124.689 | −803.741 / −1.150.211 | 5 / 8 |
| 100% tienda sin IVA sobre cuota | 586.285 | −779.124 | 4 |
| Consumidor asume cargos | 920.774 | −687.130 | 3 |
| Churn 14%/10% | 809.896 | −684.900 | 3 |
| Reembolso 12% | 821.960 | −718.034 | 4 |
| Pruebas: conv 8%, abuso x2, 2 d/sem, 6 sem | 385.899 | −1.769.645 | 8 |
| Asesoría 150.000/mes | 737.898 | −1.002.906 | 5 |
| Costo inicial 2.000.000 | 827.898 | −2.212.096 | 4 |

Observaciones: (i) el **costo IA/cloud por usuario** domina (negativo hacia ≈ 1.400 CLP/usuario/mes antes de IVA de nube); (ii) cada 250 CLP menos en el tramo 2 suman ≈ 38.000 CLP/mes a N=1.000; (iii) canal tienda 30% o más referidos pesan más que un churn alto, porque N está fijado en el mes 12 y un churn mayor solo exige más altas; (iv) las reservas no cambian la caja total, solo la “libre” (mínima base −762.435); (v) los tratamientos de IVA (pasarela, nube, tienda) suman ≈ 85.000 CLP/mes de diferencia a N=1.000: son decisiones contables relevantes.

## 6. Simulación del influencer: 2.000 conversiones pagadas (hoja `Influencer`)

**Cómo se cuentan los “tres meses pagados” (no calendario).** El contador es de *pagos confirmados y no revertidos*. Pausa o impago: ese mes no paga y no cuenta; reactivación: el contador continúa (no reinicia); reembolso o contracargo: el pago se revierte, no cuenta y su comisión se revierte (`clawback`=1); descuento: el pago cuenta. Dos métodos se muestran lado a lado:
- **Método K (aproximado)**: la comisión de 1.000 se paga mientras la edad calendario del cliente sea menor que K = ROUND(3/(1−pausa)) (K=3 en base) sobre los pagos esperados `activos × (1−pausa)`. Aproxima meses calendario.
- **Variante de pagos efectivos (exacta en esperanza, n=3)**: para cada cohorte y edad `a`, calcula la probabilidad de que el pago de ese mes sea uno de los 3 primeros del cliente. El alta (edad 0) es el primer pago con certeza; luego cada mes paga con probabilidad q=1−pausa. Para a≥1: P = (1−q)^(a−1) + (a−1)·q·(1−q)^(a−2), y los pagos de tramo 1 son `activos × q × P`. Los demás pagos van a 500.

Resultado base: el método K subestima la comisión en 131.658 CLP (1,5%) porque trata el alta como pago con probabilidad 0,95; con pausa 25% (S8) la diferencia es 227.739.

Supuestos: 2.000 pagos; 80% suscripción OS (1.600) y 20% Personal (400); altas por mes 35/25/18/12/6/4% (meses 1–6); 100% atribuibles al enlace; pausa 5% base. Costos fijos excluidos.

| Escenario | Altas OS netas | Pagos OS 24 m | Meses pagados por alta neta | Comisión 1.000 | Comisión 500 | Personal | Total (K) | Total (variante) | Comisión / neto | Margen contrib. 24 m |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1 Base | 1.528 | 13.157 | 8,6 | 3.933.836 | 4.611.518 | 382.000 | 8.927.354 | 9.059.012 | 27% | 13.012.325 |
| S2 Reembolsos 15% | 1.352 | 11.641 | 8,6 | 3.480.724 | 4.080.347 | 338.000 | 7.899.071 | 8.015.564 | 27% | 11.406.326 |
| S3 Fraude 8% (+5.000/contracargo) | 1.408 | 12.124 | 8,6 | 3.624.896 | 4.249.356 | 352.000 | 8.226.252 | 8.347.570 | 27% | 11.167.334 |
| S4 Cierra mes 5, churn x2, **se sigue pagando** | 1.528 | 9.458 | 6,2 | 3.889.707 | 2.784.222 | 382.000 | 7.055.929 | 7.184.024 | 29% | 8.667.169 |
| S5 Cierra mes 5, churn x2, comisión cesa | 1.528 | 9.458 | 6,2 | 3.486.453 | 484.134 | 366.720 | 4.337.307 | 4.442.813 | 18% | 11.385.791 |
| S6 Churn 20%/mes | 1.528 | 6.572 | 4,3 | 3.467.001 | 1.552.691 | 382.000 | 5.401.692 | 5.513.729 | 31% | 5.471.191 |
| S7 Prueba intensiva (2 d/sem, 8 sem, abuso x3, conv 5%) | 1.528 | 13.157 | 8,6 | 3.933.836 | 4.611.518 | 382.000 | 8.927.354 | 9.059.012 | 27% | **−32.049.008** |
| S8 Combinado | 1.232 | 3.097 | 2,5 | 2.514.875 | 291.249 | 308.000 | 3.114.124 | 3.341.863 | 37% | **−44.039.798** |

Hallazgos:
- **No son 2.000 ingresos permanentes**: de 1.600 altas OS quedan 563 activos al mes 12 y 159 al mes 24. Cada alta neta paga en promedio 8,6 meses en 24.
- Comisión total ≈ 27% del neto; ~52% es comisión posterior de 500.
- S5 vs S4: que la comisión cese o continúe al cierre del afiliado cambia el desembolso en 2,7 M CLP: **decisión del fundador**, debe constar en los términos de afiliación revisados por abogado.
- S7: **la prueba gratuita es el principal riesgo**: costo de pruebas 45,7 M frente a 0,63 M en base; pico de financiamiento 40,9 M (S7) y 44,3 M (S8); S3 requiere 74.484 en el mes 1.
- Reembolsos y fraude reducen ingresos y revierten comisión (`clawback`=1).

## 7. Límites comerciales posibles y criterios para decidir (NO se decidió nada)

1. **Tope de pagos comisionables por referido** (supervivencia 90%/mes; hoja `Equilibrio` D). Comisión esperada y % del neto esperado (precio final): L=3 → 2.710 (40%); L=6 → 3.698 (31%); L=12 → 4.943 (27%); L=24 → 5.956 (26%); sin tope → 6.346 (25%). Criterio: elegir L tal que comisión/neto no supere lo que el fundador acepte ceder y el remanente tras comisión cubra costos variables con holgura.
2. **Tope mensual o total por afiliado**: con S1 el pico mensual es ≈ 1,07 M en el mes 3 (0,64 M el mes 1; 0,24 M el mes 13). Criterio: fijar el tope por debajo del pico de caja que el fundador pueda anticipar.
3. **Ventana de atribución**: cada punto porcentual más de referidos reduce el resultado mes 12 (N=1.000) ≈ 5,6 mil CLP (20% → 100%: −450 mil). Criterio: ventana corta con último enlace válido.
4. **Meses pagados**: ver sección 6; propuesta (RECOMENDACIÓN) de un mes pagado por cada pago confirmado y no revertido de importe > 0 dentro de 30 días; ventana de clawback 30–60 días antes de liquidar al afiliado; comisión por producto y por enlace directo; nunca doble conteo del mismo cliente y producto.
5. **Cupo de prueba** (`Equilibrio` E; costo/día 25 CLP + IVA de nube = 29,75): costo para 1.000 conversiones reales con conversión 15%: 2 d × 4 sem → 1,59 M; 2 d × 8 sem × abuso 3 → 9,52 M. Criterio: cupo por campaña y por usuario (2 días/semana, ventana total p. ej. 4 semanas), un uso por persona/dispositivo.
6. **Tope de gratuitos y de costo cloud por usuario**: sobre ≈ 1.400 CLP/usuario/mes (antes de IVA de nube) el negocio es inviable; fijar presupuesto de IA por usuario y modo degradado.
7. **Canal**: tienda móvil al 15–30% más IVA de la cuota reduce el resultado hasta −85% a N=1.000 (30%); decidir canal solo tras verificar tarifa real aplicable a Chile y si se permite el cobro.

## 8. Cálculos a mano de celdas clave (reproducidos por `verificar_modelo.py`)

**(1) `Reparto!B12` (remanente OS referido pagos 1–3, precio final).** Neto = ROUND(3.000/1,19) = 2.521; IVA = 479. Pasarela = ROUND(3.000 × 0,035 × 1,19) = ROUND(124,95) = **125**. Nube = ROUND((400 + 2×30) × 1,19) = ROUND(547,4) = **547**. Soporte 120. Remanente = 2.521 − 125 − 1.000 − 547 − 120 = **729**; operación disponible = 729 − 1.000 = **−271**.

**(2) `Esc_1000!C72` (cobrado bruto OS mes 1).** Cobrado medio = ROUND(3.000 × (1 − 0,10 × 0,20)) = 2.940. Factor de acumulación (s=0,90, rampa 6): tramo t=7…12 → 4,68559; tramo t=1…6 → 1,579238; total 6,264828 (`B35`); no referidos (s=0,93): 7,061010. Altas OS/mes = 700 / (0,955 × (0,4 × 6,264828 + 0,6 × 7,061010)) = 108,7105; mes 1 = × 1/6 = 18,1184 → × 2.940 = **53.268**.

**(3) `Influencer` S1 comisión tramo 1 = 3.933.836 (método K).** Netas por cohorte: (560, 400, 288, 192, 96, 64) × 0,955 = 1.528; pagos en los 3 primeros meses por alta = 0,95 × (1 + 0,9 + 0,81) = 2,5745; 1.528 × 2,5745 × 1.000 = **3.933.836**. **Variante**: pagos de tramo 1 por alta = 1 + 0,9×0,95 + 0,81×0,95 + 0,729×0,95×(1−0,95²) + 0,6561×0,95×0,00725 + … ≈ 2,6968; 1.528 × 2,6968 ≈ 4.120,7 × 1.000 ≈ **4.120.754**.

**(4) N=1.000, resultado mes 12 = 827.898** (`Esc_1000`, col N): neto 1.857.428 − plataforma 96.558 − comisiones 203.694 − cloud 434.087 − soporte 110.191 − fijos 185.000 (hosting 25.000 + 40.000 × ROUNDUP(1.014,2/1.000) = 105.000; + asesoría 60.000 + otros 20.000) = **827.898**.

## 9. Verificación y diferencias

`verificar_modelo.py` reimplementa en Python puro (solo lee entradas de `Parametros`) los 9 escenarios, los 8 estreses del influencer con su variante y el reparto, y compara **492** salidas con el XLSX recalculado por LibreOffice: **0 diferencias**. Además detecta 14 casos de 1 CLP en el escenario adverso causados por empates exactos .5 en `ROUND` cuyo sentido depende del orden de operaciones en coma flotante (p. ej. Adv_1000 mes 7, soporte Personal 27.317,500000000007); se informan por separado y no son errores de lógica. Un cambio de entrada sin recalcular produce >100 diferencias.

## 10. Limitaciones y pendientes

- Costos de IA/cloud, hosting, asesoría, costo inicial, pasarela y comportamiento de clientes son supuestos; cada uno puede cambiar la conclusión.
- El tratamiento de IVA de pasarela y nube (recuperable o costo) depende del inicio de actividades y de las facturas de compra: **pendiente contador**. Apple IVA sobre cuota: NO VERIFICADO.
- Rampa y tasa de altas son simplificaciones; reactivados se tratan en tramo 500; la variante de pagos efectivos es válida para n=3 y trata la pausa como independiente cada mes.
- No se modelan renta, desfase del IVA, crédito fiscal (0 por defecto), pagos al exterior ni PulgaMercado con intermediación. **Requiere revisión por contador y abogado chilenos.** Pendientes del fundador: precio final vs neto, canal de cobro, quién asume cargos, destino de la comisión en no referidas, uso del incremento de 500, tope/ventana/cupos, cese de comisión al cerrar el afiliado.
