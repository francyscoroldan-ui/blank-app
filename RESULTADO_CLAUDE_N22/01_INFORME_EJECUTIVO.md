# Informe ejecutivo — Misión N22: contabilidad y preparación empresarial de GENIO

Fecha base: 28-11-2026 · Chile · CLP enteros · Redacción: director (Opus 5.5) sobre entregables de los equipos A-D, el auditor E y verificación propia del texto primario.

> **Advertencia.** Este informe es investigación y simulación. No es dictamen legal ni tributario, no constituye ninguna empresa, no emite documentos ni autoriza pagos. **Antes de actuar, un contador y un abogado chilenos habilitados deben revisar todo lo marcado como VERIFICADO, PENDIENTE o NO VERIFICADO.** Las normas cambiaron en 2024, 2025 y en octubre de 2026 (Ley 21.850). Toda cifra legal debe re-verificarse a la fecha en que se use.

Etiquetas: **[V]** requisito legal verificado en fuente oficial el 28-11-2026 (con referencia) · **[R]** recomendación · **[S]** supuesto/parámetro · **[P]** pendiente de decisión del fundador o de profesional · **[NV]** no verificado.

---

## 1. Lo que cambia las decisiones (siete hallazgos)

1. **El precio de 3.000 CLP no alcanza para repartir 1.000 / 1.000 / 1.000 si incluye IVA.** Al consumidor se le informa el precio total con impuestos [V Ley 19.496 art. 30] y la tasa es 19% [V DL 825 art. 14]. Con 3.000 IVA incluido: neto 2.521 e IVA 479. Si 3.000 es neto, el cliente paga 3.570. Cascada por pago de una suscripción referida en sus pagos 1-3 (canal pasarela directa, cifras de costo [S] no verificadas):

   | Concepto | Precio final 3.000 | Precio neto 3.000 + IVA |
   |---|---:|---:|
   | Cobrado | 3.000 | 3.570 |
   | IVA débito | −479 | −570 |
   | Neto | 2.521 | 3.000 |
   | Pasarela 3,5% [S] | −105 | −125 |
   | Comisión vendedor | −1.000 | −1.000 |
   | **Antes de nube y soporte** | **1.416** | **1.875** |
   | Nube/IA 460 + soporte 120 [S] | −580 | −580 |
   | **Remanente para fundador + operación** | **836** | **1.295** |
   | Si el IVA de pasarela no se recupera (−20 / −24) y toda la nube extranjera (460) trae IVA sin crédito (−87), p.ej. antes del inicio de actividades | 729 | 1.184 |

   (El auditor estimó 740 aplicando el IVA sólo a 400 de nube; B lo aplicó a los 460 completos, incluida la parte prorrateada de usuarios gratuitos. El director adopta la cifra conservadora.)

   Conclusión común de B, C y el auditor (los números de B, 416 tras 1.000 al fundador y sin nube, y de C, 836, concilian exactamente): **en los tres primeros pagos no quedan 2.000 para fundador + operación con ninguna de las dos lecturas de precio.** Desde el pago 4 (comisión 500) el remanente sube a 1.336 / 1.795. Los "1.000 del fundador" no son un gasto ni un sueldo: sólo pueden retirarse de utilidades reales y tienen efecto tributario según régimen [R]. **[P] decisión P1: precio final o neto.**

2. **Formalizar antes del primer cobro.** El inicio de actividades debe darse dentro de 2 meses desde el primer acto que genere impuestos [V Código Tributario art. 68]. Desde el 2-ene-2026 los proveedores de medios de pago y los marketplaces deben exigir acreditación de inicio de actividades [V noticia SII 31-12-2025, Ley de Cumplimiento Tributario]. El IVA de compras anteriores al inicio no da crédito [V según A, fuente SII]. Vender suscripciones y licencias es hecho gravado: la ley define "servicio" como toda prestación remunerada [V DL 825 art. 2 N°2].

3. **Tasas de renta recién modificadas.** Ley 21.850 (DO 17-10-2026): primera categoría régimen general 27% AC2026, 25,5% AC2027, 24% AC2028, 23% desde AC2029 [V art. sexto transitorio]. Régimen Pro Pyme (art. 14 D): 12,5% AC2025-2027 y 15% AC2028 [V Circular SII 53/2025, Ley 21.755]; desde AC2029 la ley eliminó la frase de tasa Pro Pyme 25% del art. 20 y no hay instrucción leída: [NV]. PPM Pro Pyme 14 D N°3: 0,25% (rebajado transitoriamente a 0,125% según A) y **0,23% desde 1-ene-2029** [V Ley 21.850 art. 8 N°1 y séptimo transitorio]. El Pro Pyme se aplica por defecto al iniciar si se cumplen requisitos [V LIR art. 14 D N°5 según A].

4. **Nube y APIs del extranjero pagan IVA.** Son hecho gravado [V DL 825 art. 8 n)]. Si GENIO ya es contribuyente IVA, es sujeto del impuesto [V art. 11 e)]: no le recargan IVA y debe emitir Factura de Compra (débito = crédito si hay derecho). Si no ha iniciado, el proveedor extranjero recarga el IVA y es costo sin crédito. Impuesto adicional (LIR art. 59) por proveedor: [P] clasificación con contador.

5. **PulgaMercado no queda automáticamente fuera del IVA aunque GENIO no cobre.** El operador de una "plataforma digital de intermediación" (interfaz que *permita o facilite* la conclusión de ventas entre terceros) es contribuyente como si fuera vendedor habitual, salvo que vendedor o comprador sea contribuyente IVA; no lo son los servicios que sólo consistan en publicidad o procesamiento de pagos [V DL 825 art. 3° bis]. Además, los marketplaces deben exigir inicio de actividades a quienes ofrecen [V noticia SII]. **[R]** Diseñar el escenario inicial como tablón de avisos con contacto directo (sin chat de cierre, reserva, cobro ni calificación de transacción) y **no abrirlo sin asesoría**. El bruto de los vendedores nunca es ingreso de GENIO.

6. **Canal tienda móvil cambia todo.** Apple exige compra dentro de la app para desbloquear contenido digital y para enlazar a pago externo fuera de EE.UU. se requiere autorización específica [V App Review Guidelines 3.1.1/3.1.3]. Programa Small Business de Apple: 15% bajo 1 M USD [V]; 30% estándar [NV]. Google Play exige su facturación; los sistemas alternativos sólo figuran para Corea del Sur, India y EEE (no Chile) [V]; el desarrollador en Chile determina, cobra y remesa el IVA [V ayuda Google Play]. **La atribución por "enlace directo de pago" del vendedor puede ser incompatible con vender dentro de las tiendas** [P decisión de canal].

7. **El programa de prueba gratuita es el mayor riesgo económico.** Con 2 días/semana durante 8 semanas y cuentas múltiples, el costo de pruebas en el escenario del influencer sube a ~45,7 M CLP frente a 0,63 M base y el pico de financiamiento llega a ~40,9 M [S C v1.1, cifras de costo no verificadas]. El costo de IA/cloud por usuario es la variable dominante: sobre ~2.000 CLP/usuario/mes el negocio pierde con cualquier volumen [S].

---

## 2. Decisión propuesta de formalización

| Opción | Cuándo conviene | Costo/complejidad | Responsabilidad |
|---|---|---|---|
| **Persona natural con inicio de actividades en 1ª categoría** (empresario individual) | Fundador único, sin socios, riesgo contractual bajo, pruebas de mercado | Mínimo: sin constitución; contador y firma | Ilimitada con patrimonio personal [NV norma civil, confirmar abogado] |
| **SpA unipersonal** (Registro de Empresas y Sociedades) | Si habrá socios/inversionistas en 12-24 meses, contratos con influencers o datos personales relevantes, o se quiere separar patrimonio | Bajo con "Tu Empresa en un Día" y firma electrónica avanzada; aranceles [NV] | Limitada al aporte [V Código de Comercio art. 424 y ss.] |
| EIRL | Un solo titular persona natural y un solo giro; peor para socios futuros | Similar a SpA | Limitada con causales de responsabilidad ilimitada [V Ley 19.857 art. 12] |
| Honorarios (2ª categoría) | **No calza**: vender licencias/suscripciones requiere boleta de ventas y servicios de 1ª categoría [V según A] | — | — |

**Recomendación del director [R]:** iniciar actividades **antes del primer cobro real y antes de contratar nube a nombre del negocio**. Con la información actual, **SpA unipersonal acogida a Pro Pyme general (14 D N°3)** es la opción más robusta porque el modelo involucra vendedores/influencers, datos personales y posible entrada de socios; persona natural es aceptable si el fundador prioriza costo mínimo y no hay socios ni contratos de riesgo, con plan de migrar a SpA al primer socio. Pro Pyme transparente (14 D N°8) sólo después de que el contador simule el global complementario del dueño. Decisión final: **[P] fundador + contador**.

Giros candidatos [V existencia en listado SII; efecto en patente NV]: 620100 programación informática, 582000 edición de programas, 631100 procesamiento de datos/hosting; 631200 portales web sólo si PulgaMercado opera.

---

## 3. Checklist priorizado

### Ahora (sin ventas)
- [ ] Abrir una carpeta y una planilla de **gastos previos**: factura o boleta a nombre del futuro contribuyente cuando sea posible, fecha, proveedor, monto, moneda, tipo de cambio, para qué sirve. El IVA anterior al inicio no da crédito; la deducibilidad de gastos de organización (LIR art. 31 N°9) se revisa con el contador [V/P].
- [ ] **Separar finanzas**: no usar la cuenta personal para cobros del negocio una vez iniciado; registrar aportes y préstamos del dueño por escrito [R].
- [ ] Decidir **P1 precio final vs neto**, **canal de pago** (directo vs tienda), **figura jurídica** y **comuna/domicilio** (define patente: entre 2,5 y 5 por mil del capital propio, mínimo 1 UTM y máximo 8.000 UTM [V DL 3.063 art. 24]; montos reales por comuna [NV]).
- [ ] Contratar contador habilitado y presupuestar su honorario como costo fijo [S en el modelo].
- [ ] Medir el **costo real de IA/cloud por usuario activo y por día de prueba** con tráfico de prueba propio, sin clientes [R]. Es la variable que decide la viabilidad.
- [ ] Redactar borradores de **términos de suscripción, política de devolución y privacidad** y el **reglamento de afiliación** candidato (D) para revisión de abogado.

### Antes de la primera venta
- [ ] Constituir (si SpA) y dar **inicio de actividades** con giros y domicilio; obtener **patente municipal** de la comuna.
- [ ] Habilitar **boleta electrónica** (consumidor) y **factura electrónica** (clientes empresa), notas de crédito/débito, y **Factura de Compra** para servicios del exterior.
- [ ] Publicar **precio total con IVA** en toda publicidad y checkout [V Ley 19.496 art. 30].
- [ ] Retracto: en contratos electrónicos hay 10 días; en servicios sólo puede excluirse con aviso previo destacado; sin confirmación del art. 12 A el plazo se amplía a 90 días; devolución antes de 45 días; cancelar no puede ser más gravoso que contratar [V Ley 21.398, arts. 3 bis, 17, 17 A]. Si GENIO Personal es "bien" o "servicio": [P abogado].
- [ ] Privacidad: hoy rige la Ley 19.628 [V]; la Ley 21.719 entra en vigencia el 15-10-2027 según BCN [V con observación, confirmar en Diario Oficial]. Diseñar desde ya consentimiento, finalidad y minimización para datos de atribución y memoria del asistente.
- [ ] Contratos con vendedores: un solo nivel, comisión sólo por pago confirmado de enlace directo; documento: boleta de honorarios con **retención 15,25% en 2026, 16% en 2027, 17% en 2028** [V SII] si es persona natural (si GENIO está obligado a retener: [P], LIR art. 74 N°2); factura si es empresa.
- [ ] Definir **una sola regla de "mes pagado"** (recomendada la de D: pago confirmado y no revertido tras 30 días de maduración; la pausa congela el contador; reembolso o contracargo revierte; ordinal no se reasigna) [P].
- [ ] Definir **cupos de prueba**: por usuario *y* por campaña, ventana móvil de 7 días, verificación de cuenta única, tope total por campaña con costo máximo aprobado [R D/C].
- [ ] Montar el libro de movimientos con el **plan de cuentas** de B, referencias únicas e idempotencia de eventos de pago (B CONTROLES).

### Semanal
- [ ] Conciliar pasarela ↔ libro ↔ banco; revisar cobros pendientes/rechazados, reembolsos y contracargos; revisar la cuarentena de eventos duplicados o desordenados [R B].

### Mensual (cierre de 15 pasos en B CALENDARIO_Y_CIERRES §4)
- [ ] Devengar suscripciones por días servidos (el cobro no es ingreso: entra a ingreso diferido) [R B].
- [ ] Comisiones devengadas/pagadas/revertidas con su documento y retención.
- [ ] IVA débito/crédito, Factura de Compra de servicios extranjeros, notas de crédito (rebajan el débito si el servicio se resilia dentro de 6 meses [V DL 825 art. 21 N°2]).
- [ ] **F29** (IVA, PPM, retenciones): hasta el día 12 [V DL 825 art. 64]; día 20 por internet con pago siendo facturador electrónico, día 28 sin pago o sin movimiento [V FAQ SII, verificar calendario de cada mes]. El asistente no declara ni paga: lo hace el fundador o el contador con autorización.
- [ ] Respaldo y bloqueo del período; nunca borrar: corregir con asiento de reversa.

### Anual
- [ ] Cierre anual (B §5), conciliación contable-tributaria, Operación Renta (F22) y declaraciones juradas que correspondan (plazos AT2027 [NV]).
- [ ] Revisar permanencia en Pro Pyme (promedio 3 años ≤ 75.000 UF; ningún año > 85.000 UF [V LIR art. 14 D N°1]) y el régimen desde 2029 [NV].
- [ ] Conservar facturas y boletas al menos 6 años [V DL 825 art. 58]; el plazo de revisión del SII es de 3 o 6 años [V Código Tributario art. 200].

### Más adelante
- [ ] PulgaMercado con cobro, tarifa o liquidación: cambia documentos, dinero de terceros, art. 3° bis y posibles registros; **requiere contador y abogado antes de operar**.
- [ ] Contratación laboral (subordinación ⇒ contrato de trabajo) vs honorarios por entregables autónomos.
- [ ] Ventas al extranjero (exportación de servicios) y tiendas móviles en otros países.

---

## 4. Economía (resumen del modelo C v1.1, todo con costos [S]; base con IVA de pasarela y de nube sin crédito)

| Clientes de pago al mes 12 | 0 | 50 | 1.000 | 2.000 | 10.000 |
|---|---:|---:|---:|---:|---:|
| Resultado mes 12 (CLP) | −105.000 | −94.353 | 827.898 | 1.800.794 | 9.583.973 |
| Caja mínima con caja inicial 0 | −3.020.000 | −2.849.779 | −712.096 | −606.287 | −406.465 |
| Primer mes con resultado ≥ 0 | no | no | 4 | 3 | 2 |

- Equilibrio mensual desde ~145 clientes únicos al mes 12 con costos fijos de 105.000/mes; acumulado a 24 meses desde ~175 [S].
- Escenario adverso apilado: contribución unitaria negativa; pérdida máxima a 24 meses ~45 M con 1.000 clientes y ~410 M con 10.000 [S]. **Escalar sin controles empeora el resultado.**
- Influencer con 2.000 conversiones pagadas: no son 2.000 ingresos permanentes; quedan 563 activos al mes 12 y 159 al mes 24; cada alta paga en promedio 8,6 meses en 24; comisión total ≈ 27% del neto del programa (~8,9-9,1 M según se cuenten meses calendario o pagos efectivos por cohorte), ~52% es la comisión posterior de 500 [S]. "Tres meses pagados" se cuenta por pagos confirmados, no por meses calendario; el modelo trae ambas variantes.
- Decisiones de límite (sin cambiar precio ni comisión): tope de pagos comisionables por referido, tope mensual por afiliado, regla de si la comisión continúa cuando el afiliado cierra su cuenta (diferencia 2,7 M en el escenario influencer), cupos de prueba [P].

---

## 5. Decisiones del fundador (no bloquean el análisis; valor provisional entre paréntesis)
1. Precio final o neto (provisional: tratar 3.000 como precio final y presupuestar con neto 2.521).
2. Canal: directo con pasarela vs tienda móvil (provisional: directo; tienda requiere revisar compatibilidad con atribución por enlace).
3. Figura jurídica (provisional: SpA unipersonal Pro Pyme general).
4. Fecha de inicio de actividades (provisional: antes del primer cobro o de la primera factura de nube).
5. Comuna y domicilio.
6. Regla de "mes pagado" y maduración (provisional: la de D).
7. Destino del remanente cuando la comisión baja a 500 y destino de la "parte vendedor" en ventas no referidas (provisional: reserva para IVA, renta, reembolsos y contracargos hasta conocer costos reales).
8. Cupos de prueba gratuita y tope de costo por campaña.
9. Si la comisión sigue tras el cierre de cuenta del afiliado.
10. PulgaMercado: sólo avisos con contacto directo (provisional) y fecha de asesoría.
11. Contador/asesor y presupuesto fijo mensual.

Lista completa: `02_TRIBUTARIO/PREGUNTAS_FUNDADOR.md` (A, 17 preguntas) y `04_AFILIACION_RIESGOS/DECISIONES_FUNDADOR.md` (D, 19 decisiones).

## 6. Qué no se pudo verificar (resumen)
SERNAC (sin conexión); IVA de Apple en Chile y comisión estándar; aranceles de constitución, notaría y patente por comuna; tasa Pro Pyme desde 2029; plazos de F22 y DJ AT2027; impuesto adicional por proveedor de nube; tipo de cambio de la Factura de Compra; tratamiento de contracargo en IVA; calificación tributaria de comisiones de afiliados y si un Pro Pyme sin contabilidad completa es agente retenedor; costos reales de pasarela, IA/cloud, hosting y asesoría. Detalle en `02_TRIBUTARIO/FUENTES.csv`, `04_AFILIACION_RIESGOS/FUENTES.csv` y el reporte del auditor.
