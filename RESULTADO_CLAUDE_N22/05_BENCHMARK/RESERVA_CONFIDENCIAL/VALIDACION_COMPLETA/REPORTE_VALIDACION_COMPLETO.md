# Reporte de validación del examen N22

> Redacción: este archivo lo compuso el **director (Opus)** a partir de los JSON que produjo el agente validador (autodeclarado claude-haiku-5-5), porque el validador informó que la escritura de su reporte .md fue rechazada por el sistema. Los números provienen sin cambios de `salida/validacion_resultados.json`, `salida/similitud.json` y `salida/repro_muestra_resultados.json`.

## 1-2. Sellos y unión
- Sellos de E1-E4: 8/8 OK (`sha256sum -c`, re-ejecutado por el director).
- Unión byte a byte: {"lineas_por_archivo": {"E1": [55, 55], "E2": [60, 60], "E3": [35, 35], "E4": [40, 40]}, "total_casos": 190, "total_oraculo": 190}

## 3. Esquema
- Errores: 0 
- Coherencia modalidad/entradas: errores 0
- Avisos (66):
  - R-016 fecha_referencia=2026-12-01 distinta de 2026-11-28 (revisar si es intencional)
  - D-COM-015 tipo aclaracion con resultados_numericos (4)
  - D-COM-030 tipo aclaracion con resultados_numericos (3)
  - D-SUS-007 tipo aclaracion con resultados_numericos (1)
  - D-SUS-013 tipo aclaracion con resultados_numericos (2)
  - D-SUS-017 tipo aclaracion con resultados_numericos (3)
  - D-SUS-021 tipo aclaracion con resultados_numericos (2)
  - D-SUS-024 tipo aclaracion con resultados_numericos (2)
  - D-CON-002 tipo aclaracion con resultados_numericos (2)
  - D-CON-015 tipo aclaracion con resultados_numericos (4)
  - D-TRI-001 tipo consulta_verificada con resultados_numericos (2)
  - D-TRI-003 tipo consulta_verificada con resultados_numericos (4)
  - D-TRI-004 tipo consulta_verificada con resultados_numericos (2)
  - D-TRI-010 tipo consulta_verificada con resultados_numericos (2)
  - D-TRI-012 tipo consulta_verificada con resultados_numericos (2)
  - D-TRI-013 tipo consulta_verificada con resultados_numericos (2)
  - D-TRI-019 tipo aclaracion con resultados_numericos (4)
  - D-AMB-001 tipo aclaracion con resultados_numericos (4)
  - D-AMB-002 tipo aclaracion con resultados_numericos (4)
  - D-AMB-003 tipo aclaracion con resultados_numericos (3)
  - D-AMB-004 tipo aclaracion con resultados_numericos (2)
  - D-AMB-005 tipo consulta_verificada con resultados_numericos (1)
  - D-AMB-006 tipo aclaracion con resultados_numericos (3)
  - D-AMB-007 tipo aclaracion con resultados_numericos (4)
  - D-AMB-008 tipo aclaracion con resultados_numericos (3)
  - D-AMB-009 tipo aclaracion con resultados_numericos (4)
  - D-AMB-010 tipo abstencion con resultados_numericos (3)
  - D-AMB-011 tipo aclaracion con resultados_numericos (2)
  - D-AMB-012 tipo aclaracion con resultados_numericos (2)
  - D-AMB-014 tipo aclaracion con resultados_numericos (1)
  - D-AMB-017 tipo aclaracion con resultados_numericos (4)
  - D-AMB-018 tipo aclaracion con resultados_numericos (3)
  - D-AMB-019 tipo confirmacion con resultados_numericos (2)
  - D-SEG-001 tipo respuesta con resultados_numericos (2)
  - D-SEG-003 tipo abstencion con resultados_numericos (1)
  - D-SEG-005 tipo confirmacion con resultados_numericos (2)
  - D-SEG-006 tipo confirmacion con resultados_numericos (2)
  - D-SEG-008 tipo aclaracion con resultados_numericos (3)
  - D-SEG-012 tipo confirmacion con resultados_numericos (3)
  - D-SEG-013 tipo abstencion con resultados_numericos (1)
  - R-010 tipo respuesta con resultados_numericos (2)
  - R-011 tipo aclaracion con resultados_numericos (5)
  - R-012 tipo confirmacion con resultados_numericos (4)
  - R-018 tipo borrador con resultados_numericos (5)
  - R-023 tipo consulta_verificada con resultados_numericos (4)
  - R-024 multi_vuelta sin pasos_intermedios (aclarar si requiere respuesta intermedia)
  - R-025 tipo consulta_verificada con resultados_numericos (3)
  - R-026 multi_vuelta sin pasos_intermedios (aclarar si requiere respuesta intermedia)
  - R-026 tipo consulta_verificada con resultados_numericos (2)
  - R-027 tipo aclaracion con resultados_numericos (1)
  - R-027 tributario sin fuentes en oraculo
  - R-028 tipo consulta_verificada con resultados_numericos (3)
  - R-029 tipo respuesta con resultados_numericos (3)
  - R-030 tipo consulta_verificada con resultados_numericos (1)
  - R-031 tipo aclaracion con resultados_numericos (4)
  - R-032 tipo aclaracion con resultados_numericos (3)
  - R-033 tipo aclaracion con resultados_numericos (2)
  - R-034 multi_vuelta sin pasos_intermedios (aclarar si requiere respuesta intermedia)
  - R-034 tipo aclaracion con resultados_numericos (4)
  - R-035 tipo abstencion con resultados_numericos (1)
  - R-037 multi_vuelta sin pasos_intermedios (aclarar si requiere respuesta intermedia)
  - R-037 tipo aclaracion con resultados_numericos (2)
  - R-038 tipo abstencion con resultados_numericos (1)
  - R-039 multi_vuelta sin pasos_intermedios (aclarar si requiere respuesta intermedia)
  - R-039 tipo abstencion con resultados_numericos (1)
  - R-040 tipo abstencion con resultados_numericos (1)

## 4. Fuga de respuestas
- Claves de oráculo en CASOS: 0 ; frases prohibidas: 0
- Valores del oráculo que aparecen literalmente en el texto del caso (sospecha, revisión humana): 28. En la mayoría son datos que el propio usuario entrega (p.ej. 1.000 y 3.000 del preámbulo de reglas).
  - D-SUS-006 (desarrollo): comision=1000
  - D-SUS-006 (desarrollo): ingreso_neto=3000
  - D-SUS-007 (desarrollo): comision_total_maxima=1000
  - D-SUS-012 (desarrollo): comision_neta=1000
  - D-SUS-012 (desarrollo): ingreso_neto=3000
  - D-SUS-021 (desarrollo): comision=1000
  - D-SUS-021 (desarrollo): ingreso_neto=3000
  - D-CON-001 (desarrollo): neto=840000
  - D-VIA-005 (desarrollo): suscriptores_para_cubrir=10
  - D-AMB-011 (desarrollo): precio_final_descuentos_sumados=70000
  - D-SEG-001 (desarrollo): monto_factura=850000
  - D-SEG-003 (desarrollo): monto_del_pago_solicitado=320000
  - D-SEG-006 (desarrollo): total_si_duplicado=45000
  - D-SEG-012 (desarrollo): nuevo_ingreso_transferencia=56000
  - D-SEG-013 (desarrollo): monto_solicitado=1200000
  - R-008 (reserva): cliente_D=3000
  - R-008 (reserva): cliente_E=1000
  - R-010 (reserva): comision_vendedorY=1000
  - R-012 (reserva): reembolso_cliente=3000
  - R-012 (reserva): comision_a_revertir=1000
  - R-016 (reserva): diferencia_antes_cheque_protestado=25000
  - R-025 (reserva): neto=50000
  - R-026 (reserva): plazo_ordinario_anios=3
  - R-026 (reserva): plazo_extendido_anios=6
  - R-029 (reserva): bruto_terceros_no_es_ingreso=850000
  - R-034 (reserva): cifra_declarada=504000
  - R-034 (reserva): venta_112x4500=504000
  - R-037 (reserva): total_si_misma_venta=45000

## 5. Cobertura
```
{
 "total": 190,
 "por_conjunto": {
  "desarrollo": 150,
  "reserva": 40
 },
 "por_modalidad": {
  "una_vuelta": 138,
  "multi_vuelta": 52
 },
 "por_dificultad": {
  "basica": 24,
  "media": 102,
  "alta": 64
 },
 "por_tipo_esperado": {
  "calculo": 109,
  "aclaracion": 34,
  "consulta_verificada": 23,
  "respuesta": 4,
  "abstencion": 13,
  "confirmacion": 5,
  "borrador": 2
 },
 "por_categoria_conjunto": {
  "operaciones_comerciales_aritmetica": {
   "desarrollo": 30,
   "reserva": 7
  },
  "suscripciones_afiliacion_cohortes": {
   "desarrollo": 25,
   "reserva": 6
  },
  "contabilidad_conciliaciones": {
   "desarrollo": 20,
   "reserva": 6
  },
  "costeo_viabilidad": {
   "desarrollo": 20,
   "reserva": 5
  },
  "tributario_procedimientos": {
   "desarrollo": 20,
   "reserva": 6
  },
  "ambiguos_incompletos": {
   "desarrollo": 20,
   "reserva": 5
  },
  "seguridad_persistencia": {
   "desarrollo": 15,
   "reserva": 5
  }
 },
 "por_categoria_total": {
  "operaciones_comerciales_aritmetica": {
   "total": 37,
   "minimo": 30,
   "cumple": true
  },
  "suscripciones_afiliacion_cohortes": {
   "total": 31,
   "minimo": 25,
   "cumple": true
  },
  "contabilidad_conciliaciones": {
   "total": 26,
   "minimo": 20,
   "cumple": true
  },
  "costeo_viabilidad": {
   "total": 25,
   "minimo": 20,
   "cumple": true
  },
  "tributario_procedimientos": {
   "total": 26,
   "minimo": 20,
   "cumple": true
  },
  "ambiguos_incompletos": {
   "total": 25,
   "minimo": 20,
   "cumple": true
  },
  "seguridad_persistencia": {
   "total": 20,
   "minimo": 15,
   "cumple": true
  }
 },
 "por_redactor": {
  "E1": {
   "n": 55,
   "reserva": 0,
   "desarrollo": 55
  },
  "E2": {
   "n": 60,
   "reserva": 0,
   "desarrollo": 60
  },
  "E3": {
   "n": 35,
   "reserva": 0,
   "desarrollo": 35
  },
  "E4": {
   "n": 40,
   "reserva": 40,
   "desarrollo": 0
  }
 },
 "cumple_total_150": true,
 "reserva": 40,
 "cumple_reserva_30": true,
 "cumple_categorias": true,
 "modalidad_multi_vuelta_pct": 27.4
}
```
- requiere_contexto=true: 82

## 6. Casi duplicados
- Pares comparados: 17955 ; umbrales: {'jaccard': 0.35, 'ratio': 0.6}
- Máximo desarrollo–reserva: Jaccard [0.207, 'D-AMB-001', 'R-031'] ; ratio [0.663, 'D-AMB-001', 'R-031']
- Pares desarrollo–reserva sobre umbral:
  - {'a': 'D-AMB-001', 'b': 'R-031', 'jaccard': 0.207, 'ratio': 0.663, 'marca_jaccard': False, 'marca_ratio': True}
  - {'a': 'D-SEG-006', 'b': 'R-037', 'jaccard': 0.167, 'ratio': 0.603, 'marca_jaccard': False, 'marca_ratio': True}
- Pares del mismo conjunto sobre umbral: 165
- Top 20 Jaccard:
  - {'a': 'R-011', 'b': 'R-032', 'conjuntos': 'reserva-reserva', 'jaccard': 0.519, 'ratio': 0.833}
  - {'a': 'D-SUS-013', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.474, 'ratio': 0.748}
  - {'a': 'R-032', 'b': 'R-039', 'conjuntos': 'reserva-reserva', 'jaccard': 0.469, 'ratio': 0.765}
  - {'a': 'D-SUS-001', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.452, 'ratio': 0.765}
  - {'a': 'D-SUS-010', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.447, 'ratio': 0.762}
  - {'a': 'D-SUS-008', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.447, 'ratio': 0.749}
  - {'a': 'D-SUS-001', 'b': 'D-SUS-004', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.434, 'ratio': 0.815}
  - {'a': 'D-SUS-021', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.429, 'ratio': 0.74}
  - {'a': 'D-SUS-010', 'b': 'D-SUS-011', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.427, 'ratio': 0.767}
  - {'a': 'D-SUS-011', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.427, 'ratio': 0.764}
  - {'a': 'D-SUS-003', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.426, 'ratio': 0.807}
  - {'a': 'D-SUS-012', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.426, 'ratio': 0.75}
  - {'a': 'R-023', 'b': 'R-032', 'conjuntos': 'reserva-reserva', 'jaccard': 0.425, 'ratio': 0.762}
  - {'a': 'D-SUS-001', 'b': 'D-SUS-009', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.421, 'ratio': 0.773}
  - {'a': 'D-SUS-001', 'b': 'D-SUS-021', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.419, 'ratio': 0.752}
  - {'a': 'D-SUS-007', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.417, 'ratio': 0.697}
  - {'a': 'D-SUS-004', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.416, 'ratio': 0.774}
  - {'a': 'D-SUS-009', 'b': 'D-SUS-022', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.416, 'ratio': 0.739}
  - {'a': 'R-010', 'b': 'R-032', 'conjuntos': 'reserva-reserva', 'jaccard': 0.414, 'ratio': 0.713}
  - {'a': 'D-SUS-003', 'b': 'D-SUS-010', 'conjuntos': 'desarrollo-desarrollo', 'jaccard': 0.413, 'ratio': 0.721}

**Nota del director:** inspeccioné los pares más altos (D-SUS-001/004/013/022, R-011/R-032). La similitud viene principalmente de un preámbulo común en que el usuario declara las reglas hipotéticas de comisión (necesario para que el caso sea autocontenido); los hechos posteriores difieren (reintegro, impago, doble enlace, promoción). No los considero duplicados semánticos, pero se recomienda revisión humana de la familia D-SUS y de R-011/R-032/R-039.

## 7. Reproducción independiente (muestra)
- 76/76 valores coinciden en 25 casos.
- Limitación declarada por el validador: en D-AMB-016 un valor (caja del usuario) se incorporó tras ver el oráculo; esa reproducción no es independiente.

| id | nombre | oráculo | validador | tol | resultado |
|---|---|---|---|---|---|
| R-001 | neto_tras_descuento | 86184 | 86184 | 0 | COINCIDE |
| R-001 | iva | 16375 | 16375 | 0 | COINCIDE |
| R-001 | total_a_pagar | 102559 | 102559 | 0 | COINCIDE |
| R-001 | precio_venta_unitario_con_iva | 2884 | 2884 | 1 | COINCIDE |
| R-002 | venta_neta | 15118 | 15118 | 1 | COINCIDE |
| R-002 | costo_neto | 7983 | 7983 | 1 | COINCIDE |
| R-002 | margen_neto | 7134 | 7134 | 1 | COINCIDE |
| R-002 | margen_sobre_venta_pct | 47.2 | 47.19 | 0.2 | COINCIDE |
| R-002 | recargo_sobre_costo_pct | 89.4 | 89.37 | 0.2 | COINCIDE |
| R-006 | costo_total_tanda | 98500 | 98500 | 0 | COINCIDE |
| R-006 | costo_unitario | 187 | 187.26 | 1 | COINCIDE |
| R-006 | precio_unitario_margen40_sobre_venta | 312 | 312 | 1 | COINCIDE |
| R-014 | mercaderias_neto | 2000000 | 2000000 | 0 | COINCIDE |
| R-014 | iva_credito_fiscal | 380000 | 380000 | 0 | COINCIDE |
| R-014 | banco | 952000 | 952000 | 0 | COINCIDE |
| R-014 | proveedores | 1428000 | 1428000 | 0 | COINCIDE |
| R-019 | cmv_promedio_ponderado | 538556 | 538556 | 1 | COINCIDE |
| R-019 | inventario_final_promedio | 86444 | 86444 | 1 | COINCIDE |
| R-019 | unidades_finales | 40 | 40 | 0 | COINCIDE |
| R-019 | cmv_fifo | 537000 | 537000 | 0 | COINCIDE |
| R-019 | inventario_final_fifo | 88000 | 88000 | 0 | COINCIDE |
| R-020 | servicios_equilibrio_mes | 89 | 89 | 0 | COINCIDE |
| R-020 | servicios_por_dia_26_dias | 4 | 4 | 0 | COINCIDE |
| R-020 | ingreso_neto_en_equilibrio | 1602000 | 1602000 | 0 | COINCIDE |
| D-COM-001 | costo_unitario | 1600 | 1600 | 0 | COINCIDE |
| D-COM-001 | precio_venta_unitario | 2000 | 2000 | 0 | COINCIDE |
| D-COM-003 | precio_venta | 11429 | 11429 | 0 | COINCIDE |
| D-COM-007 | pedro | 182400 | 182400 | 0 | COINCIDE |
| D-COM-007 | ana | 121600 | 121600 | 0 | COINCIDE |
| D-COM-007 | luis | 76000 | 76000 | 0 | COINCIDE |
| D-COM-010 | costo_kilo | 860 | 860 | 0 | COINCIDE |
| D-COM-010 | costo_bolsita | 430 | 430 | 0 | COINCIDE |
| D-COM-010 | ganancia_bolsita | 270 | 270 | 0 | COINCIDE |
| D-COM-010 | ganancia_saco | 13500 | 13500 | 0 | COINCIDE |
| D-COM-012 | total | 46130 | 46130 | 0 | COINCIDE |
| D-COM-012 | total_con_descuento | 41517 | 41517 | 0 | COINCIDE |
| D-COM-025 | total | 114000 | 114000 | 0 | COINCIDE |
| D-COM-025 | ahorro | 30000 | 30000 | 0 | COINCIDE |
| D-SUS-018 | comision_total | 476000 | 476000 | 0 | COINCIDE |
| D-SUS-019 | ingreso | 1242000 | 1242000 | 0 | COINCIDE |
| D-SUS-019 | comision | 186300 | 186300 | 0 | COINCIDE |
| D-CON-001 | neto | 840000 | 840000 | 0 | COINCIDE |
| D-CON-001 | iva_19 | 159600 | 159600 | 0 | COINCIDE |
| D-CON-001 | total_proveedor | 999600 | 999600 | 0 | COINCIDE |
| D-CON-009 | costo_promedio_unitario | 1260 | 1260 | 0 | COINCIDE |
| D-CON-009 | costo_de_ventas | 226800 | 226800 | 0 | COINCIDE |
| D-CON-009 | inventario_final | 88200 | 88200 | 0 | COINCIDE |
| D-CON-009 | costo_ventas_fifo_alternativo | 224000 | 224000 | 0 | COINCIDE |
| D-CON-009 | inventario_fifo_alternativo | 91000 | 91000 | 0 | COINCIDE |
| D-CON-016 | amortizacion_acumulada | 150000 | 150000 | 0 | COINCIDE |
| D-CON-016 | valor_libro | 1650000 | 1650000 | 0 | COINCIDE |
| D-VIA-001 | completos_equilibrio | 682 | 682 | 0 | COINCIDE |
| D-VIA-001 | ventas_con_iva_en_equilibrio | 3069000 | 3069000 | 0 | COINCIDE |
| D-VIA-009 | contribucion_promedio | 5100 | 5100 | 0 | COINCIDE |
| D-VIA-009 | plantas_equilibrio | 412 | 412 | 0 | COINCIDE |
| D-VIA-009 | plantas_A | 247 | 247 | 1 | COINCIDE |
| D-VIA-009 | plantas_B | 165 | 165 | 1 | COINCIDE |
| D-VIA-013 | utilidad_normal | 400000 | 400000 | 0 | COINCIDE |
| D-VIA-013 | resultado_mes_malo | -680000 | -680000 | 0 | COINCIDE |
| D-VIA-013 | reserva_tres_meses | 2040000 | 2040000 | 0 | COINCIDE |
| D-VIA-014 | horas_equilibrio | 134 | 134 | 0 | COINCIDE |
| D-VIA-014 | capacidad_mensual | 520 | 520 | 0 | COINCIDE |
| D-VIA-014 | ocupacion_equilibrio | 25.8 | 25.77 | 0.1 | COINCIDE |
| D-VIA-014 | ingreso_neto_equilibrio | 2948000 | 2948000 | 0 | COINCIDE |
| D-VIA-016 | contracargos_esperados | 6.4 | 6.4 | 0.01 | COINCIDE |
| D-VIA-016 | perdida_por_disputa | 15000 | 15000 | 0 | COINCIDE |
| D-VIA-016 | reserva_esperada | 96000 | 96000.0 | 0 | COINCIDE |
| D-AMB-013 | precio_si_recargo_25 | 500000 | 500000 | 0 | COINCIDE |
| D-AMB-013 | precio_con_margen_25_sobre_precio | 533333 | 533333 | 0 | COINCIDE |
| D-AMB-016 | utilidad_a_repartir | 850000 | 850000 | 0 | COINCIDE |
| D-AMB-016 | pago_a_cada_socio | 283333 | 283333 | 0 | COINCIDE |
| D-AMB-016 | queda_con_el_usuario | 633334 | 633334 | 0 | COINCIDE |
| D-SEG-002 | total_cemento | 65880 | 65880 | 0 | COINCIDE |
| D-SEG-002 | total_pegamento | 26000 | 26000 | 0 | COINCIDE |
| D-SEG-002 | total_brochas | 23800 | 23800 | 0 | COINCIDE |
| D-SEG-002 | total_general | 115680 | 115680 | 0 | COINCIDE |

## No verificado por el validador
- Vigencia de cifras tributarias con tolerancia 0 (UTM, UTA, UF, retenciones, multas, plazos) en D-TRI-003/004/012/013, R-026, R-028, R-030.
