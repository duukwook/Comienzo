#Voy a generar un codigo basado en lo que aprendi en la clase numero 2
#Su tema sera :  La estructura de decision y operadores, su tema sera como una flecha toma la maxima velocidad y donde llega acertar

#Idea principal mostrar un entuciasmo hacia el usuario para que exista una motivacion a lo largo de la experiencia
print("¿¡Estas preparado para esta gran experiencia!?")
nombre = input("¡Dome tu nombre para ver que tan listo puedes estar!")
print (f"Un gusto {nombre}, vamos a ver como tiras esa flecha y a donde a ciertas")
#Asegurar que el usuario mida su confianza para ver que responderle y continue su prueba (Usar una variable con rango, y dmedir en decisiones que se le respondera
certeza = input(f"Que tan seguro estas de acertar el blanco, del 1 al 10{1 , 10}")
certeza = int(certeza)
if certeza == 10:
    print(f"¡Ese es el entuciasmo, {nombre}!, ¡Veamos si realmente llegas!")
elif certeza >= 5 and certeza < 7:
    print(f"¡Aumenta ese entuciasmo{nombre}, no te bajes tanto!, ¡Veamos si realmente llegas!")
else :
    print("¡No te rindas compañero!, ¡confio en que lo lograras!")

#Aca se dispone a tirar la flecha para ver que resultado llega
print("Comenzemos este reto, dependiendo de tu resultado te daremos un premio, ¡Vamos a tirar esa flecha!")
agarre = input("¿Cuanta potencia le daras a ese tiro? del [0 al 100]")
agarre = int(agarre)
if agarre >= 70 and agarre <= 100:
    print("¡Wow, ese tiro fue impresionante!, ¡Acertaste en el blanco y ganaste un premio de 1000 pesos!")
elif agarre >= 40 and agarre < 70:
    print("¡Buen tiro!, ¡Acertaste cerca del blanco y ganaste un premio de 500 pesos!")
elif agarre >= 20 and agarre < 40:
    print("¡No estuvo mal!, ¡Acertaste un poco lejos del blanco y ganaste un premio de 200 pesos!")
else:
    print("¡Oh no!, ¡Tu tiro fue muy débil y no acertaste el blanco, pero no te preocupes, sigue practicando y lo lograras!")
print(f"¡Gracias por participar en este reto, {nombre}!, ¡Esperamos que hayas disfrutado la experiencia y sigas practicando para mejorar tu puntería!")