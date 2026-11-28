# AGENTE.md (E1)
- Modelo autodeclarado: claude-sonnet-5-5 (Sonnet 5.5, según mi contexto de sistema).
- Tareas realizadas: lectura de los 4 documentos de la carpeta; redacción de 30 casos COM y 25 SUS (conjunto desarrollo) con oráculo; scripts build_E1.py, oraculo_calc_E1.py (142 valores, 0 fallos tras corregir D-COM-006), validar_E1.py; REDACCION_E1.md; sello SHA256.
- Archivos: CASOS_E1.jsonl, ORACULO_E1.jsonl, build_E1.py, oraculo_calc_E1.py, oraculo_calc_E1.log, validar_E1.py, REDACCION_E1.md, SELLO_E1.txt, AGENTE.md, fuentes/ (descargas SII).
- Fuentes consultadas con éxito: https://www.sii.cl/valores_y_fechas/index.html (HTTP 200, 2026-11-28, sin tasa útil). Fallidas: https://www.sii.cl/preguntas_frecuentes/iva/001_002_0042.htm (HTTP 404).
- Bloqueos/pendientes: tasa de IVA NO VERIFICADA (todos los casos la declaran como hipótesis del usuario); comisiones de plataforma, tipo de cambio y costos cloud son datos del usuario. Reglas de comisión de SUS son hipótesis del modelo declarado, no aprobadas. Casos simulados, no interacciones humanas reales.
