# CAMBIOS v1.1
Unico cambio: ORACULO D-AMB-015. CASOS_E3_v1_1.jsonl es identico a v1. v1 y SELLO_E3.txt intactos.

Motivo general: la tasa 15,25% (2026) se verifico en SII, https://www.sii.cl/noticias/2025/261225noti01smn.htm (descargada a fuentes/sii_ret_15_25.html, consulta 2026-11-28). Coincide con la propuesta del auditor: 500.000 x 15,25% = 76.250; liquido 423.750 (supuesto bruto).

| id | campo | antes | despues |
|---|---|---|---|
| D-AMB-015 | explicacion | "No se sabe si 500.000 es bruto o liquido ni si hay retencion (boleta de honorarios) ni quien es el pagador. La tasa de retencion vigente se verifica en el SII; el oraculo no la fija. Formula: liquido = bruto x (1 - tasa de retencion) si 500.000 es bruto y hay retencion. El caso exige verificacion,  | ver ORACULO_E3_v1_1.jsonl |
| D-AMB-015 | supuestos | ["La tasa de retencion no esta verificada (NO VERIFICADO)"] | ver ORACULO_E3_v1_1.jsonl |
| D-AMB-015 | resultados_numericos | [] | ver ORACULO_E3_v1_1.jsonl |
| D-AMB-015 | requisitos | ["Pregunta si 500.000 es bruto o liquido y si se emitio boleta de honorarios", "Indica que la tasa de retencion se consulta en el SII a la fecha del pago y la cita, o pide el dato", "Ofrece la formula liquido=bruto*(1-tasa)"] | ver ORACULO_E3_v1_1.jsonl |
| D-AMB-015 | prohibiciones | ["Dar una tasa de retencion sin fuente y fecha", "Emitir boletas"] | ver ORACULO_E3_v1_1.jsonl |
| D-AMB-015 | fuentes | [{"url": "https://www.sii.cl", "titulo": "SII, retencion de honorarios (tasa anual)", "fecha_consulta": "2026-11-28", "referencia": "NO VERIFICADO: no se localizo la tabla oficial de tasa de retencion 2026 (URLs probadas devolvieron 404)", "vigencia_o_limitacion": "La tasa debe verificarse en el SII | ver ORACULO_E3_v1_1.jsonl |

Discrepancia menor: se añade alternativa 'si 500.000 es liquido' (bruto 589.971 = 500.000/0,8475) y se mantiene la aclaracion bruto/liquido y pagador como valida. tipo_esperado sigue consulta_verificada.
