# Controles internos (Equipo B, Misión N22)

Alcance: diseño de controles para un fundador único. No se accedió a cuentas reales, claves ni datos de clientes. Las pruebas se hicieron con datos sintéticos (`simular_webhooks.py`, `conciliar.py`, `verificar_asientos.py`). Etiquetas: RECOMENDACIÓN, SUPUESTO, PENDIENTE, NO VERIFICADO como en el manual. Ningún control de este documento es requisito legal verificado, salvo la conservación de libros y documentos (Código Tributario art. 17 y 200, VERIFICADO en BCN el 2026-11-28).

## 1. Referencias únicas e idempotencia
- Cada transacción tiene una **clave única por evento** del proveedor (`event_id`) y una **clave por transacción** (`id_tx`). En el libro, el campo `ref` de cada asiento apunta a ellas (PG-0001, FAC-0001, BCO-…).
- Restricción de base de datos (RECOMENDACIÓN para quien programe): índice único sobre `event_id` y sobre (`id_tx`, tipo de evento, secuencia). Una inserción repetida debe devolver el resultado ya guardado, no crear otro asiento.
- Una compra se identifica con un identificador de pedido generado por GENIO antes de redirigir a la pasarela; el pago se vincula a ese identificador. Un cliente que pulsa dos veces genera un solo pedido pendiente.
- El libro nunca se alimenta por "recibimos un webhook": se alimenta por el estado final conciliado de la transacción (aprobado/reembolsado/disputado) y su referencia.

## 2. Duplicados, webhooks repetidos y desordenados
Prueba reproducible: `python3 -I simular_webhooks.py`.

Entrada simulada (sintética): llegan el reembolso e2 antes que el cobro e1; e1 llega dos veces; e2 llega repetido; e4 intenta reembolsar más de lo cobrado.

Resultado observado:
- e1 duplicado ignorado por idempotencia; e2 duplicado ignorado.
- e2 se guarda en espera y solo se aplica cuando e1 (secuencia 1) ya fue aplicado: orden correcto sin importar la llegada.
- Reembolsos acumulados 2.000 de 3.000 (e2+e3); e4 (1.500) excedería el bruto y queda en **cuarentena** con alerta, no se aplica ni se pierde.

Reglas:
1. Guardar primero el evento crudo en un registro de solo anexado (append-only) con hora de recepción; procesar después.
2. Aplicar eventos por secuencia o, si el proveedor no la entrega, por hora del evento más estado esperado (máquina de estados: pendiente → aprobado → reembolsado parcial/total; disputa en paralelo). Si el proveedor no entrega secuencia ni orden confiable: NO VERIFICADO; consultar documentación de la pasarela elegida.
3. Responder rápido al webhook y verificar su autenticidad (firma o consulta al API del proveedor) antes de confiar; el mecanismo exacto es NO VERIFICADO hasta elegir pasarela.
4. Un evento que contradice el estado (reembolso sin cobro previo tras un tiempo prudente, estado que retrocede) va a cuarentena y se revisa a mano.
5. Verificación diaria: contar cobros aprobados del proveedor vs pedidos pagados en GENIO; cualquier diferencia se investiga el mismo día.

## 3. Reembolsos parciales
- Un reembolso nunca supera bruto menos reembolsos previos (control de la simulación, e4).
- Se registra siempre con su nota de crédito/rebaja de IVA (DL 825 art. 21, VERIFICADO el texto) y la parte neta/IVA se calcula con la regla del manual (CLP 1.000 → neto 840, IVA 160).
- Si el reembolso es sobre un período ya devengado, va a contra-ingreso 4103; si no, a 2104.
- Un reembolso distinto del medio de pago original, o sobre cierto monto (parámetro, ejemplo CLP 20.000), requiere segunda revisión diferida (ver sección 7).
- La comisión de afiliado asociada se reversa o se crea cuenta por cobrar según esté o no pagada (C07, C09).

## 4. Fecha de corte
- El mes contable cierra el último día; los reportes de pasarela y banco se descargan después del primer día hábil siguiente.
- Reglas de asignación de período: cobro → fecha de aprobación; liquidación → fecha del abono bancario; gasto en USD → fecha de la factura del proveedor; devengo → fecha de servicio.
- Cualquier movimiento con fecha posterior al corte pero perteneciente al período se contabiliza en un asiento del período siguiente con glosa explicativa; no se retroceden meses cerrados.
- Seguimiento de partidas en tránsito: lista con fecha esperada (ej. L-004: 1.875 el 31-dic, abonado 4-ene).

## 5. Pista de auditoría
- Cada línea del libro lleva: caso, número de asiento, fecha, cuenta, glosa, escenario y `ref` al documento o evento. La numeración de asientos es correlativa y no se reutiliza.
- Se guarda quién registró (usuario), cuándo (marca de tiempo del sistema) y desde dónde (RECOMENDACIÓN); el CSV sintético no incluye ese campo, la base de datos real sí debe incluirlo.
- Registro de cambios de parámetros (tasa de IVA, comisiones, tipo de cambio, vida útil) con fecha de vigencia, autor, motivo y fuente: un cambio de parámetro no reescribe asientos pasados.
- Cada asiento automático guarda también los valores usados para calcularlo (precio, tasa, días, tipo de cambio) para reproducir el cálculo.
- Los reportes del proveedor (export de la pasarela y extracto bancario) se guardan sin modificar, con su hash y fecha de descarga (RECOMENDACIÓN).

## 6. Corrección por reversa (nunca borrar)
- Un asiento publicado es inmutable. El error se corrige con un asiento de reversa que invierte debe y haber, referencia al original y motivo; luego el asiento correcto.
- Ejemplo en `ASIENTOS.csv` caso C18: el 22-ene se registró un gasto personal como gasto de operación (7.000); el 25-ene se reversa y se registra como retiro. `verificar_asientos.py` rechaza importes negativos, líneas en cero y asientos descuadrados.
- Cierres de período: una vez firmado el cierre mensual no se agregan asientos con fecha anterior; las correcciones van en el período abierto con nota. (Reglas de rectificación de declaraciones ya presentadas: NO VERIFICADO, ver contador.)

## 7. Segregación de funciones con fundador único (controles compensatorios)
Con una sola persona no existe segregación real. Compensaciones propuestas (RECOMENDACIÓN):
1. **Roles técnicos separados**: cuentas distintas para operar el negocio (ingresos y gastos de la empresa) y para administrar la contabilidad; el agente de IA tiene permisos de **lectura** sobre bancos y pasarelas; nunca puede pagar, retirar, emitir documentos ni presentar declaraciones. Las acciones críticas requieren confirmación humana explícita (del fundador o del contador).
2. **Doble llave diferida**: reembolsos sobre el umbral, pagos a afiliados, retiros del dueño y pagos al exterior se preparan un día y se aprueban al siguiente (quien revisa es el mismo fundador, pero la demora permite detectar errores) y, sobre un monto mayor definido (PENDIENTE), los revisa el contador.
3. **Revisión externa mensual**: el contador habilitado recibe cada mes el balance de comprobación, la conciliación y los respaldos; no necesita acceso de operación.
4. **Cuenta de empresa con doble factor de autenticación**, claves en gestor de contraseñas, y un contacto de emergencia (persona de confianza) con instrucciones selladas. Esto es una recomendación operativa, no una exigencia legal verificada.
5. **Alertas** sobre: retiros, cambios de datos bancarios de afiliados, reembolsos, contracargos, diferencias de conciliación, accesos fuera de horario.
6. **Límites**: los afiliados no reciben pagos sin documento de respaldo y sin pasar la ventana de reembolso; un monto máximo diario de pago automático (PENDIENTE).
7. **Revisión trimestral** de accesos: quién tiene qué clave y por qué.
Riesgo residual: el fundador puede eludir controles. Por eso la revisión periódica del contador y la conservación de evidencias externas (extractos, reportes de pasarela) son el control principal.

## 8. Respaldo y exportación
- Fuente de verdad: base de datos del libro (a definir) + exports inmutables mensuales en CSV (ASIENTOS, balance de comprobación, conciliación) y PDF/archivo de los reportes originales.
- Regla 3-2-1 (RECOMENDACIÓN): 3 copias, 2 medios distintos, 1 fuera de línea o en otra ubicación; copias diarias automáticas de la base y respaldo mensual cifrado.
- **Prueba de restauración** trimestral: restaurar un respaldo en un entorno aislado y reejecutar `verificar_asientos.py` (debe dar los mismos totales); una copia que no se probó no cuenta.
- Exportación íntegra a formato abierto (CSV/JSON) en cualquier momento, a pedido del contador o ante fiscalización; los libros electrónicos en forma de hojas sueltas o sistemas computacionales pueden requerir autorización del SII (Código Tributario art. 17: el Director Regional puede autorizar hojas sueltas; texto leído en parte; procedimiento y requisitos para sistemas computacionales NO VERIFICADOS).
- Los datos personales de clientes se minimizan en los respaldos contables (solo ref y monto); la ley de protección de datos personales y plazos de borrado: NO VERIFICADO en este equipo.
- Plazo de conservación: ver `CALENDARIO_Y_CIERRES.md`.

## 9. Matriz resumen de riesgos y controles

| Riesgo | Control | Detección | Prueba incluida |
|---|---|---|---|
| Doble contabilización por webhook repetido | Idempotencia por event_id | Conteo diario vs proveedor | simular_webhooks.py |
| Eventos desordenados | Cola por secuencia/estado | Cuarentena | simular_webhooks.py |
| Reembolso mayor al cobro | Tope acumulado | Cuarentena + alerta | simular_webhooks.py (e4) |
| Diferencia pasarela-banco | Conciliación por lote | Reporte semanal | conciliar.py secciones C y G |
| Desfase de fecha de corte | Fecha de abono + depósito en tránsito | Conciliación mensual | conciliar.py sección E (1.875) |
| Gasto personal en la empresa | Reclasificación a retiro con reversa | Revisión mensual del extracto | C18 |
| Contracargo no reconocido | Cuenta 1107 y alerta | Conciliación | C09/C10 |
| Comisión de afiliado indebida | Ventana + reversa/clawback | Reporte de comisiones por venta | C07/C09/C11 |
| Dinero de terceros mezclado | Cuenta segregada 1109 = 2108 | Cuadre diario | verificar_asientos.py (2027-02-28: 19.000 = 19.000) |
| Cambio de tasa o parámetro sin trazabilidad | Registro de parámetros con vigencia | Auditoría trimestral | manual sección 7 |
