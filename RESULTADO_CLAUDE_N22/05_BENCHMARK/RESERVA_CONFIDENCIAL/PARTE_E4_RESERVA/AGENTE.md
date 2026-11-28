# AGENTE.md (E4, reserva)
- Modelo autodeclarado por mi contexto: "You are powered by the model named Sonnet 5.5. The exact model ID is claude-sonnet-5-5."
- Tareas realizadas: lectura de los 4 documentos de la carpeta; descarga de fuentes oficiales BCN; redaccion de 40 casos de reserva R-001..R-040 y su oraculo; script de recalculo (154 valores, 3 asientos, 0 discrepancias); validador (OK); REDACCION_E4.md con comprobacion manual de 5 casos; sellado SHA-256.
- Archivos producidos: CASOS_E4.jsonl, ORACULO_E4.jsonl, oraculo_calc_E4.py, oraculo_calc_E4.log, validar_E4.py, validar_E4.log, build_E4.py (herramienta de redaccion), REDACCION_E4.md, SELLO_E4.txt, AGENTE.md, fuentes/.
- Fuentes consultadas con exito (2026-11-28): BCN obtxml idNorma 6369 (DL 825), 6374 (Codigo Tributario), 61438 (Ley 19.496, tras un primer 401 "Not Allowed" reintentado con exito), 141599 (Ley 19.628); www.sii.cl y www.sii.cl/destacados/iva/index.html respondieron 200 con contenido minimo (no usado como fuente).
- Fuentes fallidas: BCN navegar (pagina SPA sin texto), varias URL de www.sii.cl (404), www.sernac.cl (sin respuesta), www.dt.gob.cl (pagina de 452 bytes sin contenido util).
- Bloqueos/pendientes: NO VERIFICADO: retencion de honorarios, calendario SII, UTM, interes penal e IPC, aranceles y gastos de aduana, comisiones de tiendas de apps, aplicabilidad del retracto a software, estado de la nueva ley de datos personales. Auditoria de los casos queda para otro agente. Sellado hecho tras la ultima ejecucion del validador; no modificar los JSONL.
- Solo acciones observadas; no se leyo nada fuera de la carpeta E4.

## v1.1 (tras auditoria)
- Reanudado tras corte por limite de uso: no habia nada de v1.1 hecho; v1 sellado intacto (sha256sum -c OK).
- Producidos: CASOS_E4_v1_1.jsonl (41), ORACULO_E4_v1_1.jsonl, CAMBIOS_v1_1.md, SELLO_E4_v1_1.txt, build_v1_1.py, oraculo_calc_E4_v1_1.log (167 valores, 0 discrepancias), validar_E4_v1_1.log (OK). Scripts calc/validar ahora aceptan E4_SUFFIX.
- Fuentes adicionales consultadas con exito: BCN Ley 21.719 y Ley 21.850; Diario Oficial Ley 21.398; SII noticias 2025-12-31 y 2026 (Ley de Reconstruccion); Circular SII 53/2025; Google Play answer 112622; Apple SBP. Fallida: BCN obtxml de Ley 21.398 (401) y copia BCN de Ley 19.496 desactualizada (2021-04-20).
- NO VERIFICADO: art. 35 I para operador local, comision estandar Apple 30%, base de multas, condonacion, requisitos Pro Pyme.
