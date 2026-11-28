# INFORME ECONÓMICO — GENIO.OS / GENIO Personal (Misión N22, Equipo C)

Fecha base 2026-11-28. Chile, CLP. Estado: **simulación**; ningún valor es tarifa aprobada, dictamen legal ni decisión del fundador. Precio y comisiones propuestos NO se modificaron en ningún cálculo base (3.000 / 3.000; 1.000 por los primeros 3 pagos, 500 después; 1.000 por venta única Personal).

Archivos: `MODELO_FINANCIERO.xlsx` (27.935 fórmulas, recalculado con LibreOffice), `gen_modelo.py` (generador), `verificar_modelo.py` (verificación independiente), `exportar_csv.py`, `sensibilidad.py`, `csv/*.csv`.

## 1. Estado de las fuentes (qué es verificado y qué no)

| Dato | Estado | Fuente / nota |
|---|---|---|
| Tasa IVA 19% | **REQUISITO LEGAL VERIFICADO** | DL 825, art. 14 (“tasa de 19% sobre la base imponible”), BCN `https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6369`, consulta 2026-11-28 (copia en `fuentes/dl825.xml`). |
| Si la venta de GENIO está afecta a IVA | **PENDIENTE** (contador/SII) | Se parametriza (`afecto`=1 base; sensibilidad con 0). |
| Apple 15% (Small Business Program, hasta 1 M USD de proceeds) | VERIFICADO parcialmente | `developer.apple.com/app-store/small-business-program/`, 2026-11-28. La tarifa estándar NO figura en la página consultada → 30% queda NO VERIFICADO. |
| Google Play: suscripciones 15%; 15% sobre primeros 1 M USD y 30% sobre el exceso (programa de 15%) | VERIFICADO parcialmente | `support.google.com/googleplay/android-developer/answer/112622`, 2026-11-28. La página lista variantes por región; **aplicabilidad a Chile y a compra única no confirmada**. |
| Tarifa de pasarela local (3,5% + fijo) | **NO VERIFICADO** | Supuesto de trabajo; depende del contrato. |
| Costo IA/cloud (400 CLP/usuario OS/mes; 25 CLP/día de prueba; 30 CLP/usuario gratuito), hosting, asesoría contable, costo inicial | **NO VERIFICADO** | Entradas editables. No se supone cloud gratis ilimitado. |
| Fallidos: página SII de IVA (404), SII PDF DL825 (404), BCN `navegar` (página dinámica sin texto) | — | Se usó el XML de BCN. |

Todo lo demás (churn, impagos, reembolsos, mezcla de productos, 40% referido, etc.) es **SUPUESTO**; ver columna F de la hoja `Parametros`.

## 2. Estructura del modelo (cómo leerlo)

- `Parametros`: todas las entradas (columna Base y columna Adverso), con unidad y fuente/estado.
- `Mensual`: motor de 24 meses por producto para el escenario activo (`esc_N`, `esc_modo`). `Esc_0…Esc_10000` y `Adv_*` son el mismo motor con N fijo. **N = clientes únicos de pago al cierre del mes 12** (quien compra OS y Personal cuenta una vez; la fila “Clientes con ambos productos” lo descuenta). Las altas siguen una rampa de 6 meses (base) o 9 (adverso) y luego continúan a tasa plena hasta el mes 24. El N real difiere ~1,4% del nominal por reactivaciones.
- Cohortes: referidas vs no referidas (40% referidas en base, 70% en adverso; nunca 100%). Para las referidas se separan los suscriptores en tramo 1 (meses pagados 1–3, comisión 1.000) y tramo 2 (500). Cada importe en CLP usa `ROUND(x,0)`; los clientes quedan fraccionarios (esperanza matemática).
- IVA: con precio final 3.000 el cliente paga 3.000, neto = ROUND(3000/1,19) = 2.521 e IVA 479. Con precio neto 3.000 el cliente paga 3.570 y GENIO retiene 3.000 netos. Las comisiones de plataforma se calculan sobre lo cobrado incluyendo IVA y se asumen por GENIO o por el consumidor según `fee_quien`; no son reembolsables al devolver (conservador).
- Fuera del modelo: impuesto a la renta (régimen pendiente), desfase de pago del IVA, PulgaMercado (GENIO no recauda dinero de terceros en el escenario inicial; **validar esa suposición**), IVA de comisiones de plataformas extranjeras.

## 3. Resultados por escenario (base) — CLP

| | 0 | 50 | 1.000 | 2.000 | 10.000 |
|---|---:|---:|---:|---:|---:|
| Clientes únicos mes 12 (real) | 0 | 51 | 1.014 | 2.028 | 10.142 |
| Ingresos brutos cobrados mes 12 (IVA incl.) | 0 | 110.518 | 2.210.339 | 4.420.679 | 22.103.393 |
| Ingresos netos mes 12 | 0 | 92.873 | 1.857.428 | 3.714.856 | 18.574.279 |
| Cargos plataforma mes 12 | 0 | 4.087 | 81.730 | 163.460 | 817.298 |
| Comisiones afiliado mes 12 | 0 | 10.185 | 203.694 | 407.388 | 2.036.939 |
| IA/cloud mes 12 | 0 | 18.239 | 364.779 | 729.558 | 3.647.790 |
| Soporte mes 12 | 0 | 5.459 | 109.194 | 218.387 | 1.091.934 |
| Costos fijos mes 12 | 105.000 | 145.000 | 185.000 | 225.000 | 545.000 |
| **Resultado mes 12** | −105.000 | −90.097 | 913.031 | 1.971.063 | 10.435.318 |
| Resultado acumulado 12 m | −1.760.000 | −1.916.696 | 4.185.965 | 10.411.936 | 60.219.680 |
| Resultado acumulado 24 m | −3.020.000 | −2.755.417 | 19.991.434 | 43.522.880 | 231.934.402 |
| **Caja mínima** (caja inicial 0) | −3.020.000 (mes 24) | −2.755.417 (mes 24) | −686.946 (mes 2) | −590.973 (mes 1) | −374.867 (mes 1) |
| Primer mes con resultado ≥ 0 | no | no | 3 | 2 | 2 |

Escenario **adverso** (columna Adverso: churn 14%/10%, impago 5%, reembolso 12%, fraude 3%, tienda 50% a 30%, pasarela 5%+50, descuentos 25% de 30%, conversión de prueba 8% con abuso x2, 2 días/semana x 6 semanas, cloud x2, soporte x1,5, gratuitos x5, fijos x1,3, 70% referido):

| | 50 | 1.000 | 2.000 | 10.000 |
|---|---:|---:|---:|---:|
| Resultado mes 12 | −262.139 | −1.713.277 | −3.238.054 | −15.436.272 |
| **Pérdida acumulada máxima (24 m)** = financiamiento necesario | 6.490.495 | 35.029.941 | 65.451.922 | 309.295.508 |

Lectura crítica: en el adverso apilado la contribución unitaria es **negativa**, por lo que la pérdida crece con el volumen (escalar sin controles empeora el resultado). Es un techo de estrés, no un pronóstico; las sensibilidades de una variable (sección 5) muestran qué variable pesa más. Con costos fijos solos (N=0) la quema es 105.000/mes + 500.000 iniciales: 3.020.000 en 24 meses (se financia con caja inicial, no con ingresos).

**Punto de equilibrio.** Estático (costos fijos recurrentes 105.000/mes, hoja `Equilibrio` A): se necesitan 58 suscriptores OS no referidos, 79 referidos en pago 4+ y 126 referidos en pagos 1–3 con precio final; 46 / 59 / 82 con precio neto + IVA. Dinámico (motor, rampa 6 m): resultado mensual ≥ 0 en el mes 12 desde ≈ 140 clientes únicos al mes 12, y acumulado 24 m ≥ 0 desde ≈ 175 (barrido con `verificar_modelo.motor`). Con 50 clientes no se cubre.

## 4. Reparto 1.000 / 1.000 / 1.000: ¿es viable? (hoja `Reparto`, canal pasarela, GENIO asume cargos)

Por unidad, precio de lista 3.000:

| | Precio final: OS ref. pagos 1–3 | OS ref. pago 4+ | OS no ref. | Personal ref. | Neto+IVA: OS ref. 1–3 | OS ref. 4+ | OS no ref. |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cobrado al cliente | 3.000 | 3.000 | 3.000 | 3.000 | 3.570 | 3.570 | 3.570 |
| IVA | 479 | 479 | 479 | 479 | 570 | 570 | 570 |
| Neto | 2.521 | 2.521 | 2.521 | 2.521 | 3.000 | 3.000 | 3.000 |
| Pasarela (3,5%, NO VERIF.) | 105 | 105 | 105 | 105 | 125 | 125 | 125 |
| Comisión | 1.000 | 500 | 0 | 1.000 | 1.000 | 500 | 0 |
| IA/cloud + gratuitos prorr. | 460 | 460 | 460 | 15 | 460 | 460 | 460 |
| Soporte | 120 | 120 | 120 | 400 | 120 | 120 | 120 |
| **Remanente** | **836** | **1.336** | **1.836** | 1.001 | 1.295 | 1.795 | 2.295 |
| Operación disponible tras 1.000 al fundador | −164 | 336 | 836 | 1 | 295 | 795 | 1.295 |
| Diferencia vs. objetivo operación 1.000 | −1.164 | −664 | −164 | −999 | −705 | −205 | +295 |

Conclusiones (bajo estos supuestos NO VERIFICADOS, sensibles a cloud):
1. Con **precio final 3.000 IVA incluido**, el esquema nominal 1.000/1.000/1.000 **no cierra**: IVA (479) + pasarela + cloud + soporte consumen ~1.164 CLP, quedan 836 para fundador + operación en pagos 1–3 (objetivo 2.000). Con el IVA incluido, la “operación” no puede absorber “impuestos/cargos” de 1.000 sin recortar fundador.
2. Con **precio neto + IVA** (cliente paga 3.570) queda 1.295 / 1.795: mejora ~459–460 por unidad, pero tampoco llega a 2.000 para fundador+operación mientras haya comisión (sí en no referidos: 2.295).
3. Para las ventas **no referidas** la parte de 1.000 (o 500) no tiene destino fijado: esa decisión vale 1.000 por venta (el remanente pasa de 836 a 1.836).
4. Venta única Personal (referida): remanente 1.001; el costo de soporte de alta (400) pesa.

**Opciones para el incremento de 500 cuando la comisión baja a 500** (informativas, **decide el fundador**): fila del pago 4+ en `Reparto`, precio final / neto+IVA:

| Opción | Fundador | Operación disponible | Reserva |
|---|---:|---:|---:|
| A. +500 al fundador | 1.500 | −164 / 295 | 0 |
| B. +500 a operación | 1.000 | 336 / 795 | 0 |
| C. +500 a reserva (reembolsos, contracargos, cloud) | 1.000 | −164 / 295 | 500 |
| D. 250 fundador + 250 operación | 1.250 | 86 / 545 | 0 |
| E. sin asignar (queda en remanente) | 1.000 | 336 / 795 | 0 |

Criterio sugerido (RECOMENDACIÓN, no decisión): priorizar que “operación disponible” no sea negativa antes de aumentar al fundador; la opción C se justifica si reembolsos/contracargos reales superan lo supuesto (ver sensibilidad).

## 5. Sensibilidad (una variable a la vez, N=1.000; `csv/sensibilidad.csv`)

| Caso | Resultado mes 12 | Caja mínima | Primer mes ≥ 0 |
|---|---:|---:|---|
| Base | 913.031 | −686.946 | 3 |
| Comisión posterior 0 / 250 / 750 / 1.000 | 989.449 / 951.240 / 874.822 / 836.613 | igual | 3 |
| Precio neto + IVA | 1.251.344 | −648.038 | 3 |
| No afecto a IVA | 1.265.942 | −646.300 | 3 |
| Cloud x2 / x3 / x5 | 627.342 / 341.653 / **−229.724** | −752.864 / −855.565 / −5.369.680 | 4 / 5 / no |
| 20% / 70% / 100% referidos | 1.018.076 / 746.499 / 568.111 | −671.614 / −743.000 / −813.658 | 3 / 4 / 5 |
| 100% por tienda 15% / 30% | 656.590 / 322.100 | −757.543 / −914.456 | 4 / 6 |
| Consumidor asume cargos | 991.079 | −677.694 | 3 |
| Churn 14%/10% | 896.570 | −671.356 | 3 |
| Reembolso 12% | 907.988 | −691.445 | 4 |
| Pruebas: conv 8%, abuso x2, 2 d/sem, 6 sem | 541.604 | −1.359.743 | 7 |
| Asesoría 150.000/mes | 823.031 | −956.400 | 4 |
| Costo inicial 2.000.000 | 913.031 | −2.186.946 | 3 |

Observaciones: (i) el **costo IA/cloud por usuario** es la variable dominante (a ≈ 2.000 CLP/usuario/mes el modelo se vuelve negativo); (ii) la comisión de 500 posterior pesa menos que la de 1.000 inicial (cada 250 menos en el tramo 2 suman ≈ 38.000 CLP/mes a N=1.000); (iii) el canal tienda móvil al 30% o la mayor proporción referida reducen el resultado más que un churn alto, porque N está fijado en el mes 12 y un mayor churn solo exige más altas (más comisiones de tramo 1 y pruebas), no menos clientes; (iv) las reservas no cambian la caja total, solo la parte “libre” (caja libre mínima base N=1.000: −736.739).

## 6. Simulación del influencer: 2.000 conversiones pagadas (hoja `Influencer`)

Supuestos: 2.000 pagos iniciales; 80% suscripción OS (1.600) y 20% Personal (400); altas distribuidas por mes 35/25/18/12/6/4% (meses 1–6); 100% atribuibles al enlace; pausas de 5% de los meses calendario entre sobrevivientes; la comisión del tramo 1 se paga en los K = ROUND(3/(1−pausa)) primeros meses calendario (K=3 en base); luego 500 mientras continúe pagando. Costos fijos excluidos (efecto incremental).

| Escenario | Altas OS netas | Meses pagados totales (24 m) | Meses pagados por alta neta | Comisión 1.000 | Comisión posterior 500 | Comisión Personal | Comisión total | Comisión / neto | Margen contrib. 24 m |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1 Base | 1.528 | 13.157 | 8,6 | 3.933.836 | 4.611.518 | 382.000 | 8.927.354 | 27% | 14.554.782 |
| S2 Reembolsos 15% | 1.352 | 11.641 | 8,6 | 3.480.724 | 4.080.347 | 338.000 | 7.899.071 | 27% | 12.787.317 |
| S3 Fraude 8% (+5.000 por contracargo) | 1.408 | 12.124 | 8,6 | 3.624.896 | 4.249.356 | 352.000 | 8.226.252 | 27% | 12.599.690 |
| S4 Cierra mes 5, churn x2, **se sigue pagando** | 1.528 | 9.458 | 6,2 | 3.889.707 | 2.784.222 | 382.000 | 7.055.929 | 29% | 9.814.040 |
| S5 Cierra mes 5, churn x2, comisión cesa | 1.528 | 9.458 | 6,2 | 3.486.453 | 484.134 | 366.720 | 4.337.307 | 18% | 12.532.662 |
| S6 Churn 20%/mes | 1.528 | 6.572 | 4,3 | 3.467.001 | 1.552.691 | 382.000 | 5.401.692 | 31% | 6.309.438 |
| S7 Prueba intensiva (2 d/sem, 8 sem, abuso x3, conv 5%) | 1.528 | 13.157 | 8,6 | 3.933.836 | 4.611.518 | 382.000 | 8.927.354 | 27% | **−23.311.885** |
| S8 Combinado | 1.232 | 3.097 | 2,5 | 2.514.875 | 291.249 | 308.000 | 3.114.124 | 37% | **−36.377.528** |

Hallazgos:
- **No son 2.000 ingresos permanentes**: de 1.600 altas OS quedan 563 activos al mes 12 y 159 al mes 24 (base). Cada alta OS neta paga en promedio 8,6 meses en 24 meses (no 24). Meses pagados ≠ meses calendario; las pausas lo alargan.
- La comisión total equivale a ~27% del neto del programa; el 52% de ella es comisión posterior de 500 (4,6 M de 8,9 M).
- S5 vs S4: la regla de si la comisión cesa o continúa tras el cierre del afiliado cambia el desembolso en 2,7 M CLP: **decisión pendiente del fundador** (y debe constar en términos de afiliación revisados por abogado).
- S7: **la prueba gratuita es el principal riesgo de pérdida**: con 2 días/semana, 8 semanas y cuentas múltiples el costo de pruebas es 38,4 M CLP (frente a 0,53 M en base). Sin cupos y control de cuentas, el programa de influencer destruye caja (pico de financiamiento 33,0 M en S7; 36,7 M en S8; 0 en S1–S6).
- Reembolsos y fraude reducen ingresos y revierten comisión (clawback=1); si no se revierte, se paga comisión por ventas devueltas (parámetro `clawback`).

## 7. Límites comerciales posibles y criterios para decidir (NO se decidió nada)

Cifras: hojas `Equilibrio` (D, E) e `Influencer`.

1. **Tope de pagos comisionables por referido** (supervivencia 90%/mes). Comisión esperada por referido y como % del neto esperado (precio final): L=3 → 2.710 (40%); L=6 → 3.698 (31%); L=12 → 4.943 (27%); L=24 → 5.956 (26%); sin tope (60) → 6.346 (25%). Criterio: elegir L tal que comisión/neto ≤ el margen que el fundador acepte ceder, y que remanente tras comisión cubra costos variables con holgura (≥ 20% del neto, según el criterio que se defina).
2. **Tope mensual o total de comisión por afiliado** (p. ej. máximo X CLP/mes o X CLP totales): con S1 el influencer genera 8,9 M en 24 m con un pico mensual de ≈ 1,07 M en el mes 3 (0,64 M en el mes 1; 0,24 M en el mes 13). Criterio: fijar el tope por debajo del pico mensual de caja que el fundador pueda anticipar.
3. **Ventana de atribución** (días entre clic y compra; vigencia del enlace; qué pasa con varios enlaces): no cambia la economía unitaria pero sí la proporción referida; cada punto porcentual adicional de referidos reduce el resultado mes 12 (N=1.000) ≈ 5,6 mil CLP (de 20% a 100%: −450 mil). Criterio: ventana corta (último enlace dentro de la ventana) para evitar atribuciones oportunistas.
4. **Meses pagados**: propuesta (RECOMENDACIÓN): cuenta un mes pagado por cada pago confirmado y no revertido de importe > 0 dentro de 30 días tras la confirmación; descuento: cuenta, pero la comisión no se reduce salvo decisión del fundador; pausa/impago: no cuenta; reactivación: el contador continúa (no reinicia); reembolso o contracargo: revierte el pago y su comisión (si se aplica clawback, con ventana p. ej. 30–60 días antes de liquidar al afiliado); varios productos: la comisión se calcula por producto comprado y por enlace directo; nunca se cuenta dos veces al mismo cliente por el mismo producto.
5. **Cupo de prueba**: costo por usuario = días/semana × semanas × costo/día (25 CLP, NO VERIF.). Para 1.000 conversiones reales con conversión 15%: 2 d × 4 sem → 1,33 M; 2 d × 8 sem × abuso 3 → 8,0 M. Criterio: fijar cupo por campaña (usuarios máximos) y por usuario (2 días/semana, ventana total p. ej. 4 semanas), un solo uso por persona/dispositivo y verificación mínima, de modo que costo de pruebas por conversión esperada ≤ 15–20% de la contribución del primer año (ver hoja E).
6. **Tope de gratuitos y de costo cloud por usuario**: la sensibilidad muestra que sobre ≈ 1.500–2.000 CLP/usuario/mes el negocio es inviable; el fundador debe fijar un presupuesto de IA por usuario y un modo degradado.
7. **Canal**: una proporción alta por tienda móvil al 15–30% reduce el resultado (hasta −65% a N=1.000 con 30%); decidir canal solo tras verificar si la tienda permite el cobro y su tarifa real aplicable a Chile.

## 8. Cálculos a mano de celdas clave (reproducidos por `verificar_modelo.py`)

**(1) `Reparto!B12` (remanente OS referido pagos 1–3, precio final).** Neto = ROUND(3.000/1,19) = ROUND(2.521,008) = 2.521; IVA = 3.000 − 2.521 = 479. Pasarela = ROUND(3.000 × 0,035) = 105. Cloud = 400 + 2 × 30 = 460. Soporte 120. Remanente = 2.521 − 105 − 1.000 − 460 − 120 = **836**. Operación disponible = 836 − 1.000 = **−164**.

**(2) `Esc_1000!C72` (cobrado bruto OS mes 1).** Cobrado medio con descuento = ROUND(3.000 × (1 − 0,10 × 0,20)) = 2.940. Factor de acumulación 12 m referida (s = 1 − 0,08 − 0,02 = 0,90): Σ g(t)·0,9^(12−t), con g = min(1,t/6): tramo t = 7…12 → 1+0,9+0,81+0,729+0,6561+0,59049 = 4,68559; tramo t = 1…6 → 0,052302+0,116226+0,19371+0,286978+0,398581+0,531441 = 1,579238; total **6,264828** (celda B35). Para no referidos (s = 0,93): 7,061010. Altas OS/mes = 700 / (0,955 × (0,4 × 6,264828 + 0,6 × 7,061010)) = 700 / 6,439165 = **108,7105**. Altas mes 1 = 108,7105 × (1/6) = 18,1184 → cobros 18,1184 → × 2.940 = **53.268**.

**(3) `Influencer!D(Comisión tramo 1)` S1 = 3.933.836.** Altas OS brutas por cohorte 560/400/288/192/96/64 (suma 1.600); netas × (1 − 0,04 − 0,005) = 1.528. Sobrevivencia 1 − 0,08 − 0,02 = 0,90; pago esperado por mes calendario = 0,95 (pausa 5%). Pagos en los 3 primeros meses por alta neta = 0,95 × (1 + 0,9 + 0,81) = 2,5745. Total = 1.528 × 2,5745 = 3.933,836 pagos × 1.000 = **3.933.836**.

**(4) `Escenarios` N=1.000, resultado mes 12 = 913.031** a partir de `Esc_1000` (col N): neto 1.857.428 − plataforma 81.730 − comisiones 203.694 − cloud 364.779 − soporte 109.194 − fijos 185.000, donde hosting = 25.000 + 40.000 × ROUNDUP(1.014,2/1.000) = 25.000 + 40.000 × 2 = 105.000 y fijos = 105.000 + 60.000 (asesoría) + 20.000 (otros) = 185.000. Comprobación: 1.857.428 − 81.730 − 203.694 − 364.779 − 109.194 − 185.000 = 913.031.

## 9. Verificación y diferencias

`verificar_modelo.py` reimplementa en Python puro (lee solo las entradas de `Parametros`) el motor de los 9 escenarios, los 8 estreses del influencer y el reparto, y compara **460** salidas con el XLSX recalculado por LibreOffice 24: **0 diferencias** en el modelo entregado (tolerancia 0,5 CLP; relativa 1e-6 en clientes). Prueba de sensibilidad del propio verificador: cambiando entradas y recalculando, aparecieron 7 diferencias de **1 CLP** en una prueba con otros parámetros por redondeo en fronteras de .5 al acumular (precio neto+IVA, tienda 30–70%, renta 10%, crédito IVA 50%); no afectan conclusiones. Un cambio de entrada sin recalcular produce >100 diferencias (el verificador no es vacuo).

## 10. Limitaciones y pendientes

- Costos de IA/cloud, hosting, asesoría, costo inicial, pasarela y comportamiento de clientes son supuestos; cada uno puede cambiar la conclusión (sección 5).
- Rampa y tasa de altas son simplificaciones (tasa plena constante tras la rampa; prueba y conversión en el mismo mes).
- Reactivados se tratan en tramo 500 (subestima comisión si reactivan antes del tercer pago pagado); la pausa en el influencer usa K = ROUND(3/(1−p)), que sobreestima ligeramente el tramo 1.
- No se modelan renta, desfase de IVA, crédito fiscal (0 por defecto), pagos al exterior, PulgaMercado con intermediación (analizar por separado) ni apropiación contable. **Requiere revisión por contador y abogado habilitados en Chile.** Pendientes de decisión del fundador: precio final vs neto, canal de cobro, quién asume cargos, destino de la comisión en ventas no referidas, uso del incremento de 500, tope/ventana/cupos, y si la comisión cesa al cerrar el afiliado.
