import csv
F="2026-11-28"
ok="consultada_ok"; no="no_accesible"
R=[
# 1
("https://www.bcn.cl/leychile/navegar?idNorma=6369","DL 825 Ley sobre Impuesto a las Ventas y Servicios (texto consolidado XML BCN)",F,"arts. 2, 3, 3 bis, 5, 8 letra n), 9 letra e), 11 letra e), 12 E N°8, 14, 15, 20-27 bis, 35 A-I, 52-54, 57, 59, 64, 69","Version consolidada BCN fechaVersion 2026-02-05; texto descargado por obtxml. Puede haber modificaciones posteriores no reflejadas.",ok),
# 2
("https://www.bcn.cl/leychile/navegar?idNorma=6368","DL 824 Ley sobre Impuesto a la Renta (texto consolidado XML BCN)",F,"arts. 14 D N°1,3,5,7,8; 20; 31 N°3 y N°9; 42 N°2; 74 N°2; 84","Version consolidada BCN 2026-10-17 (incorpora tasas posteriores a Ley 21.850). Tasa permanente art. 20 (25% Pro Pyme / 27% general) fue modificada por Ley 21.850 con calendario transitorio.",ok),
# 3
("https://www.bcn.cl/leychile/navegar?idNorma=6374","DL 830 Codigo Tributario (texto consolidado XML BCN)",F,"arts. 17, 68, 89, 126","Version 2026-10-17.",ok),
# 4
("https://www.bcn.cl/leychile/navegar?idNorma=1229250","Ley 21.850 Para la reconstruccion nacional y el desarrollo economico y social",F,"art. 8 (modificaciones LIR), arts. transitorios quinto, sexto y septimo (calendario de tasas 27% / 25,5% / 24% / 23%), noveno (vigencias), art. 9, art. 31 (DL 3063 patentes)","Publicada DO 2026-10-17 segun BCN version 2026-10-17. Tasa Pro Pyme 12,5% (Ley 21.755) queda 'sin perjuicio' segun sexto transitorio; tasa Pro Pyme posterior a 2028 no fijada de forma explicita en lo leido: NO VERIFICADO.",ok),
# 5
("https://www.bcn.cl/leychile/navegar?idNorma=1048718","Ley 20.659 Simplifica el regimen de constitucion, modificacion y disolucion de sociedades comerciales (Registro de Empresas y Sociedades)",F,"arts. 2, 11 y siguientes (Registro unico, publico y gratuito; firma electronica avanzada)","Version descargada 2021-08-25; no se verifico si existe version posterior.",ok),
# 6
("https://www.bcn.cl/leychile/navegar?idNorma=207588","Ley 19.857 Empresas Individuales de Responsabilidad Limitada",F,"arts. 1, 2, 3, 8, 12","Version descargada 2014-01-09.",ok),
# 7
("https://www.bcn.cl/leychile/navegar?idNorma=1974","Codigo de Comercio (sociedades por acciones, arts. 424 y siguientes)",F,"arts. 424-426 (constitucion, estatuto, extracto, inscripcion y publicacion)","Version descargada 2023-09-23; arts. de SpA leidos parcialmente (424-427).",ok),
# 8
("https://www.bcn.cl/leychile/navegar?idNorma=61438","Ley 19.496 Proteccion de los derechos de los consumidores",F,"arts. 3 bis letra b) (retracto 10 dias contratos por medios electronicos), 12 A, 30 (precio total con impuestos)","Version descargada 2021-04-20; puede existir version posterior (NO VERIFICADO).",ok),
# 9
("https://www.bcn.cl/leychile/navegar?idNorma=18967","DL 3.063 Rentas Municipales (texto refundido Decreto 2.385/1996)",F,"arts. 23, 24, 25, 26 (patente, tasa 2,5 a 5 por mil del capital propio, minimo 1 UTM, microempresa familiar)","Version consolidada 2026-10-17. Tasa efectiva en cada comuna la fija el municipio: NO VERIFICADO.",ok),
# 10
("https://www.bcn.cl/leychile/navegar?idNorma=207436","Codigo del Trabajo (DFL 1)",F,"arts. 7, 8, 9","Version 2026-07-23. Gratificacion, jornada y cotizaciones no leidos en detalle.",ok),
# 11
("https://www.bcn.cl/leychile/navegar?idNorma=1049693","Decreto 45/2013 Reglamento de la Ley 20.659",F,"consulta general","Version descargada 2019-03-19; no se leyo el detalle de aranceles.",ok),
# 12
("https://www.sii.cl/normativa_legislacion/circulares/2020/circu42.pdf","SII Circular 42/2020 IVA servicios prestados por no domiciliados (art. 8 n) DL 825)",F,"secs. 2.1.1 (nota 4), 2.5.3, 2.5.5, 3 (B2B: cambio de sujeto, factura de compra, credito fiscal)","Complementada por Circular 12/2025.",ok),
("https://www.sii.cl/normativa_legislacion/circulares/2025/circu12.pdf","SII Circular 12/2025 complementa Circular 42/2020 (presunciones territorialidad servicios remotos)",F,"art. 5 inc. 3 DL 825 (dos de cuatro presunciones)","Solo lectura parcial.",ok),
("https://www.sii.cl/normativa_legislacion/circulares/2025/circu39.pdf","SII Circular 39/2025 Ley 21.713 operador de plataforma digital de intermediacion (art. 3 bis DL 825)",F,"secs. 2.1-2.4 (requisitos, vendedor contribuyente, obligacion de informar, art. 35 I)","Modificada por Circular 60/2025 (no leida).",ok),
("https://www.sii.cl/normativa_legislacion/circulares/2025/circu53.pdf","SII Circular 53/2025 rebaja transitoria tasa IDPC y PPM Pro Pyme (art. 25 Ley 21.755)",F,"secs. 1, 2.2, 3 (12,5% 2025-2027; 15% 2028; PPM 0,125%/0,25%)","Condicion: porcentaje de cotizacion art. 4 transitorio Ley 21.735 (SII la da por cumplida hasta 2028). No aplica a transparencia N°8 para PPM.",ok),
("https://www.sii.cl/noticias/2026/PPTIVASD08062026_2.pdf","SII presentacion IVA a servicios prestados por contribuyentes sin domicilio ni residencia (2026)",F,"slides regimen simplificado B2B/B2C, F129, dia 20","Presentacion; no norma.",ok),
("https://www.sii.cl/preguntas_frecuentes/iva_serv_digitales/001_200_7770.htm","SII FAQ 001.200.7770 beneficiario contribuyente debe informar su calidad al prestador extranjero",F,"Respuesta completa","Actualizada 03/05/2023.",ok),
("https://www.sii.cl/preguntas_frecuentes/iva_serv_digitales/001_200_7772.htm","SII FAQ 001.200.7772 beneficiario recarga, retiene, declara y entera IVA (art. 11 e)",F,"Respuesta completa","Actualizada 03/05/2023.",ok),
("https://www.sii.cl/preguntas_frecuentes/iva_serv_digitales/001_200_7773.htm","SII FAQ 001.200.7773 documento a emitir: Factura de Compra",F,"Respuesta completa","Actualizada 03/05/2023.",ok),
("https://www.sii.cl/destacados/boletas_honorarios/aumento_gradual.html","SII Aumento gradual de retencion de honorarios (tabla 2020-2028)",F,"tabla: 2026 15,25%; 2027 16%; 2028 17%","Calendario legal Ley 21.133; vigente a la fecha.",ok),
("https://www.sii.cl/preguntas_frecuentes/boleta_honorario_electr/001_120_0889.htm","SII FAQ BHE: retencion por receptor o PPM del emisor",F,"Respuesta completa","Actualizada 08/01/2026.",ok),
("https://www.sii.cl/noticias/2025/261225noti01smn.htm","SII noticia retencion 15,25% en 2026",F,"noticia 26-dic-2025","Noticia.",ok),
("https://www.sii.cl/preguntas_frecuentes/declaracion_renta/001_140_8398.htm","SII FAQ porcentaje de retencion BHE 2026",F,"Respuesta con ejemplo","Actualizada 03/08/2026.",ok),
("https://www.sii.cl/servicios_online/renta/guia_practica_renta_2026.pdf","SII Guia Practica de Declaracion de Renta 2026",F,"F22 plazo general 30 de abril","Corresponde a Operacion Renta 2026 (AT 2026); plazos AT 2027 NO VERIFICADOS.",ok),
("https://www.sii.cl/normativa_legislacion/resoluciones/2020/reso74.pdf","SII Resolucion Ex. 74/2020 boleta electronica de ventas y servicios",F,"letra B requisitos: inicio de actividades y ser contribuyente de Primera Categoria","Modificada por Res. 104/2020, 53/2022, 12/2025.",ok),
("https://www.sii.cl/normativa_legislacion/resoluciones/2025/reso12.pdf","SII Resolucion Ex. 12/2025 representacion impresa o virtual de boleta electronica y comprobante de pago",F,"resolutivos","Enero 2025.",ok),
("https://www.sii.cl/preguntas_frecuentes/factura_electronica/001_003_7335.htm","SII FAQ 001.003.7335 notas de credito: plazo 6 meses y anulacion",F,"Respuesta completa","Actualizada 30/06/2025.",ok),
("https://www.sii.cl/preguntas_frecuentes/factura_electronica/001_003_7808.htm","SII FAQ boleta electronica: envio al SII y sistema gratuito",F,"Respuesta completa","Actualizada 25/04/2023.",ok),
("https://www.sii.cl/normativa_legislacion/jurisprudencia_administrativa/ley_impuesto_ventas/2017/ja1794.doc","SII Oficio 1794/2017 tipo de cambio en operaciones en moneda extranjera (factura)",F,"conclusion: tipo de cambio vigente a la emision de la factura (Circular 12/1991)","Oficio de 2017; criterio no confirmado para factura de compra por servicios del exterior.",ok),
("https://www.sii.cl/ayudas/ayudas_por_servicios/1956-codigos-1959.html","SII Listado de codigos de actividades economicas",F,"codigos 582000, 620100, 620200, 620900, 631100, 631200, 639900, 731001, 731002, 479100, 479903, 829900","Leyenda de la columna 'G' en afecto a IVA/categoria no encontrada en la pagina: NO VERIFICADO.",ok),
("https://www.sii.cl/valores_y_fechas/renta/2026/personas_naturales.html","SII Tabla Impuesto Global Complementario AT 2026",F,"tabla de 8 tramos; exento hasta $11.265.804","Vigente para AT 2026 (rentas 2025). Tabla AT 2027 no publicada en lo consultado.",ok),
("https://www.sii.cl/valores_y_fechas/utm/utm2026.htm","SII UTM, UTA e IPC 2026",F,"UTM nov-2026 72.440; UTM dic-2026 72.802; UTA dic-2026 873.624","Valores mensuales publicados.",ok),
("https://www.sii.cl/valores_y_fechas/uf/uf2026.htm","SII UF 2026",F,"UF 28-nov-2026 = 41.426,11","Dato diario; la ley usa la UF del ultimo dia del ejercicio.",ok),
("https://www.sii.cl/preguntas_frecuentes/impuestos_mensuales/001_130_1060.htm","SII FAQ plazos Formulario 29 (dia 12, dia 20, dia 28)",F,"Respuesta completa","Actualizada 17/06/2025.",ok),
("https://www.sii.cl/portales/mipyme/f29/","SII Portal MIPYME declaracion y pago F29 hasta el dia 20",F,"requisitos facturador electronico / BHE y pago por internet","Pagina antigua (2006) con contenido vigente segun FAQ 1060.",ok),
("https://www.sii.cl/destacados/iva/iva_vende.html","SII IVA para quien vende",F,"obligacion de emitir documentos, boleta, declaracion IVA","Divulgacion.",ok),
("https://www.sii.cl/ayudas/ayudas_por_servicios/2120-formularios_y_plazos_2026-2171.html","SII Formularios y plazos DDJJ AT 2026",F,"F1879: 27 de marzo","Plazo AT 2026; AT 2027 NO VERIFICADO.",ok),
("https://www.sii.cl/noticias/2025/131025noti01smn.htm","SII noticia Res. 128/2025 influencers / generadores de contenido",F,"BHE a RUT generico 44.444.447-9, retencion, gasto presunto 30%","Noticia; aplica a ingresos de influencers pagados por plataformas, no necesariamente a comisiones de afiliacion: PENDIENTE.",ok),
("https://www.sii.cl/normativa_legislacion/resoluciones/2025/reso128.pdf","SII Resolucion Ex. 128/2025 influencers / creadores de contenido digital",F,"considerandos y resolutivos (lectura parcial)","Aplicacion a afiliados no confirmada.",ok),
("https://www.sii.cl/noticias/2025/311225noti01pcr.htm","SII noticia: marketplaces, medios de pago, bancos y municipios deben exigir inicio de actividades desde 2-ene-2026",F,"noticia 31-dic-2025; excepciones actividad de subsistencia (hasta 5 UTM/mes) y ferias libres","Noticia; texto legal detallado de la obligacion de marketplaces NO VERIFICADO en el CT descargado (si en art. 89 para bancos y notarios).",ok),
("https://www.sii.cl/preguntas_frecuentes/impuestos_mensuales/001_130_2305.htm","SII FAQ IVA de facturas anteriores al inicio de actividades no recuperable",F,"Respuesta completa","Actualizada 10/06/2025.",ok),
("https://www.sii.cl/preguntas_frecuentes/rut_inicio_actividades/001_105_1920.htm","SII FAQ verificacion de actividad para emitir facturas",F,"Respuesta completa","Actualizada 09/12/2025.",ok),
("https://www.sii.cl/servicios_online/guia_ayuda_inicio_persona_natural_juridica.pdf","SII Guia inicio de actividades personas naturales y juridicas por internet",F,"requisitos, plazo 2 meses, rol y comuna del domicilio para Primera Categoria, verificacion de actividad","Guia de ayuda.",ok),
("https://www.registrodeempresasysociedades.cl/","Registro de Empresas y Sociedades (Tu Empresa en un Dia) pagina principal",F,"actuaciones constituir, modificar, disolver; requisito representante legal; promociones de firma","Promociones de firma electronica con stock y fecha 31 oct: no confiables como costo. Costo de constitucion NO VERIFICADO.",ok),
("https://www.registrodeempresasysociedades.cl/docs/Cuadro%20Comparativo%20de%20Empresas%20y%20Sociedades.pdf","Registro de Empresas y Sociedades: Cuadro comparativo de empresas y sociedades",F,"filas: socios, administracion, responsabilidad, giro","Cuadro informativo; el Cuadro remite a vigencias de la Ley 20.659.",ok),
("https://support.google.com/googleplay/android-developer/answer/138000?hl=en","Google Play Console Help: Tax rates and VAT (Chile)",F,"seccion Chile: desarrollador ubicado en Chile responsable de determinar, cobrar y remesar IVA; IVA 19% sobre la cuota de servicio si no esta registrado","Texto de ayuda de la plataforma, en ingles; verificar en Play Console al contratar.",ok),
("https://support.google.com/googleplay/android-developer/answer/112622?hl=es","Google Play Console: cuotas de servicio",F,"15% suscripciones renovables y primer millon de USD en el resto de mercados","Tarifas cambian por region y fecha; confirmar para Chile al contratar.",ok),
("https://developer.apple.com/app-store/small-business-program/","Apple App Store Small Business Program",F,"comision reducida 15% bajo USD 1 millon de proceeds","No se encontro documento oficial de Apple sobre IVA Chile (paginas de tax and price 404): NO VERIFICADO.",ok),
# fallidos
("https://www.tgr.cl/","Tesoreria General de la Republica",F,"-","Conexion rechazada por el proxy (403); no se pudo consultar.",no),
("https://www.sernac.cl/","SERNAC",F,"-","Conexion cerrada por el proxy; no se pudo consultar. Se uso Ley 19.496 en BCN.",no),
("https://registrodeempresasysociedades.cl/docs/Cuadro Comparativo de Empresas y Sociedades.pdf","Registro de Empresas: cuadro comparativo (host sin www)",F,"-","403 del proxy; se obtuvo con host www.",no),
("https://nuevo.leychile.cl/servicios/Consulta/Exportar","LeyChile nuevo (exportar)",F,"-","403 del proxy; se uso www.bcn.cl obtxml.",no),
("https://www.dt.gob.cl/portal/1626/w3-propertyvalue-22006.html","Direccion del Trabajo: pagina de contratos",F,"-","404; se usa Codigo del Trabajo en BCN. Portal DT principal responde pero no se extrajo informacion.",no),
("https://www.bcentral.cl/","Banco Central de Chile portada",F,"-","Respuesta de 212 bytes sin contenido util; dolar observado no consultado.",no),
("https://developer.apple.com/help/app-store-connect/manage-tax-information/overview-of-tax-information/","Apple App Store Connect Help tax information",F,"-","Pagina no encontrada (404) en descarga directa.",no),
("https://www.sii.cl/destacados/inicio_actividades/index.html","SII paginas de inicio de actividades / pymes / boleta electronica (URLs conjeturadas)",F,"-","404; se usaron guias y FAQ alternativas.",no),
]
with open("FUENTES.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["url","titulo","fecha_consulta","referencia","vigencia_o_limitacion","estado"])
    for r in R: w.writerow(r)
print(len(R))
