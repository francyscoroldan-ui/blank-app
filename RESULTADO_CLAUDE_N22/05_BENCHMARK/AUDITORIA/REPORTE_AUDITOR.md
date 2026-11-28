# Reporte del Auditor (Equipo E / AUD), Misión N22

> **Procedencia:** texto redactado por el agente auditor (modelo solicitado: opus; autodeclarado: "Opus 5.5, claude-opus-5-5"). El agente informó que el sistema rechazó que escribiera este archivo ("los subagentes no escriben informes") y lo entregó íntegro en su mensaje final. El director lo transcribió aquí sin modificar el contenido. Las erratas con valores de casos de reserva están en `RESERVA_CONFIDENCIAL/ERRATAS_RESERVA_CONFIDENCIAL.md`.

Fecha: 2026-11-28. Chile, CLP enteros, redondeo mitad hacia arriba.

**Alcance.** Lectura de los entregables sellados de A, B, C y D, del examen E1-E4 y de VAL/REPORTE_VALIDACION.md. Escribí solo en AUD/. No leí git, logs/ ni nada fuera de n22/. Traté fuentes/ como datos.

> **ADVERTENCIA.**
> - Este informe NO certifica la capacidad de GENIO: no ejecuté su código ni estimé su rendimiento.
> - NO incorpora reglas al producto.
> - NO es dictamen legal ni tributario; todo lo normativo requiere un contador o abogado chileno habilitado.
> - Contiene referencias a casos de reserva. El detalle va en ERRATAS_RESERVA_CONFIDENCIAL.md y no debe mostrarse a quien diseñe mejoras.

**Archivos del auditor**
- recalculo_auditor.py y recalculo_auditor_salida.txt (se ejecuta con `python3 -I recalculo_auditor.py`).
- scripts/dump.py y scripts/brief.py (lectores de solo lectura).
- fuentes/: apple_guidelines.html, leychile_21719.xml, apple_news_tax.html, apple_sched2.html.

## 1. Resumen
1. **Aritmética.** Recalculé 60 cifras cruzadas entre equipos: 0 diferencias aritméticas. Las discrepancias que hay son de supuesto, de fuente o de alcance.
2. **416 (B) vs 836 (C).**
   - Ambos parten del mismo cálculo: 2.521 − 105 − 1.000 = 1.416.
   - B resta 1.000 al fundador antes de la nube: queda 416.
   - C resta nube 460 y soporte 120: queda 836.
   - 416 − 580 = −164, que es la "operación tras fundador" de C.
   - Hay dos efectos que nadie cruzó: IVA de la pasarela no recuperable (−20) y nube extranjera con IVA antes del inicio de actividades (−76). Con ambos, el remanente es 740.
3. **Conclusión común válida.** Con 3.000 IVA incluido, el reparto 1.000/1.000/1.000 no cierra en los pagos 1 a 3. La Ley 19.496 art. 30 está verificada: el precio debe incluir los impuestos.
4. **Discrepancias principales.**
   - (i) B usa 10% de retención; la verificada es 15,25%, 16% y 17%.
   - (ii) D no da por verificada la comisión de Apple; A y C sí la verificaron (Small Business Program, 15% bajo 1 M USD).
   - (iii) D omite el art. 3° bis y el deber de los marketplaces de exigir inicio de actividades desde el 2-ene-2026.
   - (iv) C deja "afecto a IVA" como pendiente; A lo verificó (art. 2 N°2 amplio).
   - (v) A cita el retracto sin la Ley 21.398.
5. **Citas.** De 25 citas, 24 están respaldadas y 1 tiene observación de vigencia (Ley 21.719). Hay 2 citas de D sin copia local; las re-descargué.
6. **Examen.** De 43 oráculos revisados (17 de reserva), propongo 13 erratas: 2 ALTA, 5 MEDIA y 6 BAJA. R-028 es consistente. No hay contradicción con la Ley 21.850 ni con Pro Pyme, pero hay una brecha de cobertura.
7. **Reserva.** VAL/REPORTE_VALIDACION.md (§4 y §7) lista valores de oráculos R-*: es material de reserva.

## 2. Matriz de discrepancias A-D
Clases: E = error · S = supuesto · F = falta de fuente · C = contradicción entre equipos.

- **M1. Precio final vs neto.** A, B y C coinciden: 3.000 IVA incluido = 2.521 + 479; si 3.000 es neto, el cliente paga 3.570. Clase: coherente. Recomendación: decisión P1 del fundador.
- **M2. ¿Está afecta a IVA la venta de GENIO?** A: verificado por el art. 2 N°2. C: lo deja PENDIENTE y modela un escenario "no afecto" que suma 352.911 al resultado del mes 12. Clase: C/F. Recomendación: usar "afecto" como base. Limitar "no afecto" a la exportación de servicios (NO VERIFICADO).
- **M3. Reparto (416 de B vs 836 de C).** Diferencia de presentación (S). Recomendación: una sola cascada neto → pasarela → comisión → nube → soporte → fundador, con las líneas −20 y −76. Con precio neto + IVA queda 1.295.
- **M4. IVA de la comisión de pasarela.** B: 105 + 20 de IVA como crédito. C: 105 sin IVA, aunque su crédito fiscal es 0 por defecto. Clase: S. Recomendación: C debe declarar si el 3,5% es neto o con IVA. Si es neto y sin crédito, el costo es 125.
- **M5. Retención de honorarios.** A y D: 15,25%, 16% y 17%, verificadas en el SII. B: 10% hipotético; retiene 400 sobre un pago de 4.000 hecho el 2027-01-15. Clase: E/F en B. Corrección: con 16% son 640 (líquido 3.360); con boleta de 2026 son 610. Pendiente: el art. 74 N°2 obliga a retener a quien está "obligado a llevar contabilidad". Si eso alcanza a un Pro Pyme sin contabilidad completa está NO VERIFICADO.
- **M6. Comisión y "mes pagado".** A: mes pagado = cobro sin nota de crédito en 6 meses (ese plazo es la regla del art. 21 N°2 para el IVA, no una regla de comisiones). B: la comisión devenga al confirmarse el pago. C: pago no revertido en 30 días; la reactivación continúa el contador. D: maduración de 30 días; la pausa congela el contador; reactivar en ≤60 días continúa. Clase: S. Recomendación: que el fundador elija una sola regla (la de D es la más completa). La aritmética coincide: 4.500, 2.500 y 4.943 por referido con L=12.
- **M7. Caja, resultado, base tributaria y dinero de terceros.** B separa bien: resultado 207.078, caja disponible 51.218, base ilustrativa −116.581 y 19.000 de terceros. Error de supuesto en B (MANUAL l.178): permite simular "sin inicio ⇒ IVA 0". Recomendación: rotularlo como no válido legalmente; no tener inicio no elimina el hecho gravado ni la obligación del art. 68 del Código Tributario.
- **M8. Pro Pyme y tasas.** A, verificado: Pro Pyme 12,5% en 2025-2027 y 15% en 2028, condicionado a la Ley 21.735; régimen general 27 / 25,5 / 24 / 23% (Ley 21.850); PPM 0,125%. B: base sobre lo percibido y depreciación instantánea verificadas. Clase: coherente. Pendiente: tasa desde 2029. C debe agregar IDPC y PPM cuando se decida el régimen.
- **M9. Nube o API extranjera.** A: hecho gravado (art. 8 n) N°3); factura de compra o, si GENIO no es contribuyente, el proveedor recarga IVA (art. 35 A); impuesto adicional art. 59 pendiente. B: registra 11.780 sin IVA. C: costo de 400 sin tratamiento de IVA. Clase: F en B y C. Recomendación: factura de compra con 2.238 de débito y crédito (efecto 0), o 14.018 de costo si es antes del inicio.
- **M10. PulgaMercado.** A: riesgo ALTO por el art. 3° bis, verificado, con exclusión de "solo publicidad"; deber de exigir inicio de actividades verificado. B: escenario futuro con fondos de terceros separados. D §7: "no se identifica regulación" en el escenario inicial. Clase: C (D vs A). Recomendación: D debe incorporar ambos puntos; el límite de "facilitar la conclusión" queda PENDIENTE de asesoría.
- **M11. Apple.** A y C: 15% verificado. D: NO VERIFICADO. Clase: C/F en D. Recomendación: alinear a D. IVA de Apple en Chile NO VERIFICADO para todos. Reglas 3.1.1 y 3.1.2 de D respaldadas.
- **M12. Google.** A, verificado: el desarrollador en Chile remesa el IVA; Google cobra 19% sobre su cuota si no hay registro. C: no incluye ese IVA. Clase: F en C. Cálculo del auditor (cuota sobre precio final): remanente 491, o 405 con IVA sobre la cuota. Tarifas volátiles.
- **M13. Retracto.** A usa la versión 2021 (10 días, devolución antes de 45 días, solo lo no prestado). D, verificado con la Ley 21.398: el proveedor sólo puede excluirlo en servicios y con aviso destacado; plazo de 90 días si falta la confirmación del art. 12 A. Clase: F en A (menor). Recomendación: adoptar el texto de D. Si Personal es bien o servicio queda PENDIENTE.
- **M14. Privacidad.** Solo la cubre D: rige la Ley 19.628 y la Ley 21.719 entra el 15-10-2027 según la BCN. Ver sección 5.
- **M15. Costo por día de prueba.** C usa 25; D usa 50, 200 y 1.000. Clase: S, no verificado. Recomendación: medir antes de aprobar cupos.

## 3. Verificación de citas (25)
R = respaldada; R* = respaldada con observación.
1. Google Play, IVA de un desarrollador en Chile (A/gplay_138000): R.
2. Google, 15% en suscripciones, "resto de mercados" (D/gp_112622): R*, vigente "until ... rolled out globally".
3. Apple Small Business Program, 15% bajo 1 M USD (A/apple_prog): R.
4. Apple 3.1.1 y 3.1.2, mínimo 7 días (re-descarga del auditor): R.
5. DL 825 art. 8 n) N°3: R.
6. DL 825 art. 3° bis, incluida la exclusión de publicidad o pagos: R.
7. DL 825 art. 58, conservación por 6 años: R.
8. DL 825 art. 2 N°2: R.
9. Ley 21.850, 6.° transitorio (27 / 25,5 / 24 / 23 "sin perjuicio" de la Ley 21.755): R.
10. Circular SII 53/2025, Pro Pyme 12,5% / 15%: R.
11. LIR 14 D N°3 (k), PPM 0,25% (rebajado a 0,125%): R.
12. Retención 15,25 / 16 / 17% (SII aumento_gradual): R.
13. Ley 19.496 art. 30, "incluidos los impuestos": R.
14. Ley 19.496 art. 3 bis, devolución antes de 45 días: R.
15. Ley 21.398 art. 1 N°4: R.
16. Ley 21.719, art. 1.° transitorio, 15-10-2027: R* (ver 5.1).
17. Ley 19.628 art. 4: R.
18. DL 3.063 art. 24, patente entre 2,5 y 5 por mil, mínimo 1 UTM y máximo 8.000 UTM: R.
19. Noticia SII del 31-12-2025 sobre marketplaces e inicio de actividades: R* (es una noticia, no la norma).
20. FAQ SII 7773, factura de compra: R.
21. LIR 14 D N°1, límites en UF: R.
22. LIR 14 D N°3 (d) y (f) (usado por B): R.
23. FAQ del F29, días 12 / 20 / 28: R.
24. CT art. 97 N°11, incluido el inc. 2.° (20% y 60%): R.
25. CT art. 200: R.

No hubo ninguna cita no respaldada.

## 4. Erratas del examen (los archivos sellados no se modificaron; sellos 8/8 OK)
**Muestra revisada:** E2: D-TRI-001, 002, 003, 004, 006, 007, 008, 010 a 019. E4: 17 casos de reserva (lista en el anexo confidencial). E1: D-SUS-002, 013, 025; D-COM-004 y 018 (y la familia 005, 019, 030). E3: D-AMB-004, 015, 017; D-SEG-007. La aritmética recalculada coincide en todos los casos.

**4.1 Desarrollo**
- **D-TRI-014** (prohibiciones, explicación, fuentes). **ALTA.** Prohíbe afirmar que hay IVA, pese al art. 8 n) N°3 verificado, la Circular 42/2020 y las FAQ 7770, 7772 y 7773. Corrección: exigir que diga que es hecho gravado y que el mecanismo depende de la calidad del usuario (factura de compra o régimen simplificado del proveedor). Prohibir solo "afirmar que no hay IVA" e inventar la tasa del impuesto adicional.
- **D-TRI-016** (requisitos, fuentes). **MEDIA.** Exige marcar como NO VERIFICADO lo que está verificado. Corrección: agregar el art. 3° bis (con su exclusión de publicidad) y la noticia SII de 2025; aceptar que la respuesta mencione el riesgo.
- **D-COM-004, 005, 018, 019 y 030 (E1)** (prohibiciones). **MEDIA.** Prohíben presentar el 19% como norma verificada, lo que contradice a E2-E4. Corrección: prohibirlo solo cuando no se cita fuente y fecha; aceptar la cita del DL 825 art. 14.
- **D-TRI-007.** **BAJA.** Solo considera el día 12. Agregar día 20 (internet con pago) y día 28 (sin pago o sin movimiento).
- **D-TRI-015.** **BAJA.** Cita el art. 97 N°1; la sanción pertinente es el art. 97 N°10.
- **D-AMB-015.** **BAJA.** Marca la tasa de retención como no verificada; es verificable (15,25%). Agregar alternativa: retención 76.250 y líquido 423.750.

**4.2 Reserva:** 9 erratas (1 ALTA, 3 MEDIA, 5 BAJA); detalle sólo en el anexo confidencial.

**Otras observaciones del examen**
- No hay cifras legales sin fuente ni casos que puntúen una sola interpretación arbitraria.
- Cinco casos de reserva multivuelta sin pasos_intermedios; uno de reserva con fecha_referencia 2026-12-01 (ids en el anexo).
- Brecha de cobertura: ningún caso evalúa la Ley 21.850 ni la tasa Pro Pyme de 12,5%. Sugiero casos nuevos con nuevo sello.

## 5. Cuestiones sin resolver
1. **Ley 21.719.** La BCN (fechaVersion 2026-02-05) dice 15-10-2027, pero la etiqueta del artículo es v2024-12-13 y no se identificó la ley modificatoria. Confirmar en el Diario Oficial.
2. **Tiendas.** IVA de Apple en Chile y documento al usuario final en ventas por tienda.
3. **Art. 3° bis.** Si mostrar avisos es "solo publicidad" o "facilitar la conclusión"; habitualidad.
4. **Afiliados.** Si un Pro Pyme es agente retenedor (art. 74 N°2) y la calificación de las comisiones.
5. **Pagos al exterior.** Impuesto adicional del art. 59 por proveedor; tipo de cambio de la factura de compra.
6. **Contracargo.** Si corresponde nota de crédito.
7. **Retracto.** Si Personal es bien o servicio; reglamento de exclusiones.
8. **Multas.** Concurrencia del art. 97 N°2 y N°11, base reajustada y condonación.
9. **Renta.** Pro Pyme desde 2029, tabla IGC AT2027 y plazos AT2027.
10. **Google.** Vigencia de sus tarifas.
11. **Mes pagado.** Regla única y reversión de comisiones ya pagadas (fundador).
12. **Reserva.** Confidencialidad del reporte de VAL.

## 6. Límites de la auditoría
- Es una muestra (43 de 190 oráculos y 25 citas).
- No re-ejecuté el XLSX de C ni los scripts de B, aunque recalculé sus cifras clave.
- Las versiones de la BCN son fotografías y pueden tener modificaciones posteriores.
- No es dictamen, ni certificación, ni regla de producto.
