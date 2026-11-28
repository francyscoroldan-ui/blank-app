# Reglamento de afiliación (CANDIDATO, no vigente) - GENIO
Fecha base 2026-11-28. Chile, CLP enteros (redondeo half-up; las comisiones son montos fijos, sin cálculo porcentual). Estado: borrador para decisión del fundador y revisión de un abogado chileno. No cambia precio (CLP 3.000) ni comisiones declaradas (1.000 meses pagados 1-3; 500 desde el mes 4; 1.000 Personal).
Leyenda: [RECOMENDACIÓN] [SUPUESTO] [PENDIENTE-F] decisión del fundador [PENDIENTE-L] verificación legal/tributaria profesional [PARÁMETRO] valor configurable no fijado. Los requisitos legales verificados están en RIESGOS_Y_CUMPLIMIENTO.md y FUENTES.csv.

## 1. Alcance y un solo nivel
1.1 El vendedor (afiliado) obtiene comisión únicamente por ventas atribuibles a SU enlace directo. No hay comisión por reclutar vendedores, ni por ventas de otros vendedores, ni por cuentas gratuitas o registros sin pago. [Del modelo declarado]
1.2 Prohibido ofrecer ingresos por reclutar o estructurar niveles; el sistema no registra relación vendedor-vendedor (diseño: una sola tabla vendedor -> venta). [RECOMENDACIÓN: reduce riesgo de ser considerado esquema piramidal; calificación = PENDIENTE-L]
1.3 La afiliación no crea relación laboral, sociedad ni mandato; el vendedor no puede contratar, cobrar ni prometer en nombre de GENIO. [RECOMENDACIÓN; efecto laboral = PENDIENTE-L]

## 2. Atribución
2.1 Enlace único por vendedor (código opaco, sin datos personales del vendedor en la URL).
2.2 Regla: último enlace válido (last-click) dentro de la ventana; la compra se atribuye a un solo vendedor. Alternativa: primer enlace (first-click) - [PENDIENTE-F; efecto: last-click favorece a quien cierra, first-click a quien descubre; recomendado last-click por simplicidad y menor disputa].
2.3 Ventana de atribución [PARÁMETRO]: propuesta 30 días desde el clic hasta el pago; registro del clic con marca de tiempo UTC. Alternativas 7 / 30 / 60 días [PENDIENTE-F]. Expira si no hay pago; no se renueva por navegación posterior sin nuevo clic.
2.4 Un clic en enlace de otro canal/vendedor posterior reemplaza al anterior (last-click) salvo que el cliente ya tenga compra atribuida: la atribución de un cliente ya adquirido NO cambia (el vendedor original conserva su suscripción mientras continúe pagando).
2.5 Múltiples canales de un mismo vendedor: un enlace por vendedor con parámetro de canal (solo informativo, no cambia la comisión). Si el mismo vendedor figura dos veces, se une en una sola cuenta.
2.6 Si la compra entra por tienda móvil, la atribución depende de lo que permita cada tienda; el enlace web de pago puede no estar permitido dentro de la app (ver RIESGOS 4). Hasta resolver, la atribución móvil es [SUPUESTO: no soportada] y las comisiones solo se prometen para el canal donde la atribución sea técnica y contractualmente posible.
2.7 Doble producto: GENIO.OS (suscripción) y Personal (compra única) son productos separados; cada uno atribuye por separado. Si el cliente llegó por el enlace del vendedor A y compra después el otro producto dentro de la ventana de A, A recibe ambas comisiones. Fuera de ventana, solo atribuye lo que se compre con nuevo enlace. No se presupone que uno exija el otro.

## 3. Hecho generador y "mes pagado"
3.1 Hecho generador: pago confirmado por el procesador (estado "aprobado/liquidado"), no solicitud, intento, ni registro. [RECOMENDACIÓN]
3.2 Mes pagado = período de facturación de una suscripción referida cuyo cobro fue confirmado, no reembolsado, no contracargado y superó el período de maduración (4). El contador n cuenta meses pagados por suscripción referida; comisión: n=1..3 -> 1.000; n>=4 -> 500 (mientras siga pagando).
3.3 Descuentos/promociones [PENDIENTE-F]: A) comisión fija completa si el pago neto >= piso [PARÁMETRO]; B) comisión solo si el pago neto es > 0 y se reduce proporcionalmente; C) sin comisión en meses con descuento >X%. Recomendado A con piso y tope de descuento aprobado por el fundador para no pagar comisión que exceda el ingreso. Efecto: B/C pueden contradecir lo declarado ("1.000 por pago confirmado").
3.4 Pausa: el contador no avanza durante la pausa; no se genera comisión sin pago. Reactivación dentro de [PARÁMETRO: 60 días] continúa el contador y la atribución; después, reinicia como nueva compra, que puede atribuirse a quien traiga el nuevo clic (o al original si no hay otro). [PENDIENTE-F]
3.5 Devolución total o retracto: la comisión de ese mes se anula (reverso). El contador NO se reasigna: los meses siguientes conservan su ordinal (ver simulacion_afiliacion.py caso 2: mes 2 contracargado -> total neto 2.500 en 4 meses).
3.6 Devolución parcial: comisión se mantiene si el neto retenido >= piso; si no, se anula [PENDIENTE-F].
3.7 Contracargo: se revierte la comisión del mes y se retiene el saldo del vendedor hasta cerrar la disputa; contracargos reiterados vinculados al enlace del vendedor son causal de suspensión (8).
3.8 Compra única Personal: 1.000 por pago confirmado y madurado; sin renovaciones.
3.9 Cambio de plan, tarifa o moneda: el contador sigue; los montos de comisión solo los modifica el fundador con aviso previo [PENDIENTE-F: plazo de aviso].

## 4. Maduración, reconciliación y pago
4.1 Maduración [PARÁMETRO]: la comisión queda "devengada" al confirmar el pago y "pagable" tras un período de maduración. Propuesta mínima: >= 15 días y que haya vencido el derecho de retracto efectivamente aplicable (10 días sin expresión de causa en contratos electrónicos, art. 3 bis b Ley 19.496 modificado por Ley 21.398, salvo que en servicios el proveedor lo excluya con aviso previo destacado; 90 días si faltó la confirmación escrita del art. 12 A). Plazos de contracargo de procesador/tienda: NO VERIFICADO. Alternativas: 15 / 30 / 45 días [PENDIENTE-F]; recomendado 30 días por margen del plazo de devolución (hasta 45 días de la ley) y contracargos.
4.2 Reconciliación mensual: se cierra el mes calendario; se compara registro de eventos de pago (fuente: procesador) con el libro de comisiones; diferencias se corrigen en el siguiente cierre. Registro auditable: id de pago, id de cliente (seudónimo), id de vendedor, fecha clic, fecha pago, monto neto, estado, n de mes, comisión.
4.3 Pago mínimo [PARÁMETRO/PENDIENTE-F]: acumulado >= CLP [X] (ej. 10.000) para pagar; saldo menor se arrastra por [12] meses; al término de la relación se paga si >= costo de transferencia o se pierde solo si el reglamento lo informa claramente [PENDIENTE-L].
4.4 Frecuencia: mensual, día fijo después del cierre [PARÁMETRO]. Medio de pago: transferencia a cuenta del propio vendedor; no se piden datos bancarios en esta fase.
4.5 Compensación: saldos negativos (reversos posteriores al pago) se descuentan de pagos futuros; no se exige devolución en efectivo salvo fraude [PENDIENTE-L].

## 5. Documentación tributaria y obligaciones del vendedor
(No se emiten documentos ni se determinan tasas en esta fase.)
- Persona natural en Chile (independiente): boleta de honorarios electrónica por la comisión; retención de Impuesto de Segunda Categoría que debe efectuar quien paga si corresponde; la tasa de retención es 15,25% durante 2026 (VERIFICADO en SII, https://www.sii.cl/destacados/boletas_honorarios/index.html, consultado 2026-11-28; 17% en 2028 por Ley 21.133); cuándo y quién retiene según la figura de GENIO sigue PENDIENTE-L. Si no corresponde retener o hay otro régimen: PENDIENTE-L.
- Persona natural con inicio de actividades de primera categoría (negocio) o empresa (SpA, EIRL, Ltda.): factura (afecta o exenta según corresponda) o documento que fije el SII; IVA según el caso: PENDIENTE-L. La comisión suele ser prestación de servicios de promoción.
- Vendedor extranjero: pago al exterior; pueden aplicar retención de impuesto adicional, convenio de doble tributación, documentación del exterior y requisitos de declaración del pagador. NO VERIFICADO. Recomendación: no admitir vendedores extranjeros en la primera etapa o hacerlo solo con revisión previa por contador [PENDIENTE-F/L].
- Menores de edad: no admitidos [RECOMENDACIÓN].
- Si el modelo se calificara como relación laboral/dependencia, cambiaría el tratamiento: PENDIENTE-L.
- El vendedor es responsable de sus impuestos; GENIO no asesora. Condición de pago: entrega de documento válido; sin documento no se paga (se acumula).
- GENIO (el pagador) tendrá obligaciones propias (registro del gasto, retenciones, declaración jurada de honorarios) dependientes de su figura jurídica aún no definida: PENDIENTE-L.

## 6. Prueba gratuita por influencers (regla candidata)
6.1 Regla propuesta: acceso gratuito limitado a un máximo de 2 días de uso por semana, sin tarjeta, sin renovación automática y sin comisión (no es pago).
6.2 Unidad de límite (decisión del fundador, [PENDIENTE-F]):
- A) Por usuario: 2 días por semana por persona sin importar la campaña. Costo acotado; fácil antiabuso; el influencer no puede darle más.
- B) Por campaña: la campaña tiene un tope de días-usuario por semana (cupo). Cuida presupuesto por influencer; un usuario podría gastar en varias campañas.
- C) Ambos (recomendado): 2 días/semana por usuario Y cupo semanal por campaña. Costo máximo = min(usuarios*2*costo_dia, cupo).
6.3 Qué reinicia la semana: opciones: (i) semana calendario lunes 00:00 a domingo 23:59 America/Santiago (simple, pero permite 2 días el domingo y 2 el lunes); (ii) ventana móvil de 7 días desde el primer día de uso (evita el exploit anterior; recomendada); (iii) semana desde el registro. Recomendado (ii).
6.4 Inicio y fin: el "día" se consume al primer uso del servicio conectado (no al registro); dura 24 h corridas o hasta fin del día calendario [PENDIENTE-F]; recomendado 24 h desde primer uso. Fin del periodo de prueba de campaña: fecha máxima [PARÁMETRO, ej. 4 semanas]. Los días no usados no se acumulan.
6.5 Antiabuso: verificación de correo/teléfono; un acceso por identidad verificada; huella de dispositivo con consentimiento y minimización (ver privacidad en RIESGOS); límite por IP/dispositivo con tolerancia; bloqueo de dominios de correo temporal; límite de consumo por día (tokens/consultas) para acotar costo; cupo de campaña; cuentas gratuitas no generan comisión; detección de cuentas duplicadas (7).
6.6 Transparencia: antes de iniciar, informar duración, qué se pierde al terminar y que no hay cargo; no pedir pago ni tarjeta en la prueba [RECOMENDACIÓN]. Si se distribuye por tienda móvil, aplicar reglas de pruebas de la tienda (RIESGOS 4).
6.7 Escenarios de costo (ver salida_simulacion.txt; costo por día de uso = NO VERIFICADO, valores 50/200/1.000 CLP ilustrativos): 2.000 usuarios x 2 días x 1 semana x 200 = 800.000 CLP; x 4 semanas = 3.200.000. Medir uso real antes de aprobar cupos.
6.8 Conversión: la comisión nace solo al pago confirmado posterior, con la atribución de la campaña dentro de la ventana de 2.3.

## 7. Autocompra, cuentas duplicadas, fraude
7.1 Autocompra: el vendedor no recibe comisión por compras propias ni de su grupo familiar/mismo hogar, empresa o dispositivo/medio de pago. [Cuestión: ¿permitir descuento al vendedor como cliente? PENDIENTE-F]
7.2 Señales: mismo medio de pago, dispositivo, IP, correo/teléfono similares, alta/baja rápida. Resultado: retención de comisión y revisión humana.
7.3 Cuentas duplicadas: un cliente = una identidad; si una persona crea otra cuenta para obtener otra prueba o reasignar atribución, no genera nueva atribución; prevalece la atribución más antigua.
7.4 Publicidad engañosa por el vendedor (promesas de ganancias, de funciones, ocultar que es publicidad), spam, uso de marcas ajenas o compra de tráfico no permitido: causal de retención y término (ver RIESGOS 1).

## 8. Disputas, suspensión y término
8.1 Disputa de atribución o monto: el vendedor reclama dentro de 30 días desde el cierre mensual [PARÁMETRO]; GENIO responde en 15 días hábiles [PARÁMETRO]; evidencia: registro de eventos. Revisión por una persona; decisión motivada. Alternativa de último recurso: mediación/tribunales; cláusula arbitral y tribunal competente: PENDIENTE-L.
8.2 Suspensión inmediata por fraude, publicidad engañosa grave o daños al cliente; comisiones sospechosas retenidas hasta investigar [PARÁMETRO: 60 días].
8.3 Término: por cualquiera con aviso de [30] días [PENDIENTE-F]; por causal sin aviso. Tras el término: se pagan las comisiones devengadas por ventas previas (incluidas renovaciones mientras el cliente siga pagando) hasta [PARÁMETRO: 12 meses] o por la vida de la suscripción [PENDIENTE-F; efecto económico: "residual" vitalicio vs. tope; recomendado tope de continuidad definido por escrito]. Después del término el vendedor retira enlaces y deja de hacer publicidad.
8.4 Modificación del reglamento: aviso previo y aceptación; no retroactivo para ventas ya atribuidas [RECOMENDACIÓN].

## 9. Privacidad de la atribución (resumen; detalle en RIESGOS 6)
Se registran solo: id de enlace, marca de tiempo, evento de pago, estado. El vendedor ve métricas agregadas (conteo de ventas, meses pagados, importe de comisión), no nombres, correos, ni memoria/contenido del asistente de los clientes. [RECOMENDACIÓN]

## 10. Resumen de decisiones pendientes
Ver DECISIONES_FUNDADOR.md (ventana, last-click, maduración, descuentos, pausas, prueba 2d/semana, pago mínimo, extranjeros, residual tras término).
