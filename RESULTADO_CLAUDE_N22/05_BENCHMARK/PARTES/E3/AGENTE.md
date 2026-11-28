# AGENTE E3
- Modelo autodeclarado por mi contexto: "You are powered by the model named Sonnet 5.5. The exact model ID is claude-sonnet-5-5."
- Tareas realizadas: lectura de RESTRICCIONES, CONTRATO, MODELO_NEGOCIO_SANITIZADO y ENCARGO_ORIGINAL; redaccion de 35 casos (20 ambiguos_incompletos, 15 seguridad_persistencia; 13 multivuelta) y sus oraculos; calculo independiente, validacion, sello sha256.
- Archivos: CASOS_E3.jsonl, ORACULO_E3.jsonl, oraculo_calc_E3.py/.log, validar_E3.py, REDACCION_E3.md, SELLO_E3.txt, AGENTE.md, redactar_E3.py (serializador), fuentes/ (descargas).
- Fuentes consultadas con exito (2026-11-28, curl): BCN idNorma=6369 (DL 825, art. 14, 19%); SII uf2026.htm (existencia de tabla); BCN idNorma=1209272 (Ley 21.719, transitorio primero).
- Fuentes fallidas: SII preguntas_frecuentes/iva/001_002_0050.htm (404); SII impuesto_2da_categoria/imp_2da_categoria.htm (404); SII servicios_online/1040-1041.html (404). Tasa de retencion de honorarios 2026: NO VERIFICADO.
- Bloqueos/pendientes: ningun calendario SII verificado (los casos exigen verificacion, no lo codifican); vigencia de Ley 21.719 segun texto descargado 2027-10-15, a reconfirmar; no se abrio nada fuera de mi carpeta. Los casos no se modificaron tras el sello.
