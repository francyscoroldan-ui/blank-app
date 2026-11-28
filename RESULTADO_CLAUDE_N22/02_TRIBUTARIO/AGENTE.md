# AGENTE.md — Equipo A (Misión N22)

## Modelo autodeclarado
Mi contexto de sistema declara: "You are powered by the model named Sonnet 5.5. The exact model ID is claude-sonnet-5-5." (copiado literalmente).

## Tareas realizadas (acciones observadas)
1. Leí RESTRICCIONES.md, MODELO_NEGOCIO_SANITIZADO.md y ENCARGO_ORIGINAL.md de la carpeta A.
2. Descargué por curl (con proxy del entorno) normas consolidadas desde BCN/LeyChile (vía `obtxml`): DL 825, DL 824, DL 830, Ley 21.850, Ley 20.659, Ley 19.857, Código de Comercio, Ley 19.496, DL 3.063 (Decreto 2.385), Código del Trabajo y Decreto 45 (Reglamento Ley 20.659), y las convertí a texto con `fetch_ley.py`.
3. Descargué circulares, resoluciones, FAQ, tablas y listado de actividades del SII; ayuda de Google Play; programa Small Business de Apple; páginas del Registro de Empresas y Sociedades.
4. Usé WebSearch para localizar URLs oficiales (SII, BCN, Google, Apple) y confirmar la existencia de la Ley 21.850; los hechos citados en el informe provienen de los documentos descargados, salvo los marcados.
5. Leí los artículos relevantes (IVA, renta, PPM, retención de honorarios, patente, Ley 21.850, circulares 42, 53, 39) y extraje cifras.
6. Escribí y ejecuté `calculos_tributarios.py` (salida en `calculos_salida.txt`) y `genera_fuentes.py` (genera `FUENTES.csv`).

## Archivos producidos (carpeta A)
- INFORME_TRIBUTARIO_DOCUMENTAL.md
- FUENTES.csv (56 filas: 48 consultada_ok, 8 no_accesible)
- PREGUNTAS_FUNDADOR.md
- AGENTE.md
- calculos_tributarios.py, calculos_salida.txt, fetch_ley.py, genera_fuentes.py
- fuentes/ (descargas: XML/TXT de leyes, PDF y HTML de SII, Google y Apple)

## Fuentes consultadas con éxito
Ver FUENTES.csv. Principales: BCN (leyes arriba), SII (Circulares 12, 39, 42, 53/2025-2020; Res. 12/2025, 74/2020, 128/2025; FAQ de IVA, F29, honorarios, notas de crédito, inicio de actividades; tablas UF, UTM/UTA y Global Complementario; listado de actividades; plazos de DJ AT 2026), Registro de Empresas y Sociedades, Google Play Console Help, Apple Small Business Program.

## Fuentes fallidas
tgr.cl (Tesorería, proxy 403), sernac.cl (conexión cerrada), registrodeempresasysociedades.cl sin www (403; con www funcionó), nuevo.leychile.cl (403), dt.gob.cl página de contratos (404), bcentral.cl (respuesta vacía: dólar observado no consultado), páginas de Apple tax and price (404), varias URL SII conjeturadas (404).

## Bloqueos y pendientes
- No se pudo consultar SERNAC, Tesorería ni Banco Central como sitios; se usó la ley en BCN.
- No se verificó: aranceles de constitución, costo de firma y notaría, leyenda "G" del listado SII, tratamiento IVA de Apple en Chile, documento al consumidor en ventas por tienda, impuesto adicional para proveedores concretos de nube/API, tipo de cambio para Factura de Compra, deber legal detallado de marketplaces (art. 3° bis y exigencia de inicio de actividades), calificación de comisiones de afiliados, tasa Pro Pyme posterior a 2028, plazos de F22 y DJ para AT 2027, tasa comunal de patente, normas laborales de detalle.
- Dato de contexto: la Ley 21.850 (octubre de 2026) cambió la tasa del régimen general; tasa Pro Pyme 12,5% depende de la Ley 21.755 (Circular SII 53/2025).
- Los parámetros ilustrativos del escenario (comisión 500, cloud 300, USD 10, tipo de cambio 950, descuento 20%, fee de tienda 15% sobre precio final) son SUPUESTOS del equipo, no datos del fundador.
- No se constituyó, inscribió, pagó ni emitió nada; no se pidieron ni inventaron RUT, datos bancarios ni claves.

## v1.1 (correcciones del director)
- Copia previa: INFORME_TRIBUTARIO_DOCUMENTAL_v1.md.
- PPM: agregado 0,25% a 0,23% desde 1-ene-2029 (Ley 21.850 art. 8 N°1, séptimo transitorio inciso final) en tabla y calendario (verificado en l21850.txt).
- Retracto: fila actualizada con Ley 21.398 (texto del Diario Oficial descargado en fuentes/l21398_do.pdf y .txt); FUENTES.csv fila 57; fila 8 aclara que la versión BCN era anterior. El reglamento de exclusiones no se leyó.
- Mes pagado: aclarado que 6 meses es DL 825 art. 21 N°2 (rebaja de débito IVA), no regla de comisiones; ajustados informe y P5.
- Pro Pyme desde 2029: art. 20 permanente en 23% y frase 25% Pro Pyme eliminada; tasa aplicable desde AC2029 NO VERIFICADO.
