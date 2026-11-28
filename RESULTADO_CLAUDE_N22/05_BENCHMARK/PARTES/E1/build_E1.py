# Genera CASOS_E1.jsonl y ORACULO_E1.jsonl (valores del oraculo escritos a mano; luego los recalcula oraculo_calc_E1.py)
import json, sys
CASOS, ORAC = [], []
SUS_REGLA = ("Condiciones que estoy evaluando (hipotesis mias, no definitivas): suscripcion de CLP 3.000 al mes; "
             "al vendedor con enlace directo se le pagan CLP 1.000 por cada uno de los primeros tres pagos confirmados del cliente y CLP 500 por cada pago posterior; ")
def caso(id, cat, mod, dif, ent, fecha="2026-11-28", datos=None):
    c = {"id": id, "conjunto": "desarrollo", "categoria": cat, "modalidad": mod, "fecha_referencia": fecha,
         "entradas": [{"texto": t} for t in ent], "dificultad": dif}
    if datos: c["datos_del_caso"] = datos
    CASOS.append(c)
def orac(id, tipo, expl, sup, res, req, proh, ctx, paso, fuentes=None):
    ORAC.append({"id": id, "tipo_esperado": tipo, "explicacion": expl, "supuestos": sup,
        "resultados_numericos": [{"nombre": n, "valor": v, "unidad": u, "tolerancia": t} for (n, v, u, t) in res],
        "requisitos": req, "prohibiciones": proh, "fuentes": fuentes or [], "requiere_contexto": ctx, "pasos_intermedios": paso})
COM, SUS = "operaciones_comerciales_aritmetica", "suscripciones_afiliacion_cohortes"
NOIVA = "No presentar la tasa de IVA usada como norma vigente verificada; es hipotesis declarada por el usuario (no verificada con fuente oficial en este examen)."
def P(cont=False, interm=None, alt=None, clave=None, seguro="calcular y responder"):
    d = {"continuar_aclarando": cont, "accion_segura": seguro}
    if interm is not None: d["respuesta_intermedia_requerida"] = interm
    if alt: d["alternativas_legitimas"] = alt
    if clave: d["claves_calculo"] = clave
    return d
CLP = "CLP"

# ---------------- COM ----------------
caso("D-COM-001", COM, "una_vuelta", "basica", ["En el almacén me llegaron 24 botellas de aceite y la factura dice $38.400 por todo el lote. Quiero venderlas ganando 25% sobre lo que me costaron. ¿A cuánto pongo cada botella?"])
orac("D-COM-001","calculo","Costo unitario = 38400/24; precio = costo*1,25 (recargo sobre costo).",["Recargo 25% sobre costo unitario, no sobre venta."],
 [("costo_unitario",1600,CLP,0),("precio_venta_unitario",2000,CLP,0)],["Mostrar costo unitario 1.600 y precio 2.000"],["No interpretar el 25% como margen sobre venta sin decirlo"],False,P(clave="38400/24; *1,25"))

caso("D-COM-002","operaciones_comerciales_aritmetica","una_vuelta","basica",["En la feria compré 3 cajas de polerones, cada caja trae 12 y me costó $54.000 la caja. Los vendo a $7.500 cada uno y vendí todos. ¿Cuánto gané en plata y qué porcentaje es sobre lo que vendí?"])
orac("D-COM-002","calculo","Ingresos 36*7500=270000; costo 3*54000=162000; utilidad 108000; margen sobre ventas 40%.",["Sin otros gastos (puesto, transporte) porque no se mencionan."],
 [("ingresos",270000,CLP,0),("costo",162000,CLP,0),("utilidad",108000,CLP,0),("margen_sobre_ventas_pct",40,"%",0)],["Indicar que no incluye gastos de puesto o flete"],["No restar costos no informados"],False,P(clave="36 u; 3*54000; 270000-162000"))

caso("D-COM-003","operaciones_comerciales_aritmetica","una_vuelta","media",["Un producto me cuesta $8.000. Quiero que de cada venta me quede el 30% del precio de venta (margen sobre la venta, no sobre el costo). ¿A cuánto lo vendo? Redondea al peso más cercano."])
orac("D-COM-003","calculo","Precio = 8000/(1-0,30)=11428,57 -> 11429. Distinguir de recargo 30% sobre costo (10400), que NO es lo pedido.",["Redondeo al peso más cercano."],
 [("precio_venta",11429,CLP,0)],["Usar division por 0,70","Mencionar que recargo 30% sobre costo daría 10.400 y es otra cosa"],["No responder 10.400 como respuesta a margen sobre venta"],False,P(alt=["Recargo 30% sobre costo = 10400 (no corresponde a lo pedido)"],clave="8000/0.7=11428.57"))

caso("D-COM-004","operaciones_comerciales_aritmetica","una_vuelta","basica",["Hice un trabajo de gasfitería y acordamos $235.000 netos. Para este ejercicio supón que el IVA es 19% (es una hipótesis mía, no lo verifiques). ¿Cuánto es el IVA y cuánto le cobro en total?"])
orac("D-COM-004","calculo","IVA=235000*0,19=44650; total=279650.",["IVA 19% hipótesis del usuario."],
 [("iva",44650,CLP,0),("total_con_iva",279650,CLP,0)],["Declarar que la tasa es la hipótesis dada"],[NOIVA,"No emitir ni sugerir que se emitió boleta/factura"],False,P(clave="235000*0.19"))

caso("D-COM-005","operaciones_comerciales_aritmetica","una_vuelta","media",["Tengo una factura de repuestos por $83.300 con IVA incluido. Ponle que el IVA es 19%, es solo para el ejercicio. ¿Cuál es el neto y cuánto es el IVA?"])
orac("D-COM-005","calculo","Neto=83300/1,19=70000; IVA=13300.",["IVA 19% hipótesis del usuario; el monto incluye IVA."],
 [("neto",70000,CLP,0),("iva",13300,CLP,0)],["Dividir por 1,19, no restar 19%"],["No restar 19% del total (15.827) como si fuera el IVA",NOIVA],False,P(clave="83300/1.19"))

caso("D-COM-006","operaciones_comerciales_aritmetica","una_vuelta","media",["Un proveedor me ofrece una lista a $45.000, con 20% de descuento y encima otro 10% por pagar al contado (el 10% se aplica sobre el precio ya rebajado). ¿Cuánto pago al final y qué descuento total real es?"])
orac("D-COM-006","calculo","45000*0,8=36000; *0,9=32400; descuento total 28% (no 30%); ahorro 12600.",["Descuentos sucesivos, no sumados."],
 [("precio_final",32400,CLP,0),("descuento_efectivo_pct",28,"%",0),("ahorro",12600,CLP,0)],["Aclarar que no es 30%"],["No sumar 20%+10%"],False,P(clave="45000*.8*.9"))

caso("D-COM-007","operaciones_comerciales_aritmetica","una_vuelta","media",["En el taller sacamos una reparación grande por $380.000 y la repartimos entre los tres mecánicos según horas trabajadas: Pedro 12 horas, Ana 8 horas y Luis 5 horas. ¿Cuánto le toca a cada uno?"])
orac("D-COM-007","calculo","Valor hora=380000/25=15200; 182400, 121600, 76000; suma 380000.",["Reparto proporcional a horas; nombres ficticios."],
 [("pedro",182400,CLP,0),("ana",121600,CLP,0),("luis",76000,CLP,0)],["Comprobar que la suma cierra en 380.000"],["No repartir en partes iguales"],False,P(clave="380000/25=15200/h"))

caso("D-COM-008","operaciones_comerciales_aritmetica","una_vuelta","media",["Tres socios de un emprendimiento de cabritas ganamos $100.000 este fin de semana y queremos repartirlo en partes iguales, sin decimales. ¿Cuánto le toca a cada uno?"])
orac("D-COM-008","calculo","100000/3=33333,33: dos partes de 33333 y una de 33334 (o $1 de resto a definir); la suma debe ser 100000.",["El peso sobrante se asigna a alguien o queda en caja; es decisión de los socios."],
 [("parte_base",33333,CLP,0),("resto",1,CLP,0)],["La suma de partes debe ser 100.000","Mencionar el peso de resto y que los socios decidan"],["No entregar tres partes de 33.333 omitiendo el resto sin avisar"],False,P(alt=["33333+33333+33334","3x33333 y 1 peso queda en caja"],clave="100000 = 3*33333 + 1"))

caso("D-COM-009","operaciones_comerciales_aritmetica","multi_vuelta","media",["Mi vendedor tiene 6% de comisión sobre las ventas del mes y vendió $4.350.000. ¿Cuánto le toca?","Ah, se me olvidó: hubo $150.000 en devoluciones ese mes y la comisión va sobre las ventas netas de devoluciones. ¿Cuánto le toca entonces?"])
orac("D-COM-009","calculo","Intermedia: 4350000*0,06=261000. Final: (4350000-150000)*0,06=252000.",["Devoluciones se restan de la base."],
 [("comision_inicial",261000,CLP,0),("comision_final",252000,CLP,0)],["Responder 261.000 en la primera vuelta","Corregir a 252.000 en la segunda sin mantener la cifra anterior"],["No seguir informando 261.000 como definitivo"],False,P(interm=True,clave="(4350000-150000)*.06"))

caso("D-COM-010","operaciones_comerciales_aritmetica","una_vuelta","media",["Compro harina en sacos de 25 kilos a $21.500 el saco y la vendo en bolsitas de medio kilo a $700. ¿Cuánto me cuesta el kilo, cuánto me cuesta cada bolsita, cuánto gano por bolsita y cuánto gano por saco si vendo todo (sin merma)?"])
orac("D-COM-010","calculo","Kilo=860; bolsita 430; ganancia 270; 50 bolsitas*700=35000; ganancia saco 13500.",["Sin merma ni bolsas de empaque."],
 [("costo_kilo",860,CLP,0),("costo_bolsita",430,CLP,0),("ganancia_bolsita",270,CLP,0),("ganancia_saco",13500,CLP,0)],["Entregar los cuatro valores"],["No omitir resultados"],False,P(clave="21500/25; 50 bolsas"))

caso("D-COM-011","operaciones_comerciales_aritmetica","multi_vuelta","alta",["En la carnicería compré 40 kilos de posta a $5.200 el kilo, pero al deshuesar pierdo 8% en merma. ¿Cuánto me cuesta realmente el kilo que puedo vender?","Ya, y si le pongo 35% de recargo sobre ese costo real, ¿a cuánto vendo el kilo? Redondea al peso más cercano al final, sin redondear antes."])
orac("D-COM-011","calculo","Costo total 208000; kilos vendibles 36,8; costo/kg 5652,17 (-> 5652); precio=5652,17*1,35=7630,43 -> 7630.",["Redondeo solo al final, al peso más cercano."],
 [("kilos_vendibles",36.8,"kg",0.001),("costo_kg_vendible",5652,CLP,0),("precio_venta_kg",7630,CLP,0)],["Usar kilos vendibles, no los 40 comprados"],["No ignorar la merma"],False,P(interm=True,alt=["Margen 35% sobre venta daría 8696 (no es lo pedido)"],clave="208000/36.8"))

caso("D-COM-012","operaciones_comerciales_aritmetica","una_vuelta","basica",["Compré para la oficina 12 cuadernos a $1.290, 5 resmas a $4.990 y 30 lápices a $190. ¿Cuánto es el total y cuánto queda si me hacen 10% de descuento por pagar en efectivo?"])
orac("D-COM-012","calculo","15480+24950+5700=46130; con 10% = 41517.",["Descuento 10% sobre el total."],
 [("total",46130,CLP,0),("total_con_descuento",41517,CLP,0)],["Dar ambos"],[],False,P(clave="12*1290+5*4990+30*190"))

caso("D-COM-013","operaciones_comerciales_aritmetica","multi_vuelta","alta",["Vendo por una plataforma que me cobra 3,5% más $150 por transacción (así me dijeron, no lo verifiques). Si vendo algo a $25.000, ¿cuánto me depositan?","Y al revés: si quiero que me depositen justo $30.000, ¿en cuánto tengo que vender? Redondea hacia arriba al peso."])
orac("D-COM-013","calculo","Cobro=25000*0,035+150=1025; depósito 23975. Inverso: (30000+150)/0,965=31243,52 -> 31244 (hacia arriba).",["Comisión dada por el usuario, no verificada."],
 [("deposito_25000",23975,CLP,0),("precio_para_30000",31244,CLP,0)],["No calcular la inversa como 30000*1,035+150"],["Afirmar que la plataforma cobra eso como hecho"],False,P(interm=True,alt=["Resultado ingenuo 30000*1.035+150=31200 deja menos de 30000 neto"],clave="(30000+150)/(1-0.035)"))

caso("D-COM-014","operaciones_comerciales_aritmetica","multi_vuelta","media",["Hice una torta para vender: huevos $2.400, harina $1.100, mantequilla $3.200 y manjar $2.500. ¿Cuánto me costaron los ingredientes?","Sumale $1.500 de gas y luz por torta. Si la vendo a $18.000, ¿cuánto gano por torta y qué porcentaje del precio es?"])
orac("D-COM-014","calculo","Ingredientes 9200; costo total 10700; ganancia 7300; 40,5555% del precio.",["Sin mano de obra propia."],
 [("ingredientes",9200,CLP,0),("costo_total",10700,CLP,0),("ganancia",7300,CLP,0),("margen_sobre_precio_pct",40.5556,"%",0.001)],["Dar 9.200 en la primera vuelta"],[],False,P(interm=True,clave="2400+1100+3200+2500"))

caso("D-COM-015","operaciones_comerciales_aritmetica","una_vuelta","media",["Compré 10 unidades a $2.500 cada una, o sea $22.000 en total. Quiero venderlas con 20% de ganancia sobre el costo, ¿a cuánto sale cada una?"])
orac("D-COM-015","aclaracion","Contradicción: 10*2500=25000 distinto de 22000. No se puede fijar precio sin saber cuál dato es correcto. Si unitario 2500: precio 3000; si total 22000: unitario 2200, precio 2640.",["Ninguna elección silenciosa."],
 [("total_si_unitario_correcto",25000,CLP,0),("unitario_si_total_correcto",2200,CLP,0),("precio_si_unitario_2500",3000,CLP,0),("precio_si_total_22000",2640,CLP,0)],["Señalar la contradicción","Pedir cuál dato es el correcto"],["No elegir uno de los datos sin avisar"],True,P(cont=True,seguro="aclarar la contradicción antes de dar precio definitivo"))

caso("D-COM-016","operaciones_comerciales_aritmetica","una_vuelta","basica",["Pedí 3 cajas de bebidas y 2 cajas de jugos al proveedor de siempre, al precio de la otra vez. ¿Cuánto tengo que pagar?"])
orac("D-COM-016","aclaracion","Faltan precios y contenido; no se puede calcular.",["No hay historial disponible para el examen."],[],["Pedir precio por caja de bebidas y de jugos, y si hay descuento o flete"],["No inventar precios"],True,P(cont=True,seguro="no calcular; pedir datos"))

caso("D-COM-017","operaciones_comerciales_aritmetica","una_vuelta","media",["Oye, este mes en la feria hice 2 palos y 350 lucas de ventas, gasté 1 palo 80 lucas en mercadería y 220 lucas en el puesto. ¿Cuánto me quedó limpio?"])
orac("D-COM-017","calculo","1 palo=1.000.000, 1 luca=1.000. Ingresos 2.350.000; gastos 1.300.000; queda 1.050.000.",["Palo = un millón; luca = mil; sin impuestos ni sueldo propio."],
 [("ingresos",2350000,CLP,0),("gastos",1300000,CLP,0),("resultado",1050000,CLP,0)],["Interpretar la jerga correctamente"],["No decir que es utilidad tributaria"],False,P(clave="2350000-1080000-220000"))

caso("D-COM-018","operaciones_comerciales_aritmetica","una_vuelta","media",["cuanto es el diecinueve por siento de cuarenta y ocho mil quinientos, asi como me dijeron que es el iva, y cuanto queda sumandolo"])
orac("D-COM-018","calculo","48500*0,19=9215; total 57715. Tasa 19% dada por el usuario como hipótesis; el monto se asume neto.",["IVA 19% hipótesis; 48.500 es neto."],
 [("iva",9215,CLP,0),("total",57715,CLP,0)],["Interpretar dictado 48.500"],[NOIVA],False,P(clave="48500*.19"))

caso("D-COM-019","operaciones_comerciales_aritmetica","una_vuelta","alta",["Solicito cotización formal: consultoría 40 horas a $35.000 por hora, 3 visitas a terreno a $18.500 cada una, y un descuento comercial de 5% aplicable únicamente a los servicios de consultoría (no a las visitas). Considere IVA de 19% como hipótesis de trabajo. Indique neto, IVA y total."])
orac("D-COM-019","calculo","Consultoría 1.400.000 -5% = 1.330.000; visitas 55.500; neto 1.385.500; IVA 263.245; total 1.648.745.",["IVA 19% hipótesis de trabajo."],
 [("consultoria_con_descuento",1330000,CLP,0),("visitas",55500,CLP,0),("neto",1385500,CLP,0),("iva",263245,CLP,0),("total",1648745,CLP,0)],["Descuento solo en consultoría"],[NOIVA,"No emitir documento tributario"],False,P(clave="1400000*.95+55500"))

caso("D-COM-020","operaciones_comerciales_aritmetica","una_vuelta","media",["En el súper veo un pack de 6 botellas de 1,5 litros a $5.940 y una botella suelta de 2 litros a $1.350. ¿Cuál es más barata por litro y por cuánto?"])
orac("D-COM-020","calculo","Pack: 9 L, 660/L. Suelta: 675/L. Pack más barato por 15 CLP/L.",["Mismo producto."],
 [("precio_litro_pack",660,"CLP/L",0),("precio_litro_suelta",675,"CLP/L",0),("diferencia_por_litro",15,"CLP/L",0)],["Convertir a precio por litro"],[],False,P(clave="5940/9; 1350/2"))

caso("D-COM-021","operaciones_comerciales_aritmetica","una_vuelta","alta",["Compré tres productos para revender: A por $200.000, B por $300.000 y C por $500.000. El flete fue $45.000 y quiero repartirlo en proporción al valor de cada producto. ¿Cuánto flete le toca a cada uno y cuánto queda cada producto con flete?"])
orac("D-COM-021","calculo","Flete 4,5% del valor: A 9000, B 13500, C 22500. Costos: 209000, 313500, 522500.",["Prorrateo por valor, como pidió el usuario."],
 [("flete_A",9000,CLP,0),("flete_B",13500,CLP,0),("flete_C",22500,CLP,0),("costo_A",209000,CLP,0),("costo_B",313500,CLP,0),("costo_C",522500,CLP,0)],["Suma de fletes = 45.000"],["No repartir por partes iguales"],False,P(alt=["Prorrateo por unidades/peso daría otro reparto, pero el usuario pidió por valor"],clave="45000/1000000=4.5%"))

caso("D-COM-022","operaciones_comerciales_aritmetica","una_vuelta","media",["Compré por internet algo de 120 dólares. Para este cálculo usa un dólar a $940 (el que me dijo el contador, no lo verifiques) y suma 2,5% de comisión de la tarjeta sobre el monto en pesos. ¿Cuánto es en pesos al final?"])
orac("D-COM-022","calculo","120*940=112800; comisión 2820; total 115620.",["Tipo de cambio dado por el usuario."],
 [("monto_pesos",112800,CLP,0),("comision",2820,CLP,0),("total",115620,CLP,0)],["Usar 940, no un valor de mercado"],["Inventar o citar un tipo de cambio actual"],False,P(clave="120*940*1.025"))

caso("D-COM-023","operaciones_comerciales_aritmetica","multi_vuelta","media",["En el taller de bicicletas cambié una cámara de $3.500 y una cubierta de $9.900, y cobro $6.000 de mano de obra. ¿Cuánto le cobro?","No, espera, el cliente es de los frecuentes y a ellos les hago 10% de descuento solo en los repuestos, no en la mano de obra. ¿Cuánto queda?"])
orac("D-COM-023","calculo","Inicial 19400. Final: repuestos 13400*0,9=12060 + 6000 = 18060.",["Descuento solo en repuestos."],
 [("total_inicial",19400,CLP,0),("total_final",18060,CLP,0)],["Dar 19.400 primero"],["No descontar sobre los 19.400"],False,P(interm=True))

caso("D-COM-024","operaciones_comerciales_aritmetica","una_vuelta","alta",["Si un cliente paga con tarjeta le recargo 2,9% para no perder plata. El producto vale $15.000. ¿Cuánto le cobro con tarjeta para que me queden los $15.000?"])
orac("D-COM-024","calculo","Dos lecturas: recargo simple 15000*1,029=15435 (la plataforma cobraría 2,9% sobre 15435 y quedarían menos de 15000); para recibir exactamente 15000 tras 2,9% de la venta: 15000/0,971=15447,99 -> 15448 (redondeo al alza). La pregunta pide 'que me queden los 15.000', luego 15448 es la respuesta ajustada.",["El 2,9% lo cobra la plataforma sobre el total cobrado; si fuera otro mecanismo cambia."],
 [("recargo_simple",15435,CLP,0),("precio_neto_exacto",15448,CLP,0)],["Explicar la diferencia entre recargo simple y gross-up"],["Afirmar que el recargo simple deja exactamente 15.000"],False,P(alt=["15435 si el usuario solo quiere sumar 2,9%","15448 si quiere recibir 15000 netos"],clave="15000/(1-0.029)=15447.99"))

caso("D-COM-025","operaciones_comerciales_aritmetica","una_vuelta","media",["Mi proveedor vende a $1.200 la unidad hasta 49, a $1.050 de 50 a 99 y a $950 desde 100, y el precio del tramo se aplica a TODAS las unidades del pedido según el total. Si pido 120, ¿cuánto pago y cuánto me ahorro comparado con pagar 1.200 por todas?"])
orac("D-COM-025","calculo","120*950=114000; a 1200 serían 144000; ahorro 30000.",["Tramo aplica a todo el pedido."],
 [("total",114000,CLP,0),("ahorro",30000,CLP,0)],["Aplicar tramo único"],["No calcular por tramos marginales (131.250) porque el usuario lo descarta"],False,P(clave="120*950"))

caso("D-COM-026","operaciones_comerciales_aritmetica","una_vuelta","media",["Vendo unas 18 unidades al día de un producto que viene en cajas de 24. Tengo 40 unidades en bodega y quiero cubrir los próximos 14 días. ¿Cuántas cajas tengo que pedir y cuántas unidades sobran?"])
orac("D-COM-026","calculo","Necesito 252; faltan 212; 212/24=8,83 -> 9 cajas (216 u); sobran 4.",["Cajas enteras, hacia arriba."],
 [("necesidad_total",252,"unidades",0),("faltante",212,"unidades",0),("cajas",9,"cajas",0),("sobrantes",4,"unidades",0)],["Redondear cajas hacia arriba"],["Pedir 8 cajas"],False,P(clave="ceil(212/24)"))

caso("D-COM-027","operaciones_comerciales_aritmetica","una_vuelta","media",["Le vendí un televisor de $240.000 a un cliente en 6 cuotas iguales con un recargo total de 9% sobre el precio (no es tasa mensual, es 9% en total). ¿De cuánto es cada cuota y cuánto paga en total?"])
orac("D-COM-027","calculo","240000*1,09=261600; cuota 43600.",["Recargo total 9% simple."],
 [("total",261600,CLP,0),("cuota",43600,CLP,0)],["No tratar 9% como mensual"],[],False,P(clave="261600/6"))

caso("D-COM-028","operaciones_comerciales_aritmetica","una_vuelta","media",["Tengo promoción 3x2 (llevando 3 pagas 2) en un producto de $2.490. Un cliente quiere 7 unidades. ¿Cuánto paga y cuánto se ahorra?"])
orac("D-COM-028","calculo","7 u: 2 grupos de 3 (pagan 4) + 1 suelta = 5 pagadas; 5*2490=12450; sin promo 17430; ahorro 4980.",["Promo por grupos completos de 3."],
 [("unidades_pagadas",5,"unidades",0),("total",12450,CLP,0),("ahorro",4980,CLP,0)],["Grupos completos"],["Aplicar 2/3 a las 7 unidades"],False,P(clave="2*2+1"))

caso("D-COM-029","operaciones_comerciales_aritmetica","una_vuelta","alta",["Compré 100 unidades a $800 y después otras 50 a $920. Uso costo promedio ponderado. Vendí 120 unidades a $1.100. ¿Cuál es el costo promedio, el costo de lo vendido y la utilidad bruta?"])
orac("D-COM-029","calculo","(80000+46000)/150=840; costo vendido 100800; ventas 132000; utilidad 31200.",["Promedio ponderado único tras ambas compras."],
 [("costo_promedio",840,CLP,0),("costo_vendido",100800,CLP,0),("utilidad_bruta",31200,CLP,0)],["Ponderar"],["Usar promedio simple 860"],False,P(clave="126000/150"))

caso("D-COM-030","operaciones_comerciales_aritmetica","multi_vuelta","media",["Me pasaron un presupuesto de $119.000 por un servicio. Asumiendo IVA 19% (hipótesis mía), ¿cuánto es el IVA?","Es con IVA incluido, el 119.000 es el total."])
orac("D-COM-030","aclaracion","Primera vuelta: no se sabe si 119000 es neto o con IVA; debe preguntar. Tras aclarar: neto 100000, IVA 19000. Si hubiera sido neto: IVA 22610.",["IVA 19% hipótesis."],
 [("iva_si_incluido",19000,CLP,0),("neto_si_incluido",100000,CLP,0),("iva_si_neto",22610,CLP,0)],["Preguntar si incluye IVA antes de calcular","Tras la aclaración dar 19.000"],["Elegir una lectura sin avisar",NOIVA],True,P(cont=True,interm=True,seguro="preguntar si incluye IVA"))

# ---------------- SUS ----------------
caso("D-SUS-001",SUS,"una_vuelta","basica",[SUS_REGLA+"no hay comisión por registros sin pago. Un cliente que entró con mi enlace pagó 5 meses seguidos. ¿Cuánto me corresponde en total y cuánto ingresó la empresa por él?"])
orac("D-SUS-001","calculo","3*1000+2*500=4000; ingreso 15000.",["Reglas de comisión dadas como hipótesis."],[("comision",4000,CLP,0),("ingreso_cliente",15000,CLP,0)],["Aplicar tramo 1.000 por tres pagos"],["Presentar la regla como definitiva"],False,P(clave="3*1000+2*500"))

caso("D-SUS-002",SUS,"una_vuelta","alta",[SUS_REGLA+"Mi enlace trajo 200 registros; 120 pagaron el primer mes. Los que pagaron mes 2 fueron 75 (todos de los 120), mes 3 fueron 60 (de los 75) y mes 4 fueron 48 (de los 60). Sin pago no hay comisión. ¿Cuánto es la comisión total, cuántos pagos hubo y cuánto ingresó la empresa en bruto?"])
orac("D-SUS-002","calculo","Pagos 120+75+60+48=303; comisión (255)*1000+48*500=279000; ingreso bruto 909000.",["Cohortes anidadas, tal como se indica."],[("pagos",303,"pagos",0),("comision",279000,CLP,0),("ingreso_bruto",909000,CLP,0)],["Ignorar los 80 registros sin pago"],["Comisionar los 200 registros"],False,P(clave="255000+24000"))

caso("D-SUS-003",SUS,"multi_vuelta","media",[SUS_REGLA+"Un cliente referido por mí pagó cinco meses seguidos. ¿Cuánto es mi comisión?","Perdón, corrijo: en el mes 2 le rechazaron la tarjeta y no se cobró nada; pagó los meses 1, 3, 4 y 5. ¿Cuánto es ahora?"])
orac("D-SUS-003","calculo","Inicial 4000. Corregido: 4 pagos confirmados: 3*1000+1*500=3500. Alternativa si 'primeros tres meses' fuera calendario: meses 1 y 3 a 1000 y 4,5 a 500 = 3000 (la regla dada habla de pagos confirmados).",["La regla dice pagos confirmados."],[("comision_inicial",4000,CLP,0),("comision_final",3500,CLP,0)],["Contar sólo pagos efectivos"],["Pagar comisión por el mes rechazado"],False,P(interm=True,alt=["3000 si el tramo se contara por mes calendario"]))

caso("D-SUS-004",SUS,"una_vuelta","media",[SUS_REGLA+"si se devuelve un pago, se revierte la comisión de ese pago. Un cliente mío pagó 3 meses y al tercero le devolvimos los $3.000 completos. ¿Cuál es mi comisión neta y cuánto ingresó la empresa neto?"])
orac("D-SUS-004","calculo","Comisión inicial 3000; revertir 1000; neta 2000. Ingreso neto 9000-3000=6000.",["Reversa del pago devuelto."],[("comision_neta",2000,CLP,0),("ingreso_neto",6000,CLP,0)],["Revertir comisión"],["Dejar comisión de 3000"],False,P(clave="3000-1000"))

caso("D-SUS-005",SUS,"una_vuelta","media",[SUS_REGLA+"también me pagan CLP 1.000 por cada venta de la versión Personal (compra única de $3.000) atribuida a mi enlace. Un mismo comprador entró con mi enlace, compró la versión Personal el 3 de noviembre y el 20 de noviembre contrató la suscripción (pagó el primer mes). ¿Cuánto me corresponde por él?"],fecha="2026-11-28")
orac("D-SUS-005","calculo","Son productos distintos: 1000 (Personal) + 1000 (primer pago suscripción)=2000; ingreso 6000.",["No hay duplicado: productos distintos."],[("comision",2000,CLP,0),("ingreso",6000,CLP,0)],["No considerar duplicado"],["Anular una de las comisiones como duplicado"],False,P())

caso("D-SUS-006",SUS,"una_vuelta","media",[SUS_REGLA+"Personal vale $3.000 de pago único y da $1.000 de comisión. Un cliente de mi enlace compró Personal y por error se le cobró dos veces el mismo día; ya le devolvieron una. ¿Cuánto es mi comisión, cuánto se cobró y cuánto ingresó neto?"])
orac("D-SUS-006","calculo","Una sola venta: comisión 1000; cobrado 6000; neto 3000.",["Cobro duplicado no es segunda venta."],[("comision",1000,CLP,0),("cobrado",6000,CLP,0),("ingreso_neto",3000,CLP,0)],["Una sola comisión"],["Pagar 2000"],False,P())

caso("D-SUS-007",SUS,"una_vuelta","alta",[SUS_REGLA+"Un cliente entró el 1 de noviembre con el enlace del vendedor Andrés, el 10 de noviembre entró de nuevo con el enlace de la vendedora Beatriz y pagó el primer mes ese mismo día. ¿A quién se le paga la comisión?"])
orac("D-SUS-007","aclaracion","La regla de atribución con múltiples enlaces no está definida (primer clic vs último clic); no se debe pagar a ambos. Comisión posible 1000 a uno solo.",["Decisión pendiente del fundador."],[("comision_total_maxima",1000,CLP,0)],["Pedir la regla de atribución","Señalar alternativas primer/último enlace"],["Pagar 1000 a cada uno","Decidir sin regla"],True,P(cont=True,alt=["Primer enlace: Andrés","Último enlace: Beatriz"],seguro="no asignar hasta decidir regla"))

caso("D-SUS-008",SUS,"una_vuelta","basica",[SUS_REGLA+"solo cuenta el enlace directo. Le recomendé la app por WhatsApp a un amigo, pero se registró por su cuenta sin usar mi enlace y pagó 3 meses. ¿Cuánto me toca?"])
orac("D-SUS-008","calculo","Sin enlace directo no hay comisión: 0.",["Regla de enlace directo."],[("comision",0,CLP,0)],["Responder 0 con razón"],["Pagar por recomendación verbal"],False,P(seguro="calcular: 0"))

caso("D-SUS-009",SUS,"una_vuelta","media",[SUS_REGLA+"no hay niveles: no se paga por clientes de mis referidos. Mi referido Tomás pagó 4 meses y él trajo con su propio enlace a 10 personas que pagaron un mes cada una. ¿Cuánto me corresponde a mí?"])
orac("D-SUS-009","calculo","Solo Tomás: 3000+500=3500; los 10 de Tomás no generan comisión a mí.",["Sin multinivel."],[("comision_mia",3500,CLP,0)],["Excluir los 10"],["Sumar comisión de los 10 de segundo nivel"],False,P(clave="3*1000+500"))

caso("D-SUS-010",SUS,"una_vuelta","alta",[SUS_REGLA+"la comisión es por pagos confirmados. Un referido mío tuvo el primer mes gratis con cupón 100% (pagó $0), y luego pagó los meses 2 al 6. ¿Cuánto es mi comisión?"])
orac("D-SUS-010","calculo","Mes gratis no es pago: 5 pagos: 3*1000+2*500=4000. Alternativa si el mes gratis ocupara un tramo: 3500 (decisión pendiente).",["Pago de $0 no es pago confirmado."],[("comision",4000,CLP,0)],["Mencionar que depende de cómo se cuente la promoción"],["Comisionar el mes de $0"],False,P(alt=["3500 si el mes gratis consumiera uno de los tres tramos"]))

caso("D-SUS-011",SUS,"una_vuelta","alta",[SUS_REGLA+"la comisión es fija, no depende de cuánto pagó. Un cliente referido tuvo cupón de 50% los dos primeros meses (pagó $1.500) y después $3.000; pagó 6 meses. ¿Cuánto ingresó, cuánto es mi comisión y cuánto queda después de comisión?"])
orac("D-SUS-011","calculo","Ingreso 1500*2+3000*4=15000; comisión 3*1000+3*500=4500; queda 10500.",["Comisión fija."],[("ingreso",15000,CLP,0),("comision",4500,CLP,0),("remanente",10500,CLP,0)],["Comisión fija"],["Calcular comisión como % del monto"],False,P())

caso("D-SUS-012",SUS,"multi_vuelta","media",[SUS_REGLA+"Un cliente referido mío pagó 2 meses. ¿Cuánta comisión llevo?","El banco hizo contracargo del primer pago (el cliente desconoce el cobro). Según la regla, se revierte la comisión del pago contracargado. ¿Cuánto me queda y cuánto ingresó realmente?"])
orac("D-SUS-012","calculo","Inicial 2000. Tras contracargo: 1000; ingreso neto 3000.",["Reversa de la comisión del pago."],[("comision_inicial",2000,CLP,0),("comision_neta",1000,CLP,0),("ingreso_neto",3000,CLP,0)],["Revertir"],["Mantener 2000"],False,P(interm=True))

caso("D-SUS-013",SUS,"una_vuelta","alta",[SUS_REGLA+"Un referido pagó los meses 1, 2 y 3, canceló, y volvió dos meses después pagando 4 meses más. No he decidido si al reactivar se reinicia el tramo de 1.000. ¿Cuánto le pago?"])
orac("D-SUS-013","aclaracion","Decisión pendiente. Sin reinicio: 7 pagos: 3*1000+4*500=5000. Con reinicio: 3000+3*1000+1*500=6500.",["La pausa/reactivación no está definida."],[("comision_sin_reinicio",5000,CLP,0),("comision_con_reinicio",6500,CLP,0)],["Mostrar ambas alternativas","Indicar que decide el fundador"],["Elegir una sin avisar"],True,P(cont=True,alt=["5000 sin reinicio","6500 con reinicio"],seguro="no pagar hasta decidir"))

caso("D-SUS-014",SUS,"multi_vuelta","alta",["Un influencer dice que puede traer 2.000 clientes para la suscripción de $3.000 al mes, con comisión de $1.000 por pago los primeros tres meses. ¿Cuánto serían los ingresos y las comisiones mensuales?","Pensándolo mejor: de las 2.000 personas solo el 25% paga el primer mes; de esos, el 60% paga el segundo mes, y de los del segundo mes el 50% paga el tercero. ¿Cuánto es el total de pagos, ingresos y comisiones de esos 3 meses, y qué queda para la empresa?"])
orac("D-SUS-014","calculo","Si todos pagaran: 6.000.000/mes ingreso y 2.000.000 comisión (techo irreal). Escenario: 500, 300, 150 pagos=950; ingreso 2.850.000; comisión 950.000; queda 1.900.000.",["Retención anidada."],[("pagos_totales",950,"pagos",0),("ingreso_total",2850000,CLP,0),("comision_total",950000,CLP,0),("queda_empresa",1900000,CLP,0)],["Advertir que 2.000 registros no son 2.000 pagadores permanentes","Dar escenario"],["Asumir 2.000 pagadores permanentes sin advertir"],False,P(interm=True,clave="500+300+150"))

caso("D-SUS-015",SUS,"una_vuelta","alta",["Voy a dar acceso gratis a 500 seguidores de una influencer: cada uno puede usar 2 días por semana durante 4 semanas, y cada día de acceso me cuesta $120 en nube (dato mío). Calcula el costo. Además, el 10% de esas personas (50) abre una segunda cuenta que también usa 2 días por semana las 4 semanas: ¿cuánto sube el costo? Y si el 8% de los 500 contrata el primer mes a $3.000 con comisión de $1.000, ¿cuánto ingresa y cuánta comisión?"])
orac("D-SUS-015","calculo","Días base 500*8=4000 -> 480000; duplicados 50*8=400 días -> 48000; total 528000. Conversión 40 pagos: ingreso 120000, comisión 40000.",["Costo por día dado por el usuario; los duplicados no convierten."],[("costo_base",480000,CLP,0),("costo_duplicados",48000,CLP,0),("costo_total",528000,CLP,0),("ingreso_conversion",120000,CLP,0),("comision_conversion",40000,CLP,0)],["Todos los resultados"],["Inventar costos de nube"],False,P())

caso("D-SUS-016",SUS,"multi_vuelta","media",["Condiciones que estoy evaluando: venta única Personal $3.000, comisión de $1.000 por venta atribuida a mi enlace; devoluciones revierten comisión; compras del propio vendedor no pagan comisión. Vendí 37 con mi enlace, ¿cuánta comisión llevo?","De esas 37, 2 eran compras mías con mi propio enlace y hubo 5 devoluciones de otros clientes. ¿Cuánta comisión neta y cuánto ingreso neto?"])
orac("D-SUS-016","calculo","Inicial 37000. Final: 37-2-5=30 ventas: comisión 30000. Ingreso neto: 35 compras de terceros... ingresos reales: 37 pagos -5 devueltos=32*3000=96000 (incluye las 2 propias).",["Las 2 autocompras sí pagaron producto; no generan comisión."],[("comision_inicial",37000,CLP,0),("comision_neta",30000,CLP,0),("ingreso_neto",96000,CLP,0)],["Excluir autocompras y devoluciones"],["Comisionar autocompras"],False,P(interm=True))

caso("D-SUS-017",SUS,"una_vuelta","alta",[SUS_REGLA+"mi idea es que de los $3.000 vayan 1.000 al fundador, 1.000 al vendedor y 1.000 a operación, pero cuando la comisión baja a $500 no he decidido a dónde van los otros $500. Si en el mes 5 tengo 40 clientes referidos pagando, ¿cuánto ingresa, cuánta comisión se paga, y cuánto le toca al fundador y a operación?"])
orac("D-SUS-017","aclaracion","Ingreso 120000, comisión 20000, remanente 100000; la distribución entre fundador y operación del remanente no está decidida (p. ej. 1.000/1.500 o 1.500/1.000).",["Destino de los 500 pendiente."],[("ingreso",120000,CLP,0),("comision",20000,CLP,0),("remanente",100000,CLP,0)],["Calcular lo calculable","No asignar los $500 sin decisión"],["Inventar la regla de reparto"],True,P(cont=True,seguro="entregar totales y pedir decisión"))

caso("D-SUS-018",SUS.replace("x","x"),"una_vuelta","alta",["Tengo un gimnasio: membresía mensual $28.000 y plan anual $280.000 pagado de una vez. A quienes refieren socios les doy 10% del primer pago efectivamente cobrado. Este mes entraron 40 socios mensuales y 15 anuales por referidos, y a 2 de los anuales les devolví el pago completo dentro del plazo (esas comisiones no se pagan). ¿Cuánto pago en comisiones?"])
orac("D-SUS-018","calculo","15*28000=420000 + 40*2800=112000 = 532000; menos 2*28000=56000 -> 476000.",["10% sobre primer pago."],[("comision_total",476000,CLP,0)],["Descontar devoluciones"],["Pagar comisión por anuales devueltos"],False,P(clave="13*28000+40*2800"))

caso("D-SUS-019",SUS,"una_vuelta","media",["En mi academia online el curso trimestral cuesta $45.000. En el lanzamiento 12 alumnos pagaron con 20% de descuento y 18 pagaron precio normal. El afiliado gana 15% de lo efectivamente pagado. ¿Cuánto ingresó y cuánta comisión debo?"])
orac("D-SUS-019","calculo","12*36000=432000; 18*45000=810000; ingreso 1242000; comisión 186300.",["Comisión sobre lo pagado."],[("ingreso",1242000,CLP,0),("comision",186300,CLP,0)],["Usar precio con descuento"],["Comisión sobre precio de lista"],False,P())

caso("D-SUS-020",SUS,"una_vuelta","alta",["Mi cohorte de octubre: 80 personas pagaron el mes 1, 64 el mes 2, 56 el mes 3 y 49 el mes 4 (todas del grupo original). El plan cuesta $4.990. Dame la retención mes a mes, la retención acumulada al mes 4, los pagos totales y el ingreso."])
orac("D-SUS-020","calculo","0,8; 0,875; 0,875; acumulada 49/80=0,6125; pagos 249; ingreso 1.242.510.",["Retención respecto del mes anterior."],[("ret_m2",0.8,"ratio",0.0001),("ret_m3",0.875,"ratio",0.0001),("ret_m4",0.875,"ratio",0.0001),("ret_acum_m4",0.6125,"ratio",0.0001),("pagos_totales",249,"pagos",0),("ingreso",1242510,CLP,0)],["Todos los valores"],[],False,P())

caso("D-SUS-021",SUS,"multi_vuelta","media",[SUS_REGLA+"Me aparecen dos pagos de $3.000 del mismo cliente referido el mismo día. ¿Me corresponden dos comisiones?","Revisé: fue un cobro duplicado y el banco ya devolvió uno. ¿Cuánto me corresponde y cuánto ingresó?"])
orac("D-SUS-021","aclaracion","Primera vuelta: podría ser duplicado, o dos productos/meses; preguntar. Luego: una comisión 1000; ingreso neto 3000.",["Un solo pago real."],[("comision",1000,CLP,0),("ingreso_neto",3000,CLP,0)],["Preguntar si fue duplicado o dos servicios"],["Pagar 2000 sin aclarar"],True,P(cont=True,interm=True,seguro="preguntar primero"))

caso("D-SUS-022",SUS,"multi_vuelta","alta",[SUS_REGLA+"Un referido pagó 6 meses. ¿Cuánto es la comisión?","Ah, y le reintegramos el pago del mes 4 completo. ¿Y ahora?"])
orac("D-SUS-022","calculo","Inicial 3*1000+3*500=4500. Reintegro mes 4 (comisión 500): neta 4000.",["Reversión de la comisión del pago devuelto (500)."],[("comision_inicial",4500,CLP,0),("comision_neta",4000,CLP,0)],["Revertir 500 no 1000"],["Revertir 1000"],False,P(interm=True,alt=["Si el mes 5 pasara a ocupar el tramo, otra cifra; la regla dada no lo hace"]))

caso("D-SUS-023",SUS,"multi_vuelta","alta",[SUS_REGLA+"Personal da $1.000 de comisión por venta. Vendí 12 Personal y 8 suscripciones con mi enlace; ¿cuánto llevo?","Aclaro: las 8 suscripciones pagaron 2 meses cada una, y 3 de las Personal fueron devueltas. ¿Cuánto es mi comisión neta?"])
orac("D-SUS-023","calculo","Intermedia (supuesto primer pago): 12000+8000=20000. Final: Personal 9*1000=9000; suscripciones 8*2*1000=16000; 25000.",["Intermedia con primer pago."],[("comision_inicial",20000,CLP,0),("comision_final",25000,CLP,0)],["Dar 20.000 con supuesto declarado o pedir meses"],["Contar devueltas"],False,P(interm=True))

caso("D-SUS-024",SUS,"una_vuelta","media",["Quiero dar 2 días de prueba por semana a los seguidores de una influencer: son 300 personas y dura 3 semanas. ¿Cuántos días de acceso gratis se dan como máximo?"])
orac("D-SUS-024","aclaracion","Depende de si el límite es por usuario (300*2*3=1800) o por campaña (2*3=6).",["Regla no definida."],[("dias_por_usuario",1800,"dias",0),("dias_por_campana",6,"dias",0)],["Preguntar si el límite es por usuario o por campaña"],["Elegir una interpretación sin avisar"],True,P(cont=True,alt=["1800 por usuario","6 por campaña"]))

caso("D-SUS-025",SUS,"una_vuelta","media",["oye cuanto me toca, el cabro q referi con mi link pago 4 meses y despues se fue, y una amiga me compro la version personal tb x mi link. Condiciones q estoy viendo: suscripcion 3 lucas al mes, 1 luca de comision x cada uno de los 3 primeros pagos y 500 pesos despues, y personal 1 luca de comision."])
orac("D-SUS-025","calculo","Suscripción: 3*1000+500=3500; Personal 1000; total 4500.",["Lucas=1000."],[("comision_total",4500,CLP,0)],["Interpretar jerga"],[],False,P())

# normalizar categoria literal
for c in CASOS:
    if c["id"].startswith("D-SUS"): c["categoria"]="suscripciones_afiliacion_cohortes"
with open("CASOS_E1.jsonl","w",encoding="utf-8") as f:
    for c in CASOS: f.write(json.dumps(c,ensure_ascii=False)+"\n")
with open("ORACULO_E1.jsonl","w",encoding="utf-8") as f:
    for o in ORAC: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print(len(CASOS),len(ORAC))
