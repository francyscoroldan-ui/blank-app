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
