# Calendario de documentos, cierres e intervención de contador (Equipo B, Misión N22)

Estado: diseño. No hay empresa constituida; los plazos de declaración y las fechas de presentación no se verificaron y se dejan como NO VERIFICADO. Responsable "Fundador" = fundador único; "Contador" = contador habilitado chileno (a contratar, PENDIENTE); "Sistema" = proceso automático del libro.

## 1. Plazo de conservación (fuente)
- Libros de contabilidad y documentación respaldatoria: **mientras esté pendiente el plazo del SII para revisar las declaraciones** (Código Tributario art. 17, VERIFICADO, BCN 2026-11-28, https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6374).
- Ese plazo de revisión es de **3 años** desde la expiración del plazo legal de pago y de **6 años** si la declaración no se presentó o fue maliciosamente falsa (Código Tributario art. 200, VERIFICADO, misma URL). Para evitar cálculos finos, RECOMENDACIÓN: conservar **6 años desde el cierre del año comercial** de cada documento, y más si hay proceso, fiscalización, pérdida tributaria arrastrada o litigio abierto.
- Documentos laborales, de protección de datos y de contratos con plazos propios: NO VERIFICADO en este equipo; se consulta con abogado.

## 2. Qué conservar desde ahora

| Documento / registro | Frecuencia | Responsable | Plazo de conservación | Nota |
|---|---|---|---|---|
| Pagos y respaldos de gastos previos a la formalización (boletas, facturas, transferencias, contratos de servicios) | Al ocurrir, desde ya | Fundador | 6 años (RECOMENDACIÓN, ver sección 1) | Sin documento no hay gasto; ver manual 4.4 |
| Comprobantes de aportes, préstamos y retiros del dueño; contrato de préstamo | Al ocurrir | Fundador | 6 años | Evita confundir aporte, préstamo y retiro |
| Constitución, inicio de actividades, giro, autorizaciones y poderes (cuando existan) | Al ocurrir | Fundador | Permanente | Documentos legales; NO VERIFICADO que haya plazo menor |
| Documentos tributarios emitidos y recibidos (boletas, facturas, notas de crédito/débito, guías si aplicaran) | Al ocurrir; descarga mensual | Sistema + Fundador | 6 años | Emisión depende de régimen/IVA: NO VERIFICADO |
| Libros exigibles según régimen (compras y ventas, ingresos y egresos, caja, diario, mayor) | Mensual | Contador / Sistema | 6 años | Ver manual sección 6 |
| Export de la pasarela y extracto del banco, sin modificar | Mensual (y semanal para conciliar) | Fundador | 6 años | Con hash y fecha de descarga |
| Conciliaciones firmadas y diferencias explicadas | Mensual | Fundador, revisa Contador | 6 años | Salida de `conciliar.py` |
| Contratos con afiliados, términos de afiliación y condiciones de pago | Al firmar y cada cambio | Fundador | Vigencia + 6 años | Condiciones definitivas PENDIENTES |
| Registro de comisiones devengadas/pagadas/revertidas y documento del afiliado | Mensual | Sistema | 6 años | Retención: NO VERIFICADO |
| Facturas de nube/API en USD, tipo de cambio usado y fuente | Mensual | Sistema + Fundador | 6 años | Dólar observado del Banco Central (NO consultado) |
| Dominio, hosting, suscripciones de software (facturas y vencimientos) | Anual / al renovar | Fundador | 6 años | Calendario de renovaciones |
| Activos: factura de compra, fecha de puesta en uso, vida útil usada, registro de depreciación | Al comprar; mensual | Fundador, Contador | Vida del activo + 6 años | Tabla SII: NO VERIFICADO |
| Reembolsos, contracargos, evidencia de entrega y comunicaciones con la pasarela | Al ocurrir | Fundador | 6 años | Evidencia para disputas |
| Términos de servicio, política de privacidad y versión aceptada por cliente | Al cambiar | Fundador | Mientras estén vigentes + 6 años | NO VERIFICADO plazo de datos personales |
| Registro de parámetros contables (tasa, comisiones, vida útil, TC) con vigencia | Al cambiar | Fundador | 6 años | Pista de auditoría |
| Declaraciones y pagos de impuestos (F29, F22, PPM) y sus comprobantes | Mensual y anual | Contador | 6 años | Plazos: NO VERIFICADO |
| Copias de respaldo y prueba de restauración | Diario / trimestral | Sistema / Fundador | Rotación definida; la última por año se guarda 6 años | Ver CONTROLES.md |
| Registro de acuerdos y aprobaciones del fundador sobre PENDIENTES | Al decidir | Fundador | Permanente | Evita tratar un supuesto como decisión |

## 3. Calendario de rutina

| Cuándo | Qué | Responsable |
|---|---|---|
| Diario | Revisar cuarentena de eventos, alertas de reembolso/contracargo, cobros aprobados vs pedidos pagados | Sistema, revisa Fundador |
| Semanal | Conciliar pasarela vs libro y lotes vs banco; revisar cobros pendientes y rechazados | Fundador |
| Mensual (primeros 5 días hábiles, plazos legales NO VERIFICADOS) | Cierre mensual (sección 4) | Fundador, revisa Contador |
| Trimestral | Prueba de restauración, revisión de accesos, revisión de parámetros, revisión de saldos por cobrar y antigüedad | Fundador |
| Anual | Cierre anual (sección 5), conciliación contable–tributaria, renovación de dominios, inventario de activos | Contador |

## 4. Checklist de cierre mensual
1. Descargar export de pasarela y extracto bancario del mes y guardarlos sin modificar (hash y fecha).
2. Ejecutar la conciliación pasarela–banco–libro y explicar cada diferencia (nada en cero sin evidencia).
3. Revisar que cada asiento del mes cuadre y que no haya líneas con cuenta inexistente (`verificar_asientos.py` termina con OK).
4. Devengar suscripciones: traspasar de 2104 a 4101 los días servidos del mes (prorrata diaria).
5. Revisar cobros pendientes y rechazados del mes; reversar los vencidos.
6. Reconocer reembolsos, devoluciones y contracargos del mes; revisar disputas abiertas (1107).
7. Revisar comisiones de afiliado: devengadas, pagadas, revertidas, por cobrar (1108); validar documentos de respaldo y retenciones.
8. Registrar gastos del mes: nube/API en USD con tipo de cambio de fecha de factura y diferencia al pagar; hosting y herramientas.
9. Amortizar gastos pagados por anticipado (dominio) y depreciar activos.
10. Determinar IVA débito y crédito del mes, preparar F29 con el Contador; si hay remanente, dejar el arrastre documentado (NO VERIFICADO reajuste).
11. Revisar retiros y aportes del dueño; reclasificar gastos personales detectados (con reversa).
12. Si existe escenario PulgaMercado, cuadrar cuenta segregada 1109 con 2108 y confirmar que no hay mezcla con la cuenta operativa.
13. Generar balance de comprobación y estados (`ESTADOS.md`); calcular caja disponible = banco − obligaciones exigibles.
14. Revisar variaciones inusuales contra el mes anterior (ventas, comisión de pasarela %, costo de nube por usuario pagado).
15. Respaldar libro y reportes; guardar el cierre (firma/fecha) y bloquear el período.

## 5. Checklist de cierre anual
1. Completar los 12 cierres mensuales y sus conciliaciones.
2. Inventario físico/digital de activos y baja de los dados de baja; recalcular depreciación; verificar vida útil con tabla vigente del SII (NO VERIFICADO).
3. Reexpresar cuentas por pagar en USD al dólar de cierre (método tributario NO VERIFICADO).
4. Revisar saldos de clientes, proveedores, afiliados, dueño (2106, 2107, 3102), IVA y retenciones; confirmar saldos con terceros si corresponde.
5. Determinar resultado contable, **base tributaria según el régimen vigente** y conciliación contable–tributaria (ilustración en `ESTADOS.md`).
6. Revisar el tratamiento de pérdidas, gastos previos (LIR art. 31 N°9), diferidos y dominio anual con el Contador.
7. Preparar declaraciones anuales y certificados exigidos (NO VERIFICADO cuáles ni cuándo); el Contador las presenta con autorización del fundador.
8. Evaluar si se mantiene el régimen, si cambia la forma jurídica y si superó límites (Pro Pyme: promedio de ingresos 75.000 UF y tope de 85.000 UF, VERIFICADO el texto de la LIR art. 14 D N°1).
9. Archivar el año completo (libros, reportes, respaldos) y marcar fecha de inicio del plazo de conservación.
10. Cerrar el período y abrir resultados acumulados (3103) con el resultado del año.

## 6. Cuándo debe intervenir un contador habilitado
Intervención obligatoria o recomendada (la obligación legal concreta de cada punto es NO VERIFICADA; en la duda, consultar):
1. **Antes de constituir o iniciar actividades**: elegir régimen y forma jurídica, giro, IVA, documentos a emitir y si conviene Pro Pyme general o transparente (PENDIENTE).
2. **Antes de cobrar el primer peso** con un medio de pago real: confirmar que se puede cobrar sin inicio de actividades o con cuál documento.
3. **Cada declaración mensual y anual** (F29, renta); el agente de IA no presenta ni paga.
4. Ante el **primer contracargo perdido**, para decidir el ajuste de IVA y el tratamiento contable.
5. **Pagos a afiliados**: forma de documentar, retención y posible calificación laboral/tributaria; con abogado.
6. **Servicios del exterior** (nube, APIs): IVA, retenciones o impuestos adicionales, y documentación de pagos.
7. **PulgaMercado con dinero de terceros**: cualquier cambio del escenario base requiere contador y abogado antes de operarlo.
8. **Cambio de régimen o de forma jurídica**, aportes mayores o préstamos del dueño con intereses, retiros regulares.
9. **Activos sobre el umbral**, compras en el exterior, depreciación acelerada o instantánea.
10. **Fiscalización, citación o requerimiento del SII**, o notificaciones de la Tesorería.
11. **Dudas sobre gastos previos a formalización** y su deducibilidad.
12. **Ventas fuera de Chile** (clientes extranjeros, tienda móvil): efecto en IVA/exportación de servicios.
13. **Cierre anual** y firma de estados cuando se requieran por terceros (banco, inversionistas).
14. Cuando los ingresos acumulados se acerquen a los límites del régimen o a umbrales de obligación de contabilidad completa.

Entregables mínimos al Contador cada mes: balance de comprobación, conciliación, export de pasarela, extracto, listado de documentos emitidos/recibidos, listado de comisiones de afiliados, y las preguntas abiertas.
