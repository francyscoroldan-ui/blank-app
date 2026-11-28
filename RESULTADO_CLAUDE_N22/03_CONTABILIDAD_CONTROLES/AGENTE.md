# AGENTE.md (Equipo B, Misión N22)

**Modelo que mi contexto declara (copiado literalmente):** "You are powered by the model named Sonnet 5.5. The exact model ID is claude-sonnet-5-5."

## Tareas realizadas (observadas)
1. Leí en mi carpeta RESTRICCIONES.md, MODELO_NEGOCIO_SANITIZADO.md y ENCARGO_ORIGINAL.md. No abrí otras carpetas, el repositorio git ni material de otros equipos.
2. Descargué con curl (user-agent Mozilla/5.0) a `fuentes/` el texto XML de BCN/LeyChile de: DL 825 (idNorma 6369), Código Tributario (6374) y Ley de Impuesto a la Renta DL 824 (6368), y leí con Python los artículos citados.
3. Escribí con Python y ejecuté `generar_asientos.py`, `verificar_asientos.py`, `conciliar.py`, `simular_webhooks.py`; todos terminaron con OK (71 asientos, 186 líneas cuadradas; conciliación sin diferencias inexplicadas).
4. Redacté los documentos listados abajo.

## Archivos producidos (en la carpeta B)
MANUAL_PROCEDIMIENTOS.md, PLAN_CUENTAS.csv, ASIENTOS.csv, verificar_asientos.py, generar_asientos.py, ESTADOS.md, balance_comprobacion_2026-12-31.csv, balance_comprobacion_2027-01-31.csv, balance_comprobacion_2027-02-28_con_futuro.csv, CONCILIACIONES.md, CONCILIACIONES_calculo.md, conciliacion_lotes.csv, conciliar.py, pasarela_export.csv, banco_extracto.csv, lotes_declarados.csv, CONTROLES.md, simular_webhooks.py, CALENDARIO_Y_CIERRES.md, AGENTE.md, y fuentes/ (descargas de BCN).

## Fuentes consultadas con éxito (fecha de consulta 2026-11-28)
- BCN DL 825 (arts. 5, 9, 14, 21, 23): https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6369
- BCN Código Tributario (arts. 17 y 200): https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6374
- BCN LIR (art. 14 D N°1, N°3, N°8; art. 31 N°5 y N°9): https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6368

## Intentos fallidos
- https://www.bcn.cl/leychile/navegar?idNorma=6369 y 6374: devolvió solo el cascarón de la aplicación web, sin texto de la norma (se usó el endpoint XML).
- https://www.sii.cl/valores_y_fechas/depreciacion/depreciacion2.htm y https://www.sii.cl/destacados/pyme/regimenes_tributarios.html: devolvieron la página de error 404 del SII (1.634 bytes). No se pudo leer la tabla de vida útil ni las guías SII.
- No usé WebSearch.

## Bloqueos y pendientes
- NO VERIFICADO: tabla de vida útil SII (la vida de 72 meses es hipotética), tasa de retención de honorarios (10% hipotético), comisión real de pasarela, tipo de cambio real (950/962 hipotéticos), plazos de F29 y declaraciones, afectación a IVA y emisión de documentos, ajuste de IVA por contracargo, IVA de proveedores del exterior, tratamiento tributario de gastos previos, del dominio anual y de las comisiones de afiliados, y efectos regulatorios de PulgaMercado.
- PENDIENTE del fundador: precio con o sin IVA, régimen y forma jurídica, política de reembolso, ventana de pago de afiliados, regla de meses pagados y atribución por múltiples enlaces, umbral de activación.
- Los números de ASIENTOS.csv, pasarela_export.csv y banco_extracto.csv son sintéticos; no representan datos de nadie.

## v1.1 (correcciones del auditor; originales conservados como *_v1.*)
Copias previas: generar_asientos_v1.py, MANUAL_PROCEDIMIENTOS_v1.md, AGENTE_v1.md, ASIENTOS_v1.csv, ESTADOS_v1.md.
Acciones observadas:
1. Retención de honorarios: WebSearch limitado a sii.cl y curl descargaron a fuentes/ `sii_aumento_gradual.html` y `sii_noticia_15_25.htm`; ambas muestran 15,25% (2026), 16% (2027), 17% (2028). Se reemplazó el 10% por tasa según año de la boleta: pago de 4.000 con boleta 2027 = 640 retenidos, líquido 3.360 (2026 sería 610). Texto de LIR art. 74 N°2 no encontrado en la descarga: queda NO VERIFICADO si GENIO es agente retenedor.
2. Manual: el escenario "sin inicio de actividades ⇒ IVA 0" se rotuló NO VÁLIDO y se convirtió en escenario de riesgo/regularización (Código Tributario art. 68, texto leído en BCN).
3. Nube extranjera: leídos DL 825 art. 8 n) N°3, art. 11 e) y art. 35 A. Variante A (BASE, C14, Factura de Compra, débito y crédito 2.238, neto 0) y variante B (ALT_NUBE_SIN_CREDITO, C14B, costo 14.018 sin crédito, diferencia de cambio 177). La exigencia exacta de Factura de Compra y qué proveedores recargan IVA: NO VERIFICADO.
4. Se agregó cascada_unitaria.py y manual 4.10: 836 antes del fundador, −164 después; −184 sin recuperar IVA de pasarela; −251 con nube con IVA sin crédito (el −76 del director equivale a nube de 400 neto; por cotejar). No vi la planilla del economista.
5. Se corrigió verificar_asientos.py (IVA incluido en 2101 en la base ilustrativa). Se re-ejecutaron generar_asientos.py, verificar_asientos.py (73 asientos, 194 líneas, OK), conciliar.py (OK) y simular_webhooks.py (OK).
