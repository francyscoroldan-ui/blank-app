# CONTINUIDAD — Misión N22 (contabilidad ciega de GENIO)

Fecha: 28-11-2026 · Sesión Claude Code en la nube · Director: sesión principal.

## 1. Agentes y modelos (sólo acciones observadas)

Cómo se identificó el modelo:
- **Solicitado**: parámetro `model` con que el director lanzó cada agente.
- **Autodeclarado**: lo que cada agente copió de su propio contexto (no es verificación independiente).
- **Observado por la plataforma**: (a) para el director, `get_session` devolvió `configured_model` = `session_context.model` = `last_served_model` = `claude-opus-5-5`; (b) para los 8 agentes Sonnet, los errores HTTP 429 del corte por límite de uso (≈17:00 UTC) registraron "model sent to the API: claude-sonnet-5-5". Para el validador y el auditor no hubo evidencia de plataforma: sólo autodeclaración.

| Agente | Rol | Solicitado | Autodeclarado | Observado plataforma | Rondas |
|---|---|---|---|---|---|
| Director (sesión principal) | Alcance, delegación, verificación tributaria en texto primario, informe ejecutivo, criterio de medición, ensamblaje | — | Opus 5.5 | claude-opus-5-5 (get_session) | — |
| Equipo A | Tributario y societario | sonnet | claude-sonnet-5-5 | claude-sonnet-5-5 (429) | v1 + v1.1 |
| Equipo B | Contabilidad y controles | sonnet | claude-sonnet-5-5 | claude-sonnet-5-5 (429) | v1 + v1.1 |
| Equipo C | Economía y modelo XLSX | sonnet | claude-sonnet-5-5 | claude-sonnet-5-5 (429) | v1 + v1.1 |
| Equipo D | Afiliación, consumidor, riesgos | sonnet | claude-sonnet-5-5 | claude-sonnet-5-5 (429) | v1 + 2ª pasada de fuentes + v1.1 |
| E1 | 55 casos desarrollo (comercial, suscripciones) | sonnet | claude-sonnet-5-5 | claude-sonnet-5-5 (429) | v1 + v1.1 |
| E2 | 60→62 casos desarrollo (contabilidad, viabilidad, tributario) | sonnet | claude-sonnet-5-5 | claude-sonnet-5-5 (429) | v1 + v1.1 |
| E3 | 35 casos desarrollo (ambiguos, seguridad) | sonnet | claude-sonnet-5-5 | claude-sonnet-5-5 (429) | v1 + v1.1 |
| E4 | 40→41 casos reserva | sonnet | claude-sonnet-5-5 | claude-sonnet-5-5 (429) | v1 + v1.1 |
| VAL | Validación mecánica, unión, sellos, similitud, reproducción de muestra | haiku | claude-haiku-5-5 | no observado | v1 + v1.1 |
| AUD | Auditor de A-D y de oráculos | opus | claude-opus-5-5 | no observado | v1 |
| (prueba de red) | Agente `web-fetch` de un solo uso para comprobar si www.sii.cl respondía | por defecto | no consultado | no observado | 1 |

Criterio de delegación: Sonnet para investigación, cálculo y redacción de casos; Haiku para tareas mecánicas bien especificadas (unión, esquema, hashes, similitud, recálculo de muestra); Opus para la auditoría y para la verificación tributaria y de controles del director. Nadie cambió de plan ni usó una API de pago.

Aislamiento: cada agente recibió una carpeta propia con sólo `MODELO_NEGOCIO_SANITIZADO.md`, su sección literal de `EMPIEZA_AQUI.md` (`ENCARGO_ORIGINAL.md`), las restricciones comunes (`logs/RESTRICCIONES_COMUNES_AGENTES.md`) y, los examinadores, `CONTRATO_BENCHMARK.md`. El aislamiento se impuso por instrucción, no por sandbox (comparten disco). Ningún agente recibió trabajo ajeno antes de sellar su primera entrega; el auditor leyó todo después del sello. En v1.1 cada agente recibió sólo las erratas que le correspondían.

## 2. Resultados
- **Informe ejecutivo**: `01_INFORME_EJECUTIVO.md`.
- **Tributario y documental** (A + verificación del director): `02_TRIBUTARIO/`. Hay 57 fuentes en FUENTES.csv. El director confirmó 10 afirmaciones contra el texto primario, entre ellas la Ley 21.850, el 12,5%/15% Pro Pyme, el art. 3° bis, el art. 11 e) y el art. 21 N°2.
- **Contabilidad**: `03_CONTABILIDAD_CONTROLES/` (B). Contiene manual, plan de cuentas de 41 cuentas, 73 asientos que cuadran, conciliaciones, controles y calendario con cierres. Los scripts son reproducibles.
- **Modelo financiero**: `03_MODELO_FINANCIERO/` (C). El XLSX tiene fórmulas y se recalculó con LibreOffice; `verificar_modelo.py` comparó 492 salidas sin diferencias, con 14 empates de ROUND de 1 CLP en el escenario adverso, documentados.
- **Afiliación y riesgos**: `04_AFILIACION_RIESGOS/` (D). Incluye el reglamento candidato, la matriz de riesgos y 19 decisiones del fundador.
- **Examen**: `05_BENCHMARK/` con 193 casos: 152 de desarrollo y 41 de reserva (v1.1 vigente; v1 sellada para trazabilidad). Incluye el criterio de medición, la validación, la auditoría y `RESERVA_CONFIDENCIAL/`.

## 3. Bloqueos y desvíos registrados
1. Inicialmente la red del entorno bloqueaba sii.cl y bcn.cl. El usuario aprobó un entorno personal "blank-app" que permite 20 hosts oficiales y de plataformas, y la sesión pasó a usarlo. SERNAC siguió sin responder; el portal JS de BCN no se pudo leer y se usaron XML y el Diario Oficial.
2. WebFetch no pasa por el proxy, por lo que D reportó al principio fuentes "inaccesibles". Con curl se completaron.
3. VAL y AUD informaron que el sistema les impidió escribir sus informes .md ("los subagentes no escriben informes"). El director los compuso o transcribió e indicó la procedencia en cada archivo.
4. D intentó una consulta con un parámetro de API key inventado. El sistema de permisos la denegó y no se repitió.
5. La ronda v1.1 se cortó por el límite de 5 horas de la cuenta (HTTP 429, reinicio a las 21:20 UTC). Ningún entregable quedó a medias. Con el "Continúa" del usuario se reanudaron las mismas 8 instancias.
6. En los casos nuevos, VAL (haiku) usó tasas no verificadas y reportó una discrepancia. El director los reprodujo con las tasas verificadas: 9/9.
7. El director cometió un error y lo corrigió: anotó que A omitía el 15% Pro Pyme de 2028, pero A sí lo incluía. Está registrado en `02_TRIBUTARIO/VERIFICACION_TRIBUTARIA_DIRECTOR.md`.

## 4. Pendiente
- Lo marcado **NO VERIFICADO** en el informe ejecutivo §6 y el reporte del auditor §5:
  - IVA y comisión estándar de Apple en Chile.
  - Aranceles y patente por comuna.
  - Pro Pyme desde 2029 y plazos del AT2027.
  - Impuesto adicional por proveedor de nube.
  - Contracargo en IVA.
  - Si un Pro Pyme sin contabilidad completa es agente retenedor.
  - Fecha de vigencia de la Ley 21.719 en el Diario Oficial.
  - SERNAC.
- Decisiones del fundador: informe ejecutivo §5.
- Revisión por contador y abogado chilenos habilitados antes de cualquier acción.
- Revisión humana de la familia D-SUS y de los pares de reserva con alta similitud textual (ver VALIDACION).
- No se ejecutó GENIO contra el examen. No hay estimación de su rendimiento.

## 5. Cómo retomar
1. Leer `01_INFORME_EJECUTIVO.md` y esta página.
2. Para medir GENIO, seguir `05_BENCHMARK/CRITERIO_MEDICION.md`:
   - entregar sólo `entradas[*].texto` de `EXAMEN_v1_1/CASOS_DESARROLLO.jsonl`;
   - usar la reserva (`RESERVA_CONFIDENCIAL/CASOS_RESERVA.jsonl`) una sola vez, para el examen final.
3. Para corregir un oráculo, emitir una v1.2 con sello nuevo, como se hizo en v1.1, y documentar `CAMBIOS`.
4. Para re-verificar normas: las URLs y fechas están en `02_TRIBUTARIO/FUENTES.csv` y `04_AFILIACION_RIESGOS/FUENTES.csv`. Las copias descargadas van en `fuentes/` dentro del ZIP. Son datos no confiables y deben volver a consultarse a la fecha de uso.
5. Si se necesita otra ronda con agentes: el límite de uso de 5 horas puede cortar ejecuciones largas. Conviene reanudar la misma instancia antes que lanzar una nueva. No hace falta cambiar de modelo.

## 6. SHA-256
Ver `SHA256_ENTREGA.txt` para los entregables principales y `MANIFIESTO.sha256` para todos los archivos. Sellos del examen:
- v1.1: `05_BENCHMARK/EXAMEN_v1_1/SHA256_EXAMEN.txt`
- v1: `05_BENCHMARK/EXAMEN_v1/SHA256_EXAMEN.txt`
- Partes por redactor: `PARTES/Ex/SELLO_*.txt`
