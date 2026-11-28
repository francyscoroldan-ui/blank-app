# Informe tributario y societario documental — Equipo A (Misión N22)

Fecha base de consulta: 2026-11-28. Moneda: CLP enteros (redondeo half-up al peso en cada documento). Estado: investigación y simulación; no se constituyó, inscribió, emitió, pagó ni contrató nada.

> **Advertencia.** Este documento no es dictamen legal ni tributario. Debe ser revisado por un contador/abogado tributarista chileno habilitado antes de decidir figura jurídica, régimen, clasificación de operaciones o emisión de documentos. Las normas cambian (hubo reformas en 2024, 2025 y octubre de 2026).

## 0. Convenciones

| Etiqueta | Significado |
|---|---|
| **VERIFICADO [F#]** | Leído en fuente oficial. `F#` es el número de fila de `FUENTES.csv` (sin contar el encabezado). |
| **RECOMENDACIÓN** | Propuesta del equipo, no exigida por norma. |
| **SUPUESTO** | Dato de partida o parámetro ilustrativo; no es dato aprobado ni de mercado. |
| **PENDIENTE** | Requiere decisión del fundador o verificación profesional. |
| **NO VERIFICADO** | No se pudo comprobar en fuente oficial; se deja como parámetro. |

Cálculos: `calculos_tributarios.py` (salida en `calculos_salida.txt`), ejecutable con `python3 -I calculos_tributarios.py`. UF usada para umbrales: 41.426,11 del 2026-11-28 [F33]; la ley usa la UF del último día del ejercicio [F2 art. 14 D N°1].

## 1. Hallazgos críticos (lo que más cambia las decisiones)

1. **Los 3.000 CLP no alcanzan para 1.000 + 1.000 + 1.000 si incluyen IVA.** VERIFICADO [F8 art. 30; F1 arts. 14 y 69]: al consumidor se le debe informar el precio total con impuestos y el IVA (19%) se recarga y declara. Con 3.000 IVA incluido: neto 2.521, IVA 479 (cálculo). El reparto deseado de 3.000 deja una brecha de 479 antes de costo de pago, cloud, tienda móvil o renta. Si el 3.000 es neto, el cliente paga 3.570. Decisión del fundador (PREGUNTAS_FUNDADOR P1).
2. **Tasa de primera categoría cambió en octubre de 2026.** VERIFICADO [F4 sexto transitorio]: régimen general 27% (2026), 25,5% (2027), 24% (2028), 23% desde 2029. Pro Pyme (art. 14 D N°3): 12,5% en 2025-2027 y 15% en 2028, condicionado a la cotización del art. 4° transitorio Ley 21.735 que el SII da por cumplida hasta 2028 [F15]. La tasa Pro Pyme desde 2029 no quedó explícita en lo leído: NO VERIFICADO.
3. **Gastos en nube/API del exterior son hecho gravado IVA** (art. 8 letra n) N°3 DL 825) [F1; F12]. Si GENIO ya inició actividades como contribuyente de IVA y lo informa al proveedor, el proveedor no recarga y GENIO debe emitir **Factura de Compra** y declarar el IVA (débito y crédito) [F12; F17-F19]. Antes del inicio de actividades no hay crédito [F41]. Posible impuesto adicional (art. 59 LIR: 15% por programas no estándar; exento si estándar) [F2]: clasificación PENDIENTE.
4. **PulgaMercado puede ser "operador de plataforma digital de intermediación"** (art. 3° bis DL 825) y responder del IVA de ventas de terceros que no sean contribuyentes, aunque GENIO no cobre [F1; F14]. Además, desde el 2 de enero de 2026 los marketplaces deben exigir inicio de actividades a quienes ofrezcan productos o servicios (con excepciones) [F40]. Tratar como riesgo ALTO y PENDIENTE de asesoría; la suposición "GENIO no cobra ni liquida, por tanto no hay efecto tributario" NO está validada.
5. **Canal tienda móvil:** la ayuda de Google Play dice que un desarrollador ubicado en Chile es "responsable de determinar, cobrar y remesar" el IVA de compras de clientes en Chile, y que Google aplica 19% de IVA a su cuota de servicio si el desarrollador no está registrado como contribuyente [F46]. Para Apple no se pudo verificar tratamiento de IVA en Chile (NO VERIFICADO) [F48]. No se puede asumir que la tienda "resuelve" el IVA.
6. **Pro Pyme se aplica por defecto** al iniciar actividades si se cumplen las condiciones y no se opta por otro régimen [F2 art. 14 D N°5]. Eso permite PPM de 0,125% (2025-2027, año de inicio) sobre ingresos [F15].
7. **Retención de honorarios 2026: 15,25%; 2027: 16%; 2028: 17%** [F20; F21]. Aplica a comisiones pagadas a vendedores/influencers personas naturales que emitan boleta de honorarios, si la calificación como honorarios procede (PENDIENTE).
8. **Fecha de inicio de actividades:** debe declararse dentro de 2 meses desde que se comienza cualquier acto que genere impuestos [F3 art. 68; F43]. IVA de facturas anteriores al inicio no es recuperable salvo corrección bajo juramento [F41]. Documentar gastos previos (ver 3.4).
9. **Tipo de cambio de documentos en moneda extranjera:** el SII ha dicho que es el vigente al día de emisión de la factura (Circular 12/1991, vía oficio 1794/2017) [F29]; para la Factura de Compra por servicios del exterior no hay norma específica leída: NO VERIFICADO.

## 2. Figura jurídica: comparación

### 2.1 Cuadro comparativo

| Aspecto | Persona natural con inicio de actividades (1ª categoría, "empresario individual") | EIRL | SpA | Otras (Ltda., SA) |
|---|---|---|---|---|
| Base legal | Código Tributario art. 68 (inicio) [F3] | Ley 19.857 [F6] | Código de Comercio arts. 424 y ss.; Ley 20.659 [F7; F5] | Ley 3.918 / Ley 18.046 (citadas en [F45]; no leídas) |
| Personalidad | No hay persona distinta; el patrimonio del dueño responde | Persona jurídica con patrimonio propio; siempre comercial [F6 art. 2] | Persona jurídica; capital en acciones [F7 art. 424] | Persona jurídica |
| Titular/socios | Una persona | Solo una persona natural [F6 art. 1] | Una o más personas, naturales o jurídicas [F7 art. 424; F45] | Ltda.: 2 a 50 socios [F45] |
| Responsabilidad | Ilimitada con el patrimonio personal del dueño (principio general del derecho civil; norma no leída en esta investigación: NO VERIFICADO, confirmar con abogado) | Limitada al patrimonio de la empresa, con excepciones de responsabilidad ilimitada del titular (actos fuera del objeto, simulados, retiros no correspondientes a utilidades, etc.) [F6 art. 12] | Limitada al aporte [F45] | Ltda.: hasta aportes [F45] |
| Estatuto | No aplica | Escritura pública, inscripción y publicación [F6 art. 3] | Estatuto libre con mínimos (nombre "SpA", objeto, capital, administración, duración) [F7 art. 425]; extracto inscrito y publicado dentro de 60 días [F7 art. 426] | Según tipo |
| Giro | Cualquier actividad lícita que declare | Solo un giro [F45] | Puede tener más de un giro [F45] | Variable |
| Entrada de socios/inversionistas | Obliga a crear sociedad o migrar | Habría que transformar en sociedad (EIRL no admite socios) | Se emiten o transfieren acciones; estatuto libre | Cesión de derechos o aumento de capital con modificación estatutaria |
| Constitución | Aviso de inicio de actividades al SII (formulario 4415) [F43] | Registro de Empresas y Sociedades o escritura pública | Registro de Empresas y Sociedades (Tu Empresa en un Día) con firma electrónica avanzada [F44; F5 art. 11] o escritura/instrumento privado con firmas autorizadas ante notario [F7 art. 425] | Igual |
| Costo de constitución | Sin costo de constitución; costos de firma/clave y contador | NO VERIFICADO (notaría, firma, publicaciones) | NO VERIFICADO; el Registro es "público, gratuito" para consulta [F5 art. 11] pero no se verificó arancel de actuaciones; las ofertas de firma electrónica en la página tenían stock y vigencia limitados [F44] | NO VERIFICADO |
| Regímenes tributarios | Pro Pyme general (D3) o transparente (D8) [F2] | Pro Pyme D3 o D8 [F2 art. 14 D N°8: EIRL puede optar] | Pro Pyme D3 o D8 si todos los accionistas son personas naturales; régimen general A | Igual |
| Patente/permisos | Patente municipal según domicilio [F9 art. 23] | Igual | Igual | Igual |

### 2.2 Criterio de cuándo formalizar (RECOMENDACIÓN, sobre normas VERIFICADAS)

- **Antes del primer cobro real.** El inicio de actividades obliga cuando se efectúa "cualquier acto u operación que constituya elemento necesario para la determinación de los impuestos periódicos" y debe declararse dentro de 2 meses [F3 art. 68; F43]. Vender sin inicio y sin documento expone a multas [F36].
- **Antes de contratar nube/APIs a nombre del negocio**, para que el IVA sea crédito y los gastos queden en el negocio [F41; F12].
- **Antes de abrir un canal de pago o tienda móvil**: los procesadores de pago y marketplaces deben exigir acreditación de inicio de actividades desde el 2-ene-2026, salvo actividad de subsistencia (hasta 5 UTM al mes = 362.200 CLP con UTM de nov-2026) o ferias libres [F40; F32].
- **Persona natural vs sociedad:** mientras el fundador sea único y el riesgo contractual sea bajo, la persona natural minimiza costos de partida; pasa a ser conveniente SpA cuando haya (a) socios o inversionistas, (b) contratos con terceros que superen el patrimonio que se quiere exponer, (c) datos personales de clientes o productos de IA con riesgo de reclamos, (d) vendedores/influencers con contrato de alianza. SpA permite más de un giro y estatuto flexible; EIRL limita a un giro y a un solo titular persona natural [F45]. EIRL tiene causales de responsabilidad ilimitada del titular [F6 art. 12].
- **Restricciones al hacer entrar inversionistas:** el régimen D8 exige que todos los propietarios sean personas naturales contribuyentes de impuestos finales [F2 art. 14 D N°8]; los ingresos de entidades relacionadas se suman para el límite Pro Pyme [F2 D N°1 (b)]; existe excepción para financiamiento certificado por CORFO [F2 D N°2].
- **Decisión final:** PENDIENTE (fundador + contador). Costos reales de constitución, notaría y firma: NO VERIFICADO, parametrizar.

### 2.3 Persona natural "honorarios" (2ª categoría) no es la figura natural para este negocio

- Honorarios del art. 42 N°2 LIR corresponden a profesiones u ocupaciones lucrativas no comprendidas en primera categoría [F2]; los ingresos del art. 42 están exentos de IVA (art. 12 E N°8) [F1].
- La boleta electrónica de ventas y servicios requiere haber iniciado actividades y calificar como contribuyente de **Primera Categoría** [F25]. Vender suscripciones/licencias a consumidores exige boleta de ventas y servicios [F1 art. 53 b)]. Por tanto, vender el producto como "honorarios" no calza. RECOMENDACIÓN: iniciar en primera categoría. PENDIENTE confirmar con el SII/contador, porque el SII homologó a "influencers" a servicios profesionales (honorarios) con RUT genérico para sus ingresos por plataformas [F38; F39]; esa regla no se aplica automáticamente a un desarrollador que vende licencias propias.

## 3. Constitución, RUT, inicio de actividades, giros, domicilio

### 3.1 Pasos (no ejecutados) 

Persona natural (primera categoría):
1. Contar con clave tributaria o Clave Única, ser mayor de 18 años y acreditar domicilio de acuerdo a la actividad [F43].
2. Inicio de actividades en www.sii.cl (Servicios online > RUT e Inicio de Actividades), formulario 4415, dentro de 2 meses desde el primer acto [F43; F3 art. 68]. Para primera categoría deben ingresarse ROL y comuna del domicilio principal y calidad de ocupación [F43].
3. Declarar capital inicial (empresario individual) [F43]. Eso también fija la base de patente (ver 3.5).
4. Si usará facturas: solicitar **verificación de actividad**; puede quedar autorizado de inmediato o debe acreditar la actividad en hasta 5 días hábiles [F42].
5. Habilitación para boleta electrónica: inicio de actividades y primera categoría [F25]; el SII mantiene un sistema gratuito de emisión de boletas [F28; F36].
6. Régimen: queda en Pro Pyme por defecto si cumple y no opta por otro [F2 art. 14 D N°5]. Opciones D8 (transparencia) se comunican hasta el 30 de abril del año siguiente al inicio [F2 D N°8 (c)].

SpA (vía Registro de Empresas y Sociedades):
1. Representante con firma electrónica avanzada; el representante debe ser chileno o extranjero con visa definitiva o temporaria que permita actividades lícitas (no con visa sujeta a contrato) [F44].
2. Constituir en el Registro (estatuto tipo o propio) o por escritura/instrumento privado protocolizado [F44; F7 art. 425]. Inscripción y publicación del extracto: 60 días [F7 art. 426]. Para el procedimiento simplificado el Registro es único y público [F5 art. 11].
3. RUT e inicio de actividades en el SII; pasos 2 a 6 anteriores. El SII asigna RUT a la sociedad constituida en el Registro (el Reglamento lo regula; texto detallado no leído) NO VERIFICADO en detalle [F11].
4. Cuenta bancaria y firma de documentos tributarios: PENDIENTE (fundador).

### 3.2 Códigos de actividad candidatos (listado SII [F30])

| Código | Glosa SII | Afecto IVA / categoría (columnas SII) | Uso candidato |
|---|---|---|---|
| 620100 | Actividades de programación informática | "G / G" (leyenda no encontrada: NO VERIFICADO) | Desarrollo propio; la marca "G" sugiere que también puede ejercerse como profesional |
| 620200 | Consultoría de informática y gestión de instalaciones informáticas | Sí / 1 | Servicio conectado, asistencia |
| 620900 | Otras actividades de tecnología de la información y servicios informáticos | Sí / 1 | Residual |
| 582000 | Edición de programas informáticos | Sí / 1 | Licencia única del software (GENIO Personal) |
| 631100 | Procesamiento de datos, hospedaje y actividades conexas | Sí / 1 | GENIO.OS como servicio alojado |
| 631200 | Portales web | Sí / 1 | PulgaMercado como portal |
| 639900 | Otras actividades de servicios de información n.c.p. | Sí / 1 | Residual |
| 731001 | Servicios de publicidad prestados por empresas | Sí / 1 | Si PulgaMercado vende avisos |
| 479100 | Venta al por menor por correo, por internet y vía telefónica | Sí / 1 | Solo si GENIO revende bienes físicos (no previsto) |
| 479903 | Venta al por menor por comisionistas | Sí / 1 | Solo si GENIO interviniera como comisionista en el futuro |
| 829900 | Otras actividades de servicios de apoyo a las empresas n.c.p. | Sí / 1 | Residual |

RECOMENDACIÓN: partir con 620100 + 582000 + 631100 (y 631200 si PulgaMercado opera). El SII usa el listado como catálogo; la elección definitiva y su efecto en patente municipal y en afecto/no afecto es PENDIENTE (contador). Los códigos se verificaron como existentes; no se verificó su efecto en patente por comuna.

### 3.3 Documentos y registros desde el inicio

- Registro de Compras y Ventas electrónico (art. 59 DL 825) lo construye el SII con los DTE emitidos y recibidos [F1].
- Conservar duplicados/originales de documentos 6 años [F1 art. 58].

### 3.4 Gastos previos al inicio (qué documentar)

- IVA de facturas con fecha anterior al aviso de inicio no es recuperable (salvo corregir fecha de inicio bajo juramento) [F41]. RECOMENDACIÓN: no adquirir cloud/APIs ni herramientas con factura a nombre del negocio antes de iniciar; si ya se compraron, guardar facturas/comprobantes con RUT del fundador y evaluar con el contador si se incorporan como aporte/gasto.
- Gastos de organización y puesta en marcha: amortizables hasta en 6 ejercicios desde que se generan o desde que se obtienen ingresos [F2 art. 31 N°9] (régimen general; el tratamiento en Pro Pyme, que deduce egresos pagados en el ejercicio con aplicación del art. 31 [F2 D N°3 (f)], queda PENDIENTE).
- Regla de deducibilidad: gastos necesarios para producir la renta, asociados al giro y acreditados fehacientemente [F2 art. 31 inc. 1].

### 3.5 Domicilio, patente y permisos (municipio definido vs no definido)

| Situación | Efecto verificado | Pendiente |
|---|---|---|
| **Municipio no definido** | Para inicio en primera categoría el SII exige ROL y comuna del domicilio principal [F43]; no se puede completar sin domicilio. | PENDIENTE: fundador debe definir comuna/domicilio. Patente, tasa y permisos NO VERIFICADOS. |
| **Municipio definido (cualquiera)** | La patente grava toda actividad lucrativa [F9 art. 23]; valor anual = entre 2,5 y 5 por mil del capital propio, mínimo 1 UTM (72.440 CLP en nov-2026) y máximo 8.000 UTM, con tasa que fija el municipio dentro del rango [F9 art. 24; F32]. Los contribuyentes sin balance pagan 1 UTM; los Pro Pyme pagan sobre su capital propio simplificado [F9 art. 24]. | Tasa efectiva de la comuna, plazos de pago y requisitos de zonificación: NO VERIFICADO. |
| **Domicilio en casa habitación** | "Microempresa familiar": giro en casa habitación, máximo 5 trabajadores ajenos a la familia, activos productivos ≤ 1.000 UF (41.426.110 CLP); no se exigen permisos sanitarios/zonificación (con excepción de alimentos) [F9 art. 26]. | PENDIENTE: confirmar elegibilidad en la comuna. |
| **Actividad sin local (solo en línea)** | La ley no exime de patente por ser en línea [F9 art. 23]; sociedades de inversión/profesionales sin domicilio comercial pagan en la comuna del domicilio SII [F9 art. 24]. | NO VERIFICADO tratamiento municipal de actividad 100% digital por comuna. |
| **Deudas de patente** | La Ley 21.850 crea mecanismo para que municipios informen deudas de patente a Tesorería y para imputarlas contra devoluciones anuales de renta [F4 art. 31, DL 3063 arts. 47 bis-47 quáter]. | Texto no leído en detalle: NO VERIFICADO alcance. |
| **Permisos adicionales** | Para patentes de profesionales no se exigen permisos [F9 art. 26]. | Permisos específicos de PulgaMercado o sanitarios: NO VERIFICADO. |

## 4. Documentos tributarios por tipo de operación

Principio verificado: quien realiza operaciones gravadas debe emitir factura o boleta, incluso si no se aplica impuesto [F1 art. 52]; los documentos son exclusivamente electrónicos [F1 art. 54]; boleta si la operación no exige factura [F1 art. 53 b)]; el IVA se indica separadamente en facturas y boletas salvo autorización del SII [F1 art. 69]; los comprobantes de pago electrónicos deben entregarse (representación impresa o virtual) [F26].

| Operación | Documento | Base legal / nota | Estado |
|---|---|---|---|
| Suscripción mensual GENIO.OS a consumidor | Boleta electrónica de ventas y servicios, una por cobro mensual | Servicio (art. 2 N°2) afecto; devengo en emisión de boleta o al término de cada período de pago si es anterior (art. 9 letras a y e) [F1] | VERIFICADO |
| Suscripción mensual a empresa contribuyente de IVA | Factura electrónica afecta | Art. 53 a): factura en operaciones con otros vendedores y prestadores [F1]; requiere verificación de actividad [F42] | VERIFICADO; RECOMENDACIÓN: ofrecer factura solo bajo petición expresa con datos tributarios del cliente |
| Licencia única GENIO Personal | Boleta (consumidor) o factura (empresa) | Software intangible: no encaja en "venta" de bienes corporales (art. 2 N°1); se trata como prestación/servicio remunerado (art. 2 N°2) [F1]. Clasificación como "servicio" vs "cesión de uso" (art. 8 letra h) PENDIENTE; el documento y la tasa son los mismos | VERIFICADO el hecho gravado general; clasificación fina PENDIENTE |
| Servicio digital recurrente de asistencia/IA | Boleta o factura como servicio | Servicio afecto (art. 2 N°2) [F1] | VERIFICADO |
| Descuento antes de facturar | Documento por el precio rebajado | Base imponible es el valor de la operación (art. 15) [F1] | VERIFICADO |
| Descuento o bonificación después de facturar | Nota de crédito electrónica | Art. 21 N°1 y art. 57 [F1] | VERIFICADO |
| Devolución/resciliación (reembolso) | Nota de crédito electrónica; el emisor rebaja débito si la devolución/resciliación ocurre dentro de 6 meses | Art. 21 N°2 y art. 57 [F1]; SII: si la NC se emite después de 6 meses el emisor no rebaja débito [F27] | VERIFICADO |
| Anulación por error propio | Nota de crédito de anulación en el mismo período o el siguiente, referida a un solo documento; fuera de plazo, solicitud administrativa F2117 | [F27] | VERIFICADO |
| Retracto del consumidor | Retracto de 10 días sin expresión de causa en contratos por medios electrónicos. En servicios, el proveedor solo puede excluirlo informando de manera inequívoca, destacada y fácilmente accesible antes de la suscripción y del pago; plazo de 90 días si falta la confirmación escrita del art. 12 A; reembolso sin retención de gastos antes de 45 días, y en servicios solo de lo no prestado aún. Arts. 17 y 17 A: contratos de adhesión accesibles; informar medios y condiciones para terminar el contrato, sin condicionarlo al pago de deudas ni imponer condiciones más gravosas que las de contratar (pacto en contrario se tiene por no escrito) | Ley 19.496 art. 3 bis b), 12 A, 17, 17 A según Ley 21.398 (DO 24-dic-2021) [F8; F57]. Reglamento de exclusiones: no leído (NO VERIFICADO) | VERIFICADO; aplicación a software digital PENDIENTE |
| Contracargo (chargeback) | Documento: PENDIENTE; probablemente nota de crédito si hay resciliación | Circular 39 prevé ajustes por contracargos solo para operador del art. 3 bis [F14] | NO VERIFICADO para GENIO como vendedor |
| Cobro de GENIO a vendedor de PulgaMercado (futuro, tarifa) | Boleta o factura de servicio con IVA | Servicio remunerado [F1 art. 2 N°2] | VERIFICADO el hecho gravado; escenario aparte (sección 8) |
| Venta de terceros en PulgaMercado (GENIO no cobra ni liquida) | GENIO no emite documento por esa venta; el vendedor emite el suyo (si es contribuyente) | Si el vendedor/comprador no es contribuyente, art. 3 bis puede hacer responsable a GENIO como operador [F1; F14] | SUPUESTO no validado; riesgo PENDIENTE |
| Compra de nube/API a proveedor extranjero | Factura de Compra electrónica (código 46) | [F12; F17; F19]; el IVA que conste puede dar crédito [F12] | VERIFICADO |
| Comisión pagada a vendedor/afiliado persona natural | Boleta de honorarios electrónica emitida por el vendedor; retención 15,25% (2026) por el pagador | [F21; F2 art. 74 N°2]; clasificación como honorarios PENDIENTE | VERIFICADO tasa y mecanismo; calificación PENDIENTE |
| Comisión pagada a vendedor empresa | Factura (afecta si el prestador es contribuyente afecto) | Servicio de intermediación/promoción: PENDIENTE | PENDIENTE |
| Venta vía tienda móvil | Documento por la venta al consumidor: PENDIENTE (la tienda cobra y recibe el pago; ver sección 6.3) | [F46] solo indica quién determina IVA | NO VERIFICADO el documento |

## 5. IVA: reglas verificadas

### 5.1 Hecho gravado, devengo, base y tasa

- Tasa 19% sobre la base imponible [F1 art. 14]. Base imponible: valor de la operación más ciertos rubros; no forma parte el IVA [F1 art. 15].
- Servicio: prestación por la cual se percibe remuneración [F1 art. 2 N°2]. Un acceso gratuito no es remunerado; no hay hecho gravado en la prueba gratuita (RECOMENDACIÓN confirmar con contador; ver 5.5).
- Territorialidad de servicios remotos: se presume utilizado en Chile si concurren al menos dos de: IP/geolocalización en Chile, medio de pago emitido o registrado en Chile, domicilio de facturación en Chile, SIM de Chile [F1 art. 5]. Aplica a ventas de GENIO a usuarios en Chile; ventas a usuarios fuera de Chile requieren análisis de exportación de servicios (arts. 12 E y 36): NO VERIFICADO.
- Débito y crédito: débito mensual = IVA recargado en ventas y servicios del período; impuesto = débito − crédito [F1 art. 20]; crédito = IVA recargado en facturas de adquisiciones de gastos generales relacionados con el giro [F1 art. 23 N°1]; no hay crédito por adquisiciones afectas a hechos no gravados o exentos o sin relación con la actividad (N°2); proporcionalidad si el gasto sirve a operaciones gravadas y no gravadas (N°3) [F1]. Para usar crédito debe constar en facturas registradas en el Registro de Compras y Ventas (art. 25) [F1]. Remanente de crédito se acumula al período siguiente (art. 26) [F1].
- Plazo: pago y declaración hasta el día 12 del mes siguiente [F1 art. 64]; por internet con pago hasta el día 20 si es facturador electrónico de primera categoría [F34; F35]; declaración sin pago o sin movimiento hasta el día 28 [F34].
- Postergación del pago hasta 2 meses para Pro Pyme o contabilidad completa/simplificada con ingresos promedio de 3 años ≤ 100.000 UF (4.142.611.000 CLP), con requisitos (correo notificación SII, sin morosidad reiterada, 36 declaraciones IVA y 3 de renta al día); no se posterga la obligación de declarar [F1 art. 64].

### 5.2 Precio final vs neto

- Al consumidor debe informarse el precio total, incluidos impuestos [F8 art. 30]. Por tanto una oferta a consumidor chileno de "3.000" es 3.000 IVA incluido salvo que se diga lo contrario y se exhiba el total. SUPUESTO del encargo: el precio propuesto es 3.000 sin especificar IVA; decisión PENDIENTE (P1).
- Cuadro (cálculo): 

| Precio al consumidor | Neto | IVA | Ingreso neto disponible para reparto |
|---|---|---|---|
| 3.000 IVA incluido | 2.521 | 479 | 2.521 |
| 3.570 IVA incluido (3.000 neto) | 3.000 | 570 | 3.000 |

- Para clientes empresa (contribuyentes de IVA), la factura separa neto e IVA y el cliente usa el IVA como crédito [F1 arts. 23, 69].

### 5.3 Gastos al exterior (cloud/API) y régimen de "servicios digitales"

- Servicios remunerados prestados por no domiciliados que son hecho gravado: puesta a disposición de software, almacenamiento, plataformas o infraestructura informática; intermediación de servicios prestados en Chile; entretenimiento digital; publicidad [F1 art. 8 n)]. La nube y las APIs de proveedores extranjeros caen en la categoría de software/plataformas/infraestructura.
- **Si el beneficiario es contribuyente de IVA** (GENIO tras iniciar actividades): es "sujeto del impuesto" [F1 art. 11 e)]; debe informar su calidad al prestador, que queda liberado de recargar; GENIO recarga, retiene, declara y entera el IVA y emite Factura de Compra [F17; F18; F19; F12 sec. 2.1 y 3]. El IVA de la Factura de Compra da derecho a crédito según reglas generales [F12]. Si el proveedor ya recargó IVA, GENIO puede usar ese IVA como crédito sin pedir devolución [F12].
- **Si el beneficiario no es contribuyente** (persona natural sin inicio o consumidor final): el prestador extranjero aplica el régimen simplificado y cobra IVA; esos prestadores no dan crédito ni emiten documentos tributarios [F1 arts. 35 A, 35 C, 35 D; F16]. Pago del IVA de ese régimen hasta el día 20 [F1 art. 35 E].
- **Impuesto adicional (art. 59 LIR):** 15% por uso de programas computacionales no estándar; exentos los programas estándar (derechos limitados al uso) [F2 art. 59]. Retención por el pagador con la tasa de IA en remesas al exterior (art. 74 N°4) [F2]. El SII señala que una puesta a disposición de software/infraestructura debe analizarse caso a caso entre IVA, IA y exenciones [F12 sec. 2.5.5 c)]. Clasificación de cada proveedor (nube, API de modelos): PENDIENTE; certificado del proveedor recomendado. NO VERIFICADO si algún proveedor concreto queda afecto.
- **Moneda y tipo de cambio:** las facturas deben emitirse en pesos; el tipo de cambio es el vigente al día de emisión [F29]. Para la Factura de Compra por servicio extranjero: NO VERIFICADO; RECOMENDACIÓN: usar el dólar observado del día de la factura del proveedor y guardar el respaldo (el sitio del Banco Central no pudo consultarse [F54]). El régimen simplificado extranjero admite pago en moneda extranjera y conversión a la fecha de pago [F1 art. 35 F; F16], pero eso es del proveedor, no de GENIO.
- Ejemplo ilustrativo (SUPUESTO USD 10 y tipo de cambio 950): monto 9.500; IVA 1.805; GENIO declara débito 1.805 y crédito 1.805 si el gasto se vincula 100% a operaciones gravadas. Neto en caja: 9.500 (el IVA no es costo si hay crédito pleno).
- Si parte del uso de nube sirve a usuarios gratuitos o a operaciones no gravadas, el crédito podría ser proporcional (art. 23 N°3) [F1]: PENDIENTE.

### 5.4 Quién recauda y quién remite

| Flujo | Quién recarga/cobra | Quién declara y paga al Fisco |
|---|---|---|
| Venta directa a consumidor en Chile | GENIO al cliente | GENIO (F29) [F1 arts. 64, 69] |
| Venta vía tienda móvil | La tienda cobra el precio total al cliente | Google: desarrollador en Chile "responsable de determinar, cobrar y remesar" IVA; Apple: NO VERIFICADO [F46; F48]. PENDIENTE quién declara y cómo se documenta |
| Cloud/API extranjero con GENIO ya contribuyente e informado | Nadie recarga | GENIO (Factura de Compra, F29) [F12] |
| Cloud/API extranjero cuando GENIO no es contribuyente | Proveedor extranjero (régimen simplificado) | Proveedor [F1 arts. 35 A-35 E] |
| Comisión a afiliado persona natural con boleta de honorarios | Honorarios exentos de IVA [F1 art. 12 E N°8]; retención de renta por el pagador | GENIO retiene 15,25% (2026) y lo declara en F29 si corresponde; si el receptor opta por PPM propio, él lo paga [F21; F2 art. 74 N°2] |
| Venta de terceros en PulgaMercado sin que GENIO cobre | Vendedor (si es contribuyente) | Vendedor; si no es contribuyente y la operación está gravada, GENIO podría ser responsable (art. 3 bis) [F1; F14] |

Nota sobre art. 74 N°2 LIR: la retención recae sobre quienes paguen rentas del art. 42 N°2 y estén obligados a llevar contabilidad [F2]; el estatus de un Pro Pyme con contabilidad simplificada como agente retenedor se debe confirmar: NO VERIFICADO. Declaración jurada F1879 de retenciones: plazo 27 de marzo en AT 2026 [F37].

### 5.5 Pruebas gratuitas, descuentos y comisiones: efecto IVA y renta

- Sin remuneración no hay servicio (art. 2 N°2) [F1], por lo que el acceso gratuito no genera débito. El costo asociado (cloud) se puede deducir si es necesario, asociado al giro y acreditado [F2 art. 31]; el crédito de IVA de esos gastos podría cuestionarse si se vincula a hechos no gravados [F1 art. 23 N°2-3]. RECOMENDACIÓN: tratar pruebas como campaña de marketing documentada (reglas, límites, destinatarios) y consultarlo.
- Descuentos: ver sección 4. Una promoción por influencer (precio con descuento antes de facturar) reduce base; una devolución posterior requiere nota de crédito.
- La comisión de vendedor es un costo de GENIO (egreso o gasto) y no reduce el IVA del precio al cliente; su documento depende de la calidad del vendedor (ver sección 4).

## 6. Impuesto a la renta: regímenes y obligaciones

### 6.1 Regímenes elegibles (VERIFICADO [F2 art. 14 D y A; F4])

| | Pro Pyme general (D N°3) | Pro Pyme transparente (D N°8) | General (A) |
|---|---|---|---|
| Requisitos | Capital efectivo al inicio ≤ 85.000 UF (3.521.219.350 CLP); promedio anual de ingresos brutos del giro de los 3 ejercicios anteriores ≤ 75.000 UF (3.106.958.250 CLP), pudiendo excederse una vez; ingresos de un año ≤ 85.000 UF; ingresos pasivos (arts. 20 N°1-2, contratos de asociación, participaciones) ≤ 35% | Los de D N°1 y que todos los propietarios sean contribuyentes de impuestos finales (personas naturales, incluso exentos de global complementario) | Sin límites |
| Tasa primera categoría | 12,5% (2025-2027), 15% (2028) condicionado [F15]; desde el año comercial 2029 NO VERIFICADO: tras Ley 21.850 el art. 20 permanente fija 23% y se eliminó la frase que fijaba 25% para Pro Pyme [F4 art. 8 N°3]; sin instrucción SII sobre la tasa Pro Pyme aplicable desde AC2029 no se asume | Sin IDPC: tributan los propietarios sobre la base imponible de la empresa [F2 D N°8] | 27% (2026), 25,5% (2027), 24% (2028), 23% (2029+) [F4] |
| Base | Ingresos percibidos menos egresos pagados (base caja); depreciación instantánea; existencias y gastos pagados | Igual determinación base caja, pero propietarios pagan impuestos finales sobre la base | Devengado con contabilidad completa |
| Registros | Libro de compras y ventas electrónico; contabilidad simplificada (opción 1 ene-30 abr) o completa; exento de registros REX salvo rentas exentas [F2 D N°3 (g)] | Registro de compras y ventas, libro de caja y libro de ingresos y egresos [F2 D N°8 (a) iii] | Contabilidad completa y registros REX/SAC |
| PPM | 0,25% en año de inicio y si ingresos del año previo ≤ 50.000 UF; 0,5% si exceden [F2 D N°3 (k)]; desde el 1-ene-2029 la tasa de los numerales (i) y (ii) pasa de 0,25% a 0,23% (Ley 21.850 art. 8 N°1; art. séptimo transitorio inciso final) [F4]; rebajado a la mitad 2025-2027 (0,125% y 0,25%) [F15] | 0,2% año de inicio y si ingresos del año previo ≤ 50.000 UF [F2 D N°8 (a) viii]; sin rebaja transitoria [F15] | Porcentaje del año previo, 1% si no es determinable (art. 84) [F2]; recálculo transitorio por Ley 21.850 [F4 séptimo transitorio] |
| Pérdidas | Las pérdidas de ejercicios anteriores son egreso [F2 D N°3 (f ii)] | Idem por referencia a (d), (e), (f) | Art. 31 N°3 y arrastre según arts. 31 inc. final (no leído a fondo) |
| Ingreso/permanencia | Se aplica de pleno derecho al iniciar si cumple y no se opta por otro [F2 D N°5]; en otros casos, aviso 1 ene-30 abr; retiro o exclusión: aviso 1 ene-30 abr [F2 D N°7] | Opción hasta 30 abril del año siguiente al inicio; salida a partir del 1 de enero siguiente [F2 D N°8 (c)] | Por opción o salida de Pro Pyme |

Cuantificación de umbrales en CLP: 1.000 UF = 41.426.110; 50.000 UF = 2.071.305.500; 75.000 UF = 3.106.958.250; 85.000 UF = 3.521.219.350; 100.000 UF = 4.142.611.000 (UF 2026-11-28). La ley exige UF del último día de cada ejercicio.

### 6.2 Impuestos finales del dueño (retiros, distribuciones y remuneración)

- Pro Pyme: el propietario paga impuestos finales (global complementario) por retiros o distribuciones; con crédito por impuesto de primera categoría cuando corresponda; sin orden de imputación si no existen rentas exentas o no renta [F2 D N°3 (h), (i)]. Detalle del crédito y restitución: NO VERIFICADO en simulación.
- D8: propietarios tributan sobre la base imponible del año, se retiren o no las utilidades [F2 D N°8 (a) v].
- Tabla IGC AT 2026 (rentas 2025): exento hasta 11.265.804 (13,5 UTA); tramos 4%, 8%, 13,5%, 23%, 30,4%, 35%, 40% [F31]. Para AT 2027 (rentas 2026) la tabla no estaba publicada en lo consultado; se derivó escalando por UTA dic-2026 (873.624), exento aproximado 11.793.924: NO VERIFICADO oficialmente [F32].
- Remuneración del dueño: no se supone sueldo empresarial. En SpA, el pago al accionista-administrador por servicios requiere calificación (trabajo dependiente art. 42 N°1 o honorarios art. 42 N°2): PENDIENTE de contador. Retiros no equivalen a gasto.
- Efecto de EIRL: el titular responde ilimitadamente si percibe rentas que no guarden relación con el giro o efectúa retiros que excedan utilidades líquidas [F6 art. 12].

### 6.3 Calendario operativo (VERIFICADO salvo nota)

| Fecha | Obligación |
|---|---|
| Día 12 de cada mes (o día 20 por internet con pago si es facturador electrónico/BHE; día 28 sin pago o sin movimiento) | F29: IVA, PPM y retenciones del mes anterior [F34; F35; F1 art. 64] |
| Hasta 2 meses desde el primer acto | Declaración de inicio de actividades [F3 art. 68] |
| 1 ene-30 abr | Avisos de ingreso/salida de Pro Pyme, opción contabilidad simplificada [F2 D N°3, N°5, N°7] |
| 1-ene-2029 | PPM Pro Pyme D3: tasa de (k)(i)-(ii) baja de 0,25% a 0,23% (ver nota: la rebaja 2025-2027 a 0,125%/0,25% es distinta y transitoria) [F4; F15] |
| 27 de marzo (AT 2026; AT 2027 NO VERIFICADO) | DJ F1879 retenciones de honorarios [F37] |
| 30 de abril (Operación Renta 2026; fechas AT 2027 NO VERIFICADAS) | F22 anual [F24] |
| Municipal | Declaración de capital propio y pago de patente: fechas por comuna NO VERIFICADO [F9] |

### 6.4 Escenario sin ventas

- Antes del primer cobro, la empresa puede mantenerse sin inicio de actividades (persona natural sin actividad) y sin documentos. Si ya inició actividades sin vender, los períodos mensuales se presentan sin movimiento o con crédito fiscal acumulado por compras (remanente se acumula, art. 26) [F1].
- Sin ingresos no hay base para PPM (porcentaje sobre ingresos brutos) [F2 D N°3 (k)]. Hay costo fijo: contador, firma, patente mínima (1 UTM = 72.440 por año, según capital) [F9 art. 24]; sin ingresos no hay renta imponible.
- La pérdida del ejercicio es un egreso en Pro Pyme del año o ejercicios siguientes [F2 D N°3 (f ii)]; en régimen general se arrastra con reglas propias (NO VERIFICADO detalle).
- Costos de nube pagados sin ventas: IVA como crédito acumulado (siempre que el gasto se relacione con el giro) [F1 arts. 23, 26]; devolución de remanente solo en supuestos del art. 27 bis (activo fijo) [F1].
- RECOMENDACIÓN: si el negocio es precomercial y los gastos son pequeños, evaluar la fecha de inicio para que coincida con el primer cobro o la contratación de nube a nombre del negocio, por la regla de la sección 1 punto 8.

## 7. Escenarios por régimen y canal (cifras de `calculos_tributarios.py`)

Los parámetros marcados SUPUESTO son ilustrativos y no representan datos del fundador. Año comercial 2027, suscripción de 3.000 IVA incluido, N pagadores constantes durante 12 meses, venta directa, sin comisión de procesador (NO VERIFICADA, parametrizar), todo pagado en el ejercicio.

### 7.1 Pro Pyme D3, venta directa (IDPC 12,5%; PPM 0,125%)

Parámetros: comisión a vendedores CV (promedio por pagador por mes) y costo cloud neto CC (por pagador por mes), CV=500 y CC=300 SUPUESTO ilustrativo.

| N pagadores | Ingresos netos año | Gastos pagados | Base imponible | IDPC | PPM anual (0,125%) | IVA débito anual | Crédito IVA por cloud | IVA neto anual |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 50 | 1.512.600 | 480.000 | 1.032.600 | 129.075 | 1.891 | 287.400 | 34.200 | 253.200 |
| 500 | 15.126.000 | 4.800.000 | 10.326.000 | 1.290.750 | 18.908 | 2.874.000 | 342.000 | 2.532.000 |
| 1.000 | 30.252.000 | 9.600.000 | 20.652.000 | 2.581.500 | 37.815 | 5.748.000 | 684.000 | 5.064.000 |
| 2.000 | 60.504.000 | 19.200.000 | 41.304.000 | 5.163.000 | 75.630 | 11.496.000 | 1.368.000 | 10.128.000 |

Con CV=0 y CC=0 (solo efecto fiscal sobre el ingreso): 1.000 pagadores → base 30.252.000, IDPC 3.781.500, IVA 5.748.000.

El IVA no es costo del negocio: es dinero del Fisco recaudado en el precio (479 por cada cobro de 3.000). El IGC del dueño en estos montos queda compensado por el crédito del IDPC en el modelo simplificado (distribución total, crédito sin restitución, tabla escalada); el efecto real: NO VERIFICADO.

### 7.2 Régimen general A, venta directa (IDPC 25,5% en 2027; PPM 1% por no ser determinable en el primer año)

Con CV=500 y CC=300: IDPC 2.633.130 (N=500), 5.266.260 (N=1.000), 10.532.520 (N=2.000); PPM anual 151.260, 302.520 y 605.040 respectivamente (anticipo de impuesto, no costo adicional definitivo). En igualdad de base, Pro Pyme 12,5% reduce el impuesto a menos de la mitad; Pro Pyme es preferible si GENIO cumple las condiciones (RECOMENDACIÓN, sujeta a confirmar los plazos de la tasa rebajada y la condición de cotización).

### 7.3 Pro Pyme D8 (transparencia)

Sin IDPC; el dueño tributa en global complementario sobre la base imponible aunque no retire. PPM 0,2% el año de inicio [F2]. Conviene cuando el dueño no genera otras rentas y está en tramo exento o bajo; no conviene si se retira poco y la base es alta, porque el impuesto se paga sobre la utilidad devengada (RECOMENDACIÓN). Cálculo detallado por régimen: PENDIENTE de contador con datos reales.

### 7.4 Por canal

| Canal | IVA | Comisión del canal | Documento | Estado |
|---|---|---|---|---|
| Directo (procesador de pago) | GENIO recarga y declara 479 por 3.000 | Comisión del procesador: NO VERIFICADO (parametrizar); si el procesador es extranjero aplica IVA B2B sobre su cuota según 5.3 | Boleta | VERIFICADO el IVA; comisión PENDIENTE |
| Google Play | Desarrollador en Chile responsable de determinar, cobrar y remesar IVA; Google carga 19% IVA a su cuota si no hay registro IVA [F46] | Cuota del 15% en suscripciones renovables y en el primer millón de USD de ingresos anuales en el resto de mercados [F47]; sobre 3.000, 15% = 450 (base de la cuota NO VERIFICADA) | PENDIENTE (quién emite boleta al usuario final) | Parcialmente VERIFICADO |
| Apple App Store | NO VERIFICADO (no se halló documento oficial Apple sobre IVA Chile) | Programa Small Business: 15% por debajo de USD 1 millón de proceeds [F48] | NO VERIFICADO | NO VERIFICADO |

## 8. PulgaMercado: separación de escenarios

### 8.1 Escenario inicial: GENIO solo exhibe, no cobra ni liquida

- GENIO no recauda dinero de terceros; no se mezcla su ingreso con el bruto del vendedor (RECOMENDACIÓN: contabilidad y cuentas bancarias separadas).
- **Riesgo art. 3° bis:** un operador de plataforma es contribuyente "como si fuera un vendedor habitual" respecto de operaciones gravadas concluidas a través de la plataforma, salvo cuando el vendedor o el comprador sea contribuyente de IVA; el vendedor/comprador debe informar su calidad, de lo contrario responde el operador [F1; F14 sec. 2.4]. No se considera plataforma la que solo presta publicidad o procesamiento de pagos [F1]. Si PulgaMercado solo exhibe avisos y el contacto es directo, puede calificarse como publicidad; si "facilita la conclusión" de ventas, no. NO VERIFICADO el límite; PENDIENTE de asesoría.
- Operadores de plataformas deben informar al SII la identificación de vendedores y montos pagados cuando se les requiera (art. 35 I) [F1; F14].
- Desde 2-ene-2026 los marketplaces deben exigir acreditación de inicio de actividades a quienes ofrezcan bienes o servicios (excepto actividad de subsistencia hasta 5 UTM mensuales y ferias libres); el SII ofrece API de consulta [F40]. RECOMENDACIÓN: incorporar verificación de RUT en el flujo de alta de vendedores. Texto legal detallado del deber del marketplace: NO VERIFICADO.
- Si el vendedor es persona natural ocasional, la venta de bienes usados puede no estar gravada por falta de habitualidad; la presunción de habitualidad que cita el SII proviene del Reglamento (art. 4) [F14 nota 9]: NO VERIFICADO.

### 8.2 Escenario futuro: monetización o intermediación

- Una tarifa o comisión de GENIO al vendedor es servicio gravado con IVA (art. 2 N°2) [F1].
- Si GENIO cobra el precio al comprador y lo liquida al vendedor, los montos de terceros no son ingreso propio; para PPM, las ventas por cuenta de terceros no se consideran ingresos brutos [F2 art. 84 a)]. El documento de la operación y el rol de GENIO (comisionista/liquidación factura/operador art. 3 bis) quedan PENDIENTES; el código 43 de liquidación-factura aparece en material SII pero no se analizó (NO VERIFICADO).
- Requiere autorización de medio de pago, custodia de fondos y revisión de normas no incluidas aquí (UAF, Ley 19.496, pagos): NO VERIFICADO.

## 9. Comisiones, afiliados e influencers

- Programa de prueba gratuita: ver 5.5.
- Comisión de 1.000 (3 primeros pagos) y 500 (siguientes) por referencia directa: la calificación de la relación (honorarios, factura, comisión mercantil, relación laboral encubierta) es PENDIENTE. El SII homologó a los "creadores de contenido" a servicios profesionales respecto de sus ingresos por plataformas [F38; F39]; no se halló instrucción sobre pagos de comisiones de afiliación.
- Si el afiliado es persona natural y emite boleta de honorarios: retención 15,25% (2026) = 153 por 1.000 (neto a pagar 847), 76 por 500 (neto 424); en 2027 al 16% serían 160 y 80 [F20; cálculo]. El cálculo de redondeo oficial por documento: NO VERIFICADO.
- Si el afiliado es empresa afecta: factura con IVA (1.000 neto → 190 IVA, total 1.190) o monto fijado IVA incluido (1.000 → neto 840, IVA 160). La condición del monto fijo (neto o bruto) debe fijarse en el contrato (P4).
- Cómputo de "meses pagados" (descuento, reactivación, devolución, contracargo, múltiples enlaces, doble producto): decisión del fundador y reglas contractuales; el efecto tributario depende de si cada pago genera boleta y qué notas de crédito se emiten. Aclaración: el plazo de 6 meses es el del DL 825 art. 21 N°2 y art. 70 para rebajar el débito de IVA con nota de crédito en devoluciones o resciliaciones [F1; F27]; NO es una regla de comisiones. La regla de "mes pagado" y de reversión de comisión es decisión del fundador (P5); como ejemplo de diseño (RECOMENDACIÓN, no norma), puede definirse mes pagado como cobro con boleta sin nota de crédito, con plazo de reversión propio y contractual.
- No hay base legal para pagar comisión sin contrato escrito; contrato de alianza PENDIENTE de abogado.

## 10. Contratación laboral, honorarios, proveedores y asesores

- Toda prestación de servicios bajo dependencia y subordinación hace presumir contrato de trabajo [F10 arts. 7-8]; el contrato debe constar por escrito [F10 art. 9]. Los trabajadores independientes quedan fuera salvo disposición expresa [F10 art. 8]. RECOMENDACIÓN: contratar por honorarios solo trabajos autónomos con entregables; para tareas con jornada y subordinación, contrato de trabajo.
- Cotización del empleador (Ley 21.735): 1% desde agosto de 2025, 3,5% desde agosto de 2026, 4,25% desde agosto de 2027, 5% desde agosto de 2028, según tabla del SII que vincula la tasa rebajada Pro Pyme [F15]. Detalle de cotizaciones, gratificación, seguro cesantía y mutual: NO VERIFICADO (no se leyeron normas específicas).
- Honorarios a personas naturales: boleta de honorarios electrónica con retención 15,25% en 2026 [F20; F21]; el pagador la declara en F29 y DJ F1879 [F37].
- Proveedores nacionales: factura electrónica afecta con crédito si el gasto se vincula al giro [F1 art. 23]; proveedor extranjero: ver 5.3.
- Asesores (contador, abogado): honorarios o facturas de servicios; costo parametrizable (NO VERIFICADO).

## 11. Parámetros abiertos

| Parámetro | Valor de partida | Estado |
|---|---|---|
| Precio al consumidor | 3.000 con o sin IVA | PENDIENTE (P1) |
| Retención honorarios | 15,25% (2026); 16% (2027); 17% (2028) | VERIFICADO [F20] |
| IDPC Pro Pyme 2027 | 12,5% | VERIFICADO [F15]; 2029+: NO VERIFICADO |
| IDPC general 2027 | 25,5% | VERIFICADO [F4] |
| PPM Pro Pyme | 0,125% (año inicio/≤50.000 UF) | VERIFICADO [F15] |
| IVA | 19% | VERIFICADO [F1] |
| Cuota tienda Google | 15% suscripciones | VERIFICADO texto de ayuda [F47]; base y aplicación a Chile NO VERIFICADA |
| Cuota tienda Apple | 15% (Small Business) | VERIFICADO programa [F48]; IVA Chile NO VERIFICADO |
| Comisión procesador de pago | NO VERIFICADO | parámetro |
| Tipo de cambio para Factura de Compra | NO VERIFICADO | parámetro |
| Costo cloud | no determinado | parámetro del fundador |
| Costos notaría/firma/contador | NO VERIFICADO | parámetro |
| Patente municipal | 2,5-5 por mil del capital propio, mínimo 1 UTM | VERIFICADO rango [F9]; tasa comunal NO VERIFICADA |

## 12. Lo no comprobado (lista corta)

1. Aranceles de constitución (notaría, firma electrónica, publicación) y costos de contador.
2. Leyenda "G" en el listado de actividades SII para 620100.
3. Tratamiento IVA de la cuota de tienda móvil y de Apple en Chile; documento que se emite al usuario final en ventas vía tienda.
4. Aplicación de impuesto adicional (art. 59 LIR) a proveedores concretos de nube y APIs.
5. Tipo de cambio para Factura de Compra por servicios extranjeros; redondeo SII por documento.
6. Alcance de art. 3° bis y deber de marketplaces sobre PulgaMercado (texto legal del deber y presunción de habitualidad).
7. Calificación tributaria y documento de las comisiones de afiliados/influencers.
8. Tasa Pro Pyme desde el año comercial 2029 (art. 20 queda en 23% y se eliminó la frase de 25% Pro Pyme; sin instrucción SII); tabla de global complementario AT 2027; plazos de F22 y DJ para AT 2027.
9. Patente municipal efectiva por comuna; permisos adicionales; tratamiento de actividad en línea sin local.
10. Estado de Pro Pyme como agente retenedor art. 74 N°2.
11. Tratamiento de contracargos como nota de crédito.
12. Normas laborales de detalle (cotizaciones, gratificación, jornada); Dirección del Trabajo y SERNAC no pudieron consultarse como sitios (se usaron las leyes en BCN).

## 13. Fuentes principales

Ver `FUENTES.csv` (57 filas; 49 consultadas, 8 no accesibles). v1.1: ver sección de cambios en AGENTE.md; la versión anterior está en INFORME_TRIBUTARIO_DOCUMENTAL_v1.md. Fuentes primarias: BCN/LeyChile (DL 825, DL 824, DL 830, Ley 21.850, Ley 20.659, Ley 19.857, Código de Comercio, Ley 19.496, DL 3.063, Código del Trabajo); SII (circulares 12, 39, 42, 53; resoluciones 12/2025, 74/2020, 128/2025; FAQ; tablas de UF/UTM/GC; listado de actividades); Registro de Empresas y Sociedades; ayuda de Google Play; programa Small Business de Apple.
