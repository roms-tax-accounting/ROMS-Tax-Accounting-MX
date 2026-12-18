# Textos de enero 2027 para Instagram/Facebook (ig) y LinkedIn (li = perfil de Odet, lip = página de ROMS).
# Uso: python3 enero-2027-textos.py  -> escribe enero-2027-textos.json
import json, os
AG = "https://roms-tax-accounting.github.io/ROMS-Tax-Accounting-MX/agendar/"
P = []
def add(**k): P.append(k)

add(id="ene-01-feliz-2027", fecha="2027-01-01", tipo="post", tema="Claro", formato="Post",
 titulo="Feliz 2027: que tus números te ayuden a crecer", carrusel=None,
 diseno='"Feliz 2027" con la palabra 2027 en rojo, frase sobre crecer con estrategia fiscal, control y decisiones con información; ilustración tenue de amanecer.',
 ig="""Feliz 2027.

Empieza un año con muchos cambios: nuevo salario mínimo, jornada de 46 horas, reforma fiscal y obligaciones nuevas para los negocios. Este mes te los voy a explicar uno por uno, en corto y con ejemplos.

Mi propósito es el mismo de siempre: que tus números no sean un dolor de cabeza, sino una herramienta para tomar mejores decisiones y hacer crecer tu negocio.

Gracias por confiar en mí. Si necesitas algo, escríbeme; te respondo personalmente.

#Feliz2027 #EstrategiaFiscal #Emprendedores #ContadorLeón #LeónGuanajuato""",
 li="""Feliz 2027.

Este año arranca con varios cambios que tocan a casi cualquier negocio: nuevo salario mínimo, jornada máxima de 46 horas con registro electrónico, reforma a la Ley del ISR y un nuevo estímulo para regularizar adeudos con el SAT.

Durante enero publicaré cada tema por separado, con su fundamento y lo que conviene revisar.

Mi propósito para este año: que la contabilidad y la estrategia fiscal de mis clientes sirvan para decidir y crecer, no solo para cumplir. Gracias por la confianza en 2026.

#EstrategiaFiscal #ContabilidadEstratégica #ContadorLeón""",
 lip="""Feliz 2027 de parte de ROMS | Tax & Accounting MX.

Este año arranca con varios cambios que tocan a casi cualquier negocio: nuevo salario mínimo, jornada máxima de 46 horas con registro electrónico, reforma a la Ley del ISR y un nuevo estímulo para regularizar adeudos con el SAT.

Durante enero publicaremos cada tema por separado, con su fundamento y lo que conviene revisar.

Nuestro propósito para este año: que la contabilidad y la estrategia fiscal de nuestros clientes sirvan para decidir y crecer, no solo para cumplir. Gracias por la confianza en 2026.

#EstrategiaFiscal #ContabilidadEstratégica #ContadorLeón""")

add(id="ene-04-salario-minimo", fecha="2027-01-04", tipo="post", tema="Oscuro", formato="Post",
 titulo="Salario mínimo 2027: $348.12 diarios", carrusel=None,
 diseno='Cifra grande "$348.12" con "diarios desde el 1 de enero"; +10.5% y $462.91 en la frontera norte; nota con el acuerdo de la Conasami. Ilustración tenue de cartera.',
 ig="""Desde el 1 de enero el salario mínimo general es de $348.12 diarios, 10.5% más que en 2026. En la Zona Libre de la Frontera Norte queda en $462.91.

Si tienes trabajadores que ganan el mínimo o cerca de él, actualiza su salario desde la primera nómina de enero. Si su salario cambia, también cambia su salario base de cotización ante el IMSS, y hay que avisarlo.

Ojo: el salario mínimo no es lo mismo que la UMA. La UMA se actualiza el 1 de febrero y es la que sirve para multas, exenciones y topes.

¿Quieres que revise tu nómina? Escríbeme al 479 390 0639.

#SalarioMínimo2027 #Nómina #IMSS #Patrones #ContadorLeón #LeónGuanajuato""",
 li="""El salario mínimo general para 2027 es de $348.12 diarios (+10.5%) y de $462.91 en la Zona Libre de la Frontera Norte (+5%), vigente desde el 1 de enero, según el acuerdo de la Conasami del 7 de diciembre de 2026.

Tres puntos para la primera nómina del año:
• Ningún salario diario puede quedar por debajo del nuevo mínimo de su zona.
• Si cambia el salario, cambia el salario base de cotización: la modificación se comunica al IMSS.
• Salario mínimo y UMA son distintos: la UMA 2027 la publica el INEGI en enero y rige desde el 1 de febrero.

Si quieres revisar tu nómina de enero: """ + AG + """

#SalarioMínimo #Nómina #RecursosHumanos""")

add(id="ene-06-registro-jornada", fecha="2027-01-06", tipo="post", tema="Claro", formato="Carrusel",
 titulo="Registro electrónico de jornada: lo que tu negocio necesita", carrusel="Registro electrónico de jornada 2027",
 laminas=["Portada: \"Registro electrónico de jornada: lo que tu negocio necesita\" (ícono de cronómetro).",
          "01 Obligatorio desde el 1 de enero: hora de entrada y salida de cada trabajador.",
          "02 La jornada baja a 46 horas: máximo semanal en 2027, 2 horas menos cada año hasta 40 en 2030, sin reducir sueldos.",
          "03 También es prueba: si se acuerda con el trabajador, puede servir como prueba en juicio.",
          "04 Multas de 250 a 5,000 UMA: con la UMA vigente en enero, de $29,327.50 a $586,550 (art. 994, fr. IV Bis LFT).",
          "Cierre: \"Que el registro y la nómina cuadren\" · Escríbeme · 479 390 0639."],
 ig="""Desde el 1 de enero de 2027 los patrones deben llevar un registro electrónico de la jornada de cada trabajador: hora de entrada y de salida.

Al mismo tiempo, la jornada máxima baja a 46 horas por semana, sin reducir sueldos ni prestaciones. No llevar el registro se sanciona con multas de 250 a 5,000 UMA.

La STPS emitirá las reglas sobre cómo llevarlo. Mientras tanto, lo práctico es usar un checador o una app que guarde entradas y salidas, y cuidar que esas horas coincidan con lo que pagas en nómina.

Si quieres revisar cómo lo llevas, escríbeme. Yo misma te atiendo.

#ReformaLaboral #Jornada46Horas #Nómina #Patrones #ContadorLeón #LeónGuanajuato""",
 li="""Desde el 1 de enero de 2027 está vigente una obligación nueva para todos los patrones: el registro electrónico de la jornada de cada trabajador (art. 132, fr. XXXIV de la LFT, reforma publicada en el DOF el 1 de mayo de 2026).

Lo esencial:
• Registrar la hora de inicio y de término de cada jornada y entregarlo a la autoridad cuando lo pida.
• La jornada máxima semanal baja de 48 a 46 horas en 2027 y llegará a 40 en 2030, sin reducir salarios ni prestaciones.
• No llevar el registro se sanciona con 250 a 5,000 UMA (art. 994, fr. IV Bis).
• La STPS emitirá las disposiciones sobre cómo debe llevarse.

Desde el punto de vista contable, el registro también es evidencia: las horas registradas deben coincidir con la nómina timbrada, incluidas las horas extra.

Si quieres revisar tu nómina con estos cambios: """ + AG + """

#ReformaLaboral #Nómina #RecursosHumanos""")

add(id="ene-07-reel", fecha="2027-01-07", tipo="reel", tema="Oscuro", formato="Reel animado",
 titulo="4 fechas para arrancar 2027", carrusel=None,
 laminas=["\"4 fechas para arrancar el año\"", "1 ene: salario mínimo de $348.12 y jornada de 46 horas", "18 ene: declaración de diciembre, IMSS e INFONAVIT", "1 feb: entra en vigor la UMA 2027", "31 mar: vence la anual de personas morales", "\"¿Te ayudo con tu calendario?\" · 479 390 0639"],
 ig="""Cuatro fechas para arrancar 2027: 1 de enero, nuevo salario mínimo y jornada de 46 horas; 18 de enero, declaración de diciembre, IMSS e INFONAVIT; 1 de febrero, nueva UMA; 31 de marzo, anual de personas morales. Guárdalo.

#CalendarioFiscal #SAT #Nómina #ContadorLeón #LeónGuanajuato""",
 li="""Cuatro fechas para arrancar 2027:

• 1 de enero: salario mínimo de $348.12 diarios y jornada máxima de 46 horas semanales.
• 18 de enero: declaraciones mensuales de diciembre, cuotas del IMSS y aportaciones del INFONAVIT del 6.º bimestre (el 17 cae en domingo).
• 1 de febrero: entra en vigor la UMA 2027, que el INEGI publica en enero.
• 31 de marzo: vence la declaración anual 2026 de personas morales.

Si quieres organizar tu calendario fiscal del año: """ + AG + """

#CalendarioFiscal #SAT #ContadorLeón""")

add(id="ene-08-resico-cuadra", fecha="2027-01-08", tipo="post", tema="Claro", formato="Post",
 titulo="RESICO: cuadra diciembre antes de declarar", carrusel=None,
 diseno='"Cuadra diciembre antes de declarar" con 3 renglones: depósito con factura, cobrado en la declaración, préstamos y traspasos con comprobante. Ilustración tenue de documento con lupa.',
 ig="""Antes de presentar tu declaración de diciembre, que vence el lunes 18 de enero, haz este ejercicio: pon lado a lado tu estado de cuenta, tus facturas y lo que vas a declarar.

En RESICO el impuesto se calcula sobre lo que efectivamente cobraste. Si un depósito de tu actividad no tiene factura o no aparece en tu declaración, el SAT lo puede ver como una discrepancia.

Los depósitos que no son ventas, como préstamos o traspasos entre tus cuentas, también cuentan: ten a la mano el contrato o el comprobante que los explique.

¿Lo revisamos juntos? Escríbeme y te respondo personalmente.

#RESICO #DiscrepanciaFiscal #DeclaraciónMensual #ContadorLeón #LeónGuanajuato""",
 li="""En RESICO el ISR se calcula sobre los ingresos efectivamente cobrados. Por eso, antes de presentar la declaración de diciembre (vence el lunes 18 de enero), recomiendo una conciliación de tres columnas: estado de cuenta, CFDI emitidos y lo declarado.

• Cada depósito de la actividad debe tener su CFDI y estar en la declaración del mes en que se cobró.
• Los depósitos que no son ingresos (préstamos, traspasos entre cuentas propias) deben poder explicarse con contrato o comprobante.
• Las facturas canceladas y sustituidas deben cuadrar con lo cobrado.

El objetivo no es pagar menos, sino evitar discrepancias entre lo que ve el SAT y lo que declaras. Si quieres revisarlo antes del 18: """ + AG + """

#RESICO #DiscrepanciaFiscal #ContadorLeón""",
 lip="""En RESICO el ISR se calcula sobre los ingresos efectivamente cobrados. Por eso, antes de presentar la declaración de diciembre (vence el lunes 18 de enero), recomendamos una conciliación de tres columnas: estado de cuenta, CFDI emitidos y lo declarado.

• Cada depósito de la actividad debe tener su CFDI y estar en la declaración del mes en que se cobró.
• Los depósitos que no son ingresos (préstamos, traspasos entre cuentas propias) deben poder explicarse con contrato o comprobante.
• Las facturas canceladas y sustituidas deben cuadrar con lo cobrado.

El objetivo no es pagar menos, sino evitar discrepancias entre lo que ve el SAT y lo que declaras. Si quieres revisarlo antes del 18: """ + AG + """

#RESICO #DiscrepanciaFiscal #ContadorLeón""")

add(id="ene-11-materialidad", fecha="2027-01-11", tipo="post", tema="Oscuro", formato="Carrusel",
 titulo="Defensa fiscal: 4 pruebas de que tus operaciones son reales", carrusel="Materialidad: 4 pruebas",
 laminas=["Portada: \"4 pruebas de que tus operaciones son reales\" (ícono de carpeta con candado).",
          "01 Un contrato o acuerdo: qué se compra, precio y plazo.",
          "02 Evidencia de que se hizo: entregables, fotos, correos, reportes, bitácoras.",
          "03 El pago por banco: transferencia o cheque al mismo proveedor que facturó.",
          "04 Un proveedor real: fuera de la lista del art. 69-B y con capacidad para darte lo que factura.",
          "Cierre: \"La factura sola no basta\" · Escríbeme · 479 390 0639."],
 ig="""Una factura no siempre es suficiente para deducir un gasto. Cuando el SAT revisa, pide demostrar que la operación existió: eso es la materialidad.

Cuatro pruebas que conviene guardar de cada proveedor importante: el contrato, la evidencia de lo entregado, el pago bancario y la certeza de que tu proveedor es real y no está en la lista del artículo 69-B.

Armar este expediente desde enero es mucho más fácil que reconstruirlo cuando llega una revisión.

Si quieres que revisemos tus proveedores, escríbeme. Yo misma te atiendo.

#DefensaFiscal #Materialidad #SAT #Deducciones #ContadorLeón #LeónGuanajuato""",
 li="""Un CFDI no basta por sí solo para sostener una deducción. En una revisión, la autoridad puede pedir que se demuestre la materialidad: que la operación realmente ocurrió.

Cuatro pruebas que recomiendo integrar en el expediente de cada proveedor relevante:
• Contrato u orden de compra con objeto, precio y plazo.
• Evidencia de la entrega o del servicio: entregables, reportes, correos, fotografías, bitácoras.
• Pago bancario a la misma persona que emitió el CFDI.
• Verificación del proveedor: que no aparezca en el listado del artículo 69-B del CFF y que tenga capacidad material para prestar lo que factura.

Integrarlo al momento de la operación cuesta poco; reconstruirlo durante una revisión cuesta mucho. Si quieres revisar tus expedientes: """ + AG + """

#DefensaFiscal #Materialidad #ContadorLeón""",
 lip="""Un CFDI no basta por sí solo para sostener una deducción. En una revisión, la autoridad puede pedir que se demuestre la materialidad: que la operación realmente ocurrió.

Cuatro pruebas que recomendamos integrar en el expediente de cada proveedor relevante:
• Contrato u orden de compra con objeto, precio y plazo.
• Evidencia de la entrega o del servicio: entregables, reportes, correos, fotografías, bitácoras.
• Pago bancario a la misma persona que emitió el CFDI.
• Verificación del proveedor: que no aparezca en el listado del artículo 69-B del CFF y que tenga capacidad material para prestar lo que factura.

Integrarlo al momento de la operación cuesta poco; reconstruirlo durante una revisión cuesta mucho. Si quieres revisar tus expedientes: """ + AG + """

#DefensaFiscal #Materialidad #ContadorLeón""")

add(id="ene-13-deducciones", fecha="2027-01-13", tipo="post", tema="Claro", formato="Carrusel",
 titulo="Deducciones personales: ¿sí van a contar en tu anual?", carrusel="Deducciones personales 2026",
 laminas=["Portada: \"¿Tus deducciones personales sí van a contar?\" (ícono de recibo).",
          "01 Factura a tu RFC: cada gasto a tu nombre.",
          "02 Pagada con tarjeta o transferencia: lo médico, dental y de hospital en efectivo no se deduce.",
          "03 Pagada en 2026: solo cuenta lo pagado del 1 de enero al 31 de diciembre de 2026.",
          "04 Dentro del tope: 5 UMA anuales o 15% de tus ingresos, lo que sea menor (colegiaturas y retiro tienen límite propio).",
          "Cierre: \"Descarga tus facturas desde hoy\" · Escríbeme · 479 390 0639."],
 ig="""En abril presentas tu declaración anual de 2026, y tus deducciones personales pueden hacer la diferencia entre pagar o tener saldo a favor. Pero solo cuentan si cumplen los requisitos.

Revisa cuatro cosas: que cada factura esté a tu RFC, que lo médico, dental y de hospital lo hayas pagado con tarjeta o transferencia, que lo hayas pagado en 2026 y que el total quede dentro del tope.

Si una factura está mal, en enero todavía hay tiempo de pedir que la corrijan. En abril ya es más difícil.

¿Quieres que las revisemos juntos? Escríbeme y te atiendo personalmente.

#DeclaraciónAnual #DeduccionesPersonales #SAT #ContadorLeón #LeónGuanajuato""",
 li="""La declaración anual de personas físicas por 2026 se presenta en abril, pero las deducciones personales se revisan mejor en enero.

Cuatro requisitos que más se pasan por alto (art. 151 LISR):
• CFDI a nombre y RFC del contribuyente (o de sus dependientes en los casos que permite la ley).
• Honorarios médicos, dentales y gastos hospitalarios pagados con tarjeta, transferencia o cheque nominativo; en efectivo no son deducibles.
• Gastos efectivamente pagados en el ejercicio 2026.
• Límite global: el menor entre 5 UMA anuales y el 15% de los ingresos totales; colegiaturas y aportaciones para el retiro tienen límites propios.

Descargar y revisar los CFDI desde ahora deja tiempo para pedir correcciones. Si quieres preparar tu anual con calma: """ + AG + """

#DeclaraciónAnual #DeduccionesPersonales #ContadorLeón""")

add(id="ene-14-reel-camara", fecha="2027-01-14", tipo="camara", tema="Oscuro (portada)", formato="Reel, Odet a cámara",
 titulo="¿Te conviene el IVA de 7% en RESICO?", carrusel=None,
 ig="""¿Estás en RESICO? Este año puedes elegir pagar tu IVA de otra forma: 7% de lo que cobras, sin restar el IVA de tus gastos. Te explico cuándo conviene y cuándo no. Si quieres hacer los números con tus datos, escríbeme.

#RESICO #IVA #ReformaFiscal2027 #ContadorLeón #LeónGuanajuato""",
 li="""En 2027 las personas en RESICO pueden optar por pagar el IVA aplicando el 7% a lo efectivamente cobrado en el mes, menos el IVA retenido, sin acreditar el IVA de gastos (Ley de Ingresos 2027).

En este video explico cómo lo analizo con mis clientes: la opción conviene cuando los gastos con IVA son bajos frente a los cobros; con gastos altos, el esquema normal suele ser mejor. Se elige con un aviso dentro de los 30 días siguientes al primer cobro del año y no se cambia durante el ejercicio.

Si quieres hacer el cálculo con tus cifras: """ + AG + """

#RESICO #IVA #ReformaFiscal2027""")

add(id="ene-15-morales-anual", fecha="2027-01-15", tipo="post", tema="Claro", formato="Post",
 titulo="Personas morales: la anual vence el 31 de marzo", carrusel=None,
 diseno='Cifra grande "31 mar" con "vence tu declaración anual de 2026"; el cierre empieza en enero; nota art. 76, fr. V LISR. Ilustración tenue de edificio.',
 ig="""Si tienes una empresa, tu declaración anual de 2026 vence el 31 de marzo de 2027. Parece lejos, pero el cierre se hace en enero.

Estas semanas son para conciliar bancos y clientes, revisar inventarios y activos fijos, calcular depreciaciones y confirmar que cada gasto que vas a deducir tenga su factura y su pago.

Llegar a marzo con la contabilidad cerrada te deja tiempo para revisar cifras con calma y tomar decisiones, en lugar de capturar a contrarreloj.

Si quieres que trabajemos tu cierre, escríbeme. Te atiendo personalmente.

#PersonasMorales #DeclaraciónAnual #CierreFiscal #ContadorLeón #LeónGuanajuato""",
 li="""Las personas morales presentan su declaración anual de 2026 a más tardar el 31 de marzo de 2027 (art. 76, fr. V LISR). Un buen cierre, sin embargo, se trabaja en enero.

Lo que reviso con mis clientes en estas semanas:
• Conciliaciones bancarias, de clientes y de proveedores al 31 de diciembre.
• Inventarios, activos fijos y depreciaciones.
• Soporte de deducciones: CFDI, pago y materialidad.
• Facturas pendientes de emitir o cancelar del ejercicio.

Cerrar en enero deja febrero y marzo para analizar las cifras, planear el ejercicio y presentar sin prisas. Si quieres trabajar tu cierre: """ + AG + """

#PersonasMorales #CierreFiscal #ContadorLeón""",
 lip="""Las personas morales presentan su declaración anual de 2026 a más tardar el 31 de marzo de 2027 (art. 76, fr. V LISR). Un buen cierre, sin embargo, se trabaja en enero.

Lo que revisamos con nuestros clientes en estas semanas:
• Conciliaciones bancarias, de clientes y de proveedores al 31 de diciembre.
• Inventarios, activos fijos y depreciaciones.
• Soporte de deducciones: CFDI, pago y materialidad.
• Facturas pendientes de emitir o cancelar del ejercicio.

Cerrar en enero deja febrero y marzo para analizar las cifras, planear el ejercicio y presentar sin prisas. Si quieres trabajar tu cierre: """ + AG + """

#PersonasMorales #CierreFiscal #ContadorLeón""")

add(id="ene-18-hoy-vence", fecha="2027-01-18", tipo="post", tema="Oscuro", formato="Post",
 titulo="Hoy vence: declaración de diciembre, IMSS e INFONAVIT", carrusel=None,
 diseno='"Hoy" grande con "vence tu declaración de diciembre"; 3 renglones: ISR, IVA y retenciones; cuotas IMSS; INFONAVIT 6.º bimestre; nota del domingo 17. Ilustración tenue de despertador.',
 ig="""Hoy, lunes 18 de enero, es el último día para presentar tu declaración mensual de diciembre: ISR, IVA y retenciones.

Si tienes trabajadores, hoy también vencen las cuotas del IMSS de diciembre y las aportaciones del INFONAVIT del sexto bimestre de 2026. El plazo normal es el día 17, pero como cayó en domingo se recorre al día hábil siguiente.

Presentar fuera de plazo genera actualizaciones y recargos, y puede afectar tu opinión de cumplimiento.

¿Te falta algo? Escríbeme y lo vemos hoy mismo.

#DeclaraciónMensual #SAT #IMSS #INFONAVIT #ContadorLeón #LeónGuanajuato""",
 li="""Recordatorio: hoy, lunes 18 de enero, vencen:
• Las declaraciones mensuales de ISR, IVA y retenciones de diciembre de 2026.
• Las cuotas obrero-patronales del IMSS de diciembre.
• Las aportaciones y amortizaciones del INFONAVIT del 6.º bimestre de 2026.

El plazo ordinario es el día 17; al caer en domingo, se recorre al siguiente día hábil (art. 12 CFF). Presentar después genera actualizaciones y recargos y puede afectar la opinión de cumplimiento.

#DeclaraciónMensual #IMSS #ContadorLeón""")

add(id="ene-20-regularizacion", fecha="2027-01-20", tipo="post", tema="Claro", formato="Carrusel",
 titulo="Regulariza tus adeudos sin multas ni recargos (estímulo 2027)", carrusel="Estímulo de regularización 2027",
 laminas=["Portada: \"Regulariza tus adeudos sin multas ni recargos\" (ícono de porcentaje).",
          "01 100% de descuento en multas, recargos y gastos de ejecución; el impuesto se paga completo.",
          "02 Adeudos de 2025 y anteriores; fuera, entre otros, quienes estén en las listas de los arts. 69-B y 69-B Bis CFF.",
          "03 Solicitud a más tardar el 31 de octubre de 2027; suspende el procedimiento de cobro.",
          "04 Pago en una sola exhibición a más tardar el 31 de diciembre de 2027.",
          "Cierre: \"¿Tienes algo pendiente con el SAT?\" · Escríbeme · 479 390 0639."],
 ig="""Si tienes adeudos con el SAT de 2025 o años anteriores, 2027 trae una oportunidad: la Ley de Ingresos incluye un estímulo de 100% en multas, recargos y gastos de ejecución.

El impuesto que debes sí se paga completo, y en una sola exhibición. La solicitud se presenta a más tardar el 31 de octubre de 2027 y el pago se hace a más tardar el 31 de diciembre.

No aplica para todos: quedan fuera, entre otros, quienes estén en las listas de los artículos 69-B y 69-B Bis del Código Fiscal.

Antes de solicitarlo, conviene calcular cuánto pagarías y revisar que tus declaraciones estén completas. Escríbeme y lo vemos juntos.

#Regularización #SAT #EstímuloFiscal #DefensaFiscal #ContadorLeón #LeónGuanajuato""",
 li="""La Ley de Ingresos de la Federación 2027 (DOF 13 de noviembre de 2026) vuelve a incluir un estímulo para regularizar adeudos fiscales:

• Reducción de 100% de multas, recargos y gastos de ejecución; la contribución omitida se paga completa y actualizada.
• Aplica a créditos de los ejercicios 2025 y anteriores, de personas físicas y morales.
• Solicitud ante el SAT a más tardar el 31 de octubre de 2027; su presentación suspende el procedimiento administrativo de ejecución.
• Pago en una sola exhibición a más tardar el 31 de diciembre de 2027, sin parcialidades ni compensación.
• Exclusiones, entre otras: contribuyentes en los listados de los artículos 69-B y 69-B Bis del CFF o con procesos penales fiscales.

Vale la pena cuantificar el adeudo con tiempo y revisar si conviene. Si quieres analizar tu caso: """ + AG + """

#EstímuloFiscal #DefensaFiscal #SAT""")

add(id="ene-21-reel", fecha="2027-01-21", tipo="reel", tema="Oscuro", formato="Reel animado",
 titulo="La cuesta de enero también es fiscal: 4 hábitos", carrusel=None,
 laminas=["\"La cuesta de enero también es fiscal\"", "01 Una cuenta solo para impuestos", "02 Aparta un porcentaje de cada cobro", "03 Paga tus declaraciones a tiempo", "04 Revisa tu flujo cada semana", "\"¿Armamos tu plan?\" · 479 390 0639"],
 ig="""Enero pesa: la declaración de diciembre, las cuotas del IMSS y los gastos del inicio de año llegan juntos. Cuatro hábitos para que los impuestos no te tomen por sorpresa. ¿Cuál ya aplicas?

#FinanzasParaNegocios #CuestaDeEnero #Emprendedores #ContadorLeón #LeónGuanajuato""",
 li="""En enero coinciden la declaración de diciembre, las cuotas del IMSS y los gastos de arranque de año. Cuatro hábitos financieros que recomiendo para que los impuestos no compitan con el flujo de operación:

• Una cuenta separada solo para impuestos.
• Apartar un porcentaje de cada cobro, según el régimen y la carga real.
• Presentar y pagar en tiempo para evitar recargos.
• Revisar el flujo de efectivo cada semana, no solo al cierre del mes.

Si quieres armar un plan para tu negocio: """ + AG + """

#FinanzasCorporativas #FlujoDeEfectivo #ContadorLeón""",
 lip="""En enero coinciden la declaración de diciembre, las cuotas del IMSS y los gastos de arranque de año. Cuatro hábitos financieros que recomendamos para que los impuestos no compitan con el flujo de operación:

• Una cuenta separada solo para impuestos.
• Apartar un porcentaje de cada cobro, según el régimen y la carga real.
• Presentar y pagar en tiempo para evitar recargos.
• Revisar el flujo de efectivo cada semana, no solo al cierre del mes.

Si quieres armar un plan para tu negocio: """ + AG + """

#FinanzasCorporativas #FlujoDeEfectivo #ContadorLeón""")

add(id="ene-22-opinion", fecha="2027-01-22", tipo="post", tema="Claro", formato="Post",
 titulo="Revisa tu opinión de cumplimiento", carrusel=None,
 diseno='"Revisa tu opinión de cumplimiento" con 3 renglones: te la piden clientes y gobierno, si sale negativa te dice qué falta, se consulta gratis; nota art. 32-D CFF. Ilustración tenue de portapapeles con palomita.',
 ig="""Un buen hábito para empezar el año: descarga tu opinión de cumplimiento del SAT.

Cada vez más clientes, y todas las dependencias de gobierno, la piden antes de contratarte. Si sale negativa, el mismo documento te dice qué declaración o adeudo está pendiente, y es mejor enterarte tú antes que tu cliente.

Se consulta gratis en el portal del SAT con tu e.firma o tu contraseña.

Si te sale negativa o no entiendes qué significa, mándamela y te digo cómo resolverla.

#OpiniónDeCumplimiento #SAT #Emprendedores #ContadorLeón #LeónGuanajuato""",
 li="""Recomendación de inicio de año: consultar la opinión de cumplimiento de obligaciones fiscales (art. 32-D CFF).

• Es requisito para contratar con dependencias de gobierno y cada vez más empresas la piden a sus proveedores.
• Si es negativa, detalla las declaraciones omitidas o los créditos pendientes que la originan.
• Se obtiene sin costo en el portal del SAT con e.firma o contraseña.

Revisarla de forma periódica evita enterarse de un incumplimiento justo cuando se necesita para cerrar un contrato. Si la tuya salió negativa: """ + AG + """

#OpiniónDeCumplimiento #SAT #ContadorLeón""")

add(id="ene-25-agenda", fecha="2027-01-25", tipo="post", tema="Oscuro", formato="Post",
 titulo="Agenda tu asesoría: ordena tus números de 2027", carrusel=None,
 diseno='"Una hora para ordenar tus números de 2027"; fiscal o contable y financiera, en persona, pago al terminar; cafetería o domicilio en León; "Agenda en el link del perfil". Ilustración tenue de taza de café. Sin precio.',
 ig="""¿Empezaste el año con dudas sobre tu régimen, tus declaraciones o tus finanzas? Agenda una asesoría conmigo.

Nos vemos en persona, en una cafetería de tu zona o en tu domicilio aquí en León, y revisamos tu caso con tus números reales: régimen, obligaciones, deducciones y cómo organizar tu flujo para el año.

El pago es al terminar la sesión. Elige el día y la hora en el link de mi perfil. Yo misma te atiendo.

#AsesoríaFiscal #FinanzasParaNegocios #Emprendedores #ContadorLeón #LeónGuanajuato""",
 li="""Doy asesoría fiscal o contable y financiera en persona, en León: en una cafetería de la zona o en el domicilio del cliente, con pago al terminar la sesión.

En una hora revisamos tu caso con tus números reales:
• Régimen y obligaciones para 2027.
• Deducciones y estrategia fiscal dentro de la ley.
• Organización del flujo de efectivo para el año.

Agenda aquí: """ + AG + """

#AsesoríaFiscal #EstrategiaFiscal #ContadorLeón""",
 lip="""En ROMS damos asesoría fiscal o contable y financiera en persona, en León: en una cafetería de la zona o en el domicilio del cliente, con pago al terminar la sesión.

En una hora revisamos tu caso con tus números reales:
• Régimen y obligaciones para 2027.
• Deducciones y estrategia fiscal dentro de la ley.
• Organización del flujo de efectivo para el año.

Agenda aquí: """ + AG + """

#AsesoríaFiscal #EstrategiaFiscal #ContadorLeón""")

add(id="ene-27-importaciones", fecha="2027-01-27", tipo="post", tema="Claro", formato="Carrusel",
 titulo="Si importas, guarda estos 4 documentos", carrusel="Importaciones: 4 documentos",
 laminas=["Portada: \"Si importas, guarda estos 4 documentos\" (ícono de barco).",
          "01 El pedimento: prueba la importación legal; sin él el SAT puede rechazar la deducción.",
          "02 El IVA de aduana: se acredita con el pedimento a tu nombre.",
          "03 La factura del proveedor: descripción, cantidad y valor iguales a lo declarado en aduana.",
          "04 El pago al extranjero: la transferencia que liga pago, factura y pedimento.",
          "Cierre: \"Que aduana, banco y contabilidad cuadren\" · Escríbeme · 479 390 0639."],
 ig="""Si compras mercancía en el extranjero, tu deducción y tu IVA dependen de los papeles que guardes.

El pedimento prueba que la mercancía entró de forma legal y es el documento con el que acreditas el IVA que pagaste en la aduana. La factura de tu proveedor y la transferencia bancaria completan la historia: qué compraste, cuánto pagaste y a quién.

Si los cuatro documentos coinciden entre sí, tu contabilidad queda blindada ante una revisión.

¿Importas y quieres ordenar tu expediente? Escríbeme. Te atiendo personalmente.

#ComercioExterior #Importaciones #IVA #ContadorLeón #LeónGuanajuato""",
 li="""En operaciones de importación, la deducción y el acreditamiento dependen de la documentación aduanera, no solo de la factura del proveedor.

Cuatro documentos que deben coincidir:
• Pedimento a nombre del importador: acredita la legal estancia de la mercancía, requisito para deducir (art. 27, fr. XIV LISR).
• IVA pagado en la importación: se acredita con el pedimento, no con un CFDI.
• Factura del proveedor extranjero con descripción, cantidad y valor consistentes con lo declarado.
• Comprobante bancario del pago al proveedor.

Una conciliación periódica entre aduana, bancos y contabilidad evita diferencias difíciles de explicar después. Si importas y quieres revisar tu expediente: """ + AG + """

#ComercioExterior #Importaciones #ContadorLeón""")

add(id="ene-28-reel-camara", fecha="2027-01-28", tipo="camara", tema="Oscuro (portada)", formato="Reel, Odet a cámara",
 titulo="Me llegó un mensaje del SAT: ¿y ahora?", carrusel=None,
 ig="""¿Te llegó un mensaje del SAT a tu buzón tributario? No lo ignores ni pagues a ciegas. Te digo los 4 pasos que sigo con mis clientes. Si recibiste algo y no sabes qué hacer, mándamelo y lo revisamos juntos.

#BuzónTributario #DefensaFiscal #SAT #ContadorLeón #LeónGuanajuato""",
 li="""Cuando un cliente recibe un mensaje del SAT en el buzón tributario, sigo cuatro pasos: abrirlo de inmediato (la notificación surte efectos aunque no se abra), identificar si es una carta invitación, un requerimiento o una resolución, contrastarlo con depósitos, CFDI y declaraciones, y responder en plazo por el medio que indica la autoridad.

Pagar o presentar una complementaria sin ese análisis suele ser un error. Si recibiste algo y quieres revisarlo: """ + AG + """

#BuzónTributario #DefensaFiscal #SAT""")

add(id="ene-29-cierre-enero", fecha="2027-01-29", tipo="post", tema="Claro", formato="Post",
 titulo="3 pendientes para cerrar enero", carrusel=None,
 diseno='"3 pendientes para cerrar el mes": facturar todo lo cobrado, complementos de pago a más tardar el 5 de febrero, conciliar banco contra facturas; nota declaración de enero el 17 de febrero. Ilustración tenue de lista con palomitas.',
 ig="""Se acaba enero. Antes de que empiece febrero, revisa tres pendientes:

Factura todo lo que cobraste en el mes. Si cobraste facturas a crédito (PPD), emite sus complementos de pago a más tardar el 5 de febrero. Y concilia tu cuenta de banco contra tus facturas, para que tu declaración de enero, que vence el miércoles 17 de febrero, salga sin sorpresas.

Diez minutos hoy te ahorran una discrepancia después.

¿Quieres que llevemos tu contabilidad mes a mes? Escríbeme y te respondo personalmente.

#CierreDeMes #Facturación #ComplementoDePago #ContadorLeón #LeónGuanajuato""",
 li="""Tres controles de cierre de mes que recomiendo hacer antes del 31 de enero:

• Emitir el CFDI de todos los cobros del mes.
• Emitir los complementos de pago de las facturas PPD cobradas en enero, a más tardar el 5 de febrero.
• Conciliar banco contra CFDI emitidos y recibidos.

Con eso, la declaración de enero (vence el miércoles 17 de febrero) se prepara sobre cifras conciliadas. Si quieres delegar tu contabilidad mensual: """ + AG + """

#CierreDeMes #Facturación #ContadorLeón""",
 lip="""Tres controles de cierre de mes que recomendamos hacer antes del 31 de enero:

• Emitir el CFDI de todos los cobros del mes.
• Emitir los complementos de pago de las facturas PPD cobradas en enero, a más tardar el 5 de febrero.
• Conciliar banco contra CFDI emitidos y recibidos.

Con eso, la declaración de enero (vence el miércoles 17 de febrero) se prepara sobre cifras conciliadas. Si quieres delegar tu contabilidad mensual: """ + AG + """

#CierreDeMes #Facturación #ContadorLeón""")

# Ajustes de voz para la página de ROMS cuando no hay versión propia
SUBS = [("Durante enero publicaré", "Durante enero publicaremos"), ("recomiendo", "recomendamos"), ("Recomendación de inicio de año", "Recomendación de inicio de año"),
        ("Lo que reviso con mis clientes", "Lo que revisamos con nuestros clientes"), ("que sigo con mis clientes", "que seguimos con nuestros clientes"),
        ("sigo cuatro pasos", "seguimos cuatro pasos"), ("cómo lo analizo con mis clientes", "cómo lo analizamos con nuestros clientes"), ("explico", "explicamos")]
for p in P:
    if 'lip' not in p:
        t = p['li']
        for a, b in SUBS: t = t.replace(a, b)
        p['lip'] = t
    for k in ('ig', 'li', 'lip'):
        assert len(p[k]) <= (2200 if k == 'ig' else 3000), (p['id'], k, len(p[k]))
        assert '$600' not in p[k]
json.dump(P, open(os.path.join(os.path.dirname(__file__), 'enero-2027-textos.json'), 'w'), ensure_ascii=False, indent=1)
print(len(P), 'piezas')
