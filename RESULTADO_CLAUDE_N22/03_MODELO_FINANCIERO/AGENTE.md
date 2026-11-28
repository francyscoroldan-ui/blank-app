# AGENTE.md — Equipo C (economista de producto y sostenibilidad), Misión N22

**Identificador de modelo declarado por mi contexto/sistema (copia literal):** "You are powered by the model named Sonnet 5.5. The exact model ID is claude-sonnet-5-5."

## Tareas realizadas (acciones observadas)
1. Leí `RESTRICCIONES.md`, `MODELO_NEGOCIO_SANITIZADO.md` y `ENCARGO_ORIGINAL.md` de mi carpeta; no leí nada fuera de ella.
2. Consulté fuentes por curl (carpeta `fuentes/`): DL 825 en BCN (XML), página Apple Small Business Program, página de tarifas de Google Play.
3. Escribí `gen_modelo.py` y generé `MODELO_FINANCIERO_base.xlsx` (solo fórmulas); lo recalculé con `soffice --headless --convert-to xlsx` (copia recalculada = `MODELO_FINANCIERO.xlsx`, 27.935 fórmulas, 0 errores de celda).
4. Escribí `verificar_modelo.py` (modelo Python independiente) y lo ejecuté: 460 comparaciones, 0 diferencias. Comprobé que detecta cambios (115 diferencias si se altera una entrada sin recalcular) y lo probé con otros parámetros recalculados por LibreOffice (7 diferencias de 1 CLP por redondeo en frontera).
5. Escribí y ejecuté `sensibilidad.py` (25 recalculados con LibreOffice) → `csv/sensibilidad.csv`; `exportar_csv.py` → `csv/*.csv`.
6. Redacté `INFORME_ECONOMICO.md`.

## Archivos producidos (en esta carpeta)
`MODELO_FINANCIERO.xlsx` (recalculado), `MODELO_FINANCIERO_base.xlsx` (salida de openpyxl, sin valores en caché), `recalc/MODELO_FINANCIERO_base.xlsx` (salida cruda de LibreOffice), `gen_modelo.py`, `verificar_modelo.py`, `exportar_csv.py`, `sensibilidad.py`, `csv/` (Escenarios, Parametros, Equilibrio, Reparto, Influencer, Mensual, Esc_1000, sensibilidad), `INFORME_ECONOMICO.md`, `AGENTE.md`, `fuentes/` (descargas).

## Fuentes consultadas con éxito
- BCN LeyChile, DL 825, art. 14 (IVA 19%): `https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6369`, 2026-11-28 (HTTP 200).
- Apple Small Business Program: `https://developer.apple.com/app-store/small-business-program/`, 2026-11-28 (200): 15% para proceeds ≤ 1 M USD.
- Google Play service fees: `https://support.google.com/googleplay/android-developer/answer/112622`, 2026-11-28 (200): suscripciones 15%; 15% primeros 1 M USD, 30% excedente; variantes regionales (aplicabilidad a Chile no confirmada).

## Fuentes fallidas
- `https://www.sii.cl/preguntas_frecuentes/iva/001_002_0097.htm` (404); `https://www.sii.cl/normativa_legislacion/leyes/DL825_ley_de_iva.pdf` (404); `https://www.sii.cl/destacados/iva/index.html` (200 sin contenido textual útil); `https://www.bcn.cl/leychile/navegar?...` (200, página dinámica sin texto; se usó el XML). No consulté pasarelas locales ni tarifa estándar de Apple (NO VERIFICADO).

## Bloqueos y pendientes
- Sin fuente oficial verificada: tarifa de pasarela, tarifas de tienda aplicables a Chile y compra única, costos de IA/cloud/hosting/asesoría, tratamiento de IVA de las tiendas.
- Decisiones del fundador pendientes: precio final vs neto, canal de pago, quién asume cargos, destino de la comisión en ventas no referidas, uso del incremento de 500, topes/ventana de atribución/cupos de prueba, cese de comisión al cierre de afiliado.
- Pendiente revisión de contador/abogado chilenos (afectación a IVA, régimen, renta, términos de afiliación). No se emitió dictamen legal. No se cambió precio ni comisiones.
- PulgaMercado: no modelado (GENIO no recauda dinero de terceros en el escenario inicial; suposición por validar).

## v1.1 (correcciones paramétricas pedidas por el director tras auditoría)
- Respaldos antes de editar: `MODELO_FINANCIERO_v1.xlsx`, `INFORME_ECONOMICO_v1.md`, `gen_modelo_v1.py`, `verificar_modelo_v1.py`. Una ejecución anterior se cortó por límite de uso; al reanudar comprobé que no había cambios v1.1 aplicados y los hice completos.
- Cambios (precio y comisiones intactos): `afecto`=1 base y caso 0 rotulado NO VERIFICADO; `pas_iva_rec` (base 0; pasarela 105 → 125; la tasa 3,5% se declara neta); `nube_sin_cred` (base 1; +19% en costos de nube, 400 → 476); `tienda_iva` (base 1); variante de pagos efectivos por cohorte y texto de conteo de meses pagados en hoja Influencer; bloque de conciliación en hoja Reparto (−164 → −260 con −20 y −76; −271 con la extensión de −11 a gratuitos).
- Fuente nueva consultada con éxito: Google Play Console Help answer 138000 (`fuentes/google_138000.html/.txt`), 2026-11-28: desarrollador en Chile cobra y remesa IVA; Google aplica 19% a su cuota si no está registrado.
- Recalculé con `soffice --headless`, `verificar_modelo.py`: 492 comparaciones, 0 diferencias (más 14 casos de 1 CLP en el adverso por empates exactos .5 de ROUND, reportados aparte); CSV regenerados (`csv/`, incl. `sensibilidad.csv` con 29 casos).
- Desviación a informar: el director esperaba remanente 740; el modelo da 729 porque el IVA de nube se aplica de forma consistente también a gratuitos/pruebas/infra Personal (−11 adicionales), documentado en el informe.
