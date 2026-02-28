#Esto lo pense desde que vi la clase numero 3, el microondas es un buen ejemplo ya que dependiendo del tiempo, comida y gusto todo puede cambiar y continuar cambiando. Yo vengo a crear un caso no tan rebuscado pero si que tenga la finalidad de mostrar el ciclo de este.
#Su tema sera: Operaciones logicas y esrtructuras de repeticion

#Haremos cada comida una variable para que dependiendo lo que escoja el usuario se le asigne a la cosinilla magica.
print("----COSINILLA MAGICA----")
nombre = input("Bienvenido a la cocinilla magica, cual es tu nombre?")
#Se buscara dictaminar de manera logica el uso de el microondas magico con el tiempo y proceso de comida.
decision = print(f"Asi que eres, {nombre}, tienes un nombre de cocinero, ¿cuentame que platillos de estos te gustarian para preparar?")
decision =  input("Estos son los platillos que tenemos y me diras cual es el que mas te interese :la lasaña, el pollo_frito , la pizza y la hamburguesa,  ¿Cual prefieres?lasaña,")
#Marcar la representacion de cada platillo
lasaña = "lasaña"
pollo_frito = "pollo_frito"
pizza = "pizza"
hamburguesa = "hamburguesa"
#Al elegir el platillo asignado sucedera cada proceso de manera incognita sin que sepa el ususario el resultado solo dandole los nummerosdecision == "lasaña":
if decision == lasaña:
    print("ecelente eleccion, la lasaña es un platillo delicioso, metamos la lasaña en la cosinilla magica")
    tiempo = input("¿Cuanto tiempo le quieres dar a la lasaña? del [0 al 100]")
    tiempo = int(tiempo)
    while tiempo < 30:
        print("¡Oh no!, ¡Tu lasaña no se cocinó lo suficiente, pero no te preocupes, sigue practicando y lo lograras!")
        tiempo = input("¿Cuanto tiempo le quieres dar a la lasaña? del [0 al 100]")
        tiempo = int(tiempo)
        tiempo < 60 and tiempo >= 30
    print("Aun le falta un poco para que sea perfecta, pero ya esta mejor, ¡Sigue practicando y lo lograras!")
    tiempo = input("¿Cuanto tiempo le quieres dar a la lasaña? del [0 al 100]")
    tiempo = int(tiempo)
    while tiempo < 60 and 100:
        print("¡Wow, ese tiempo fue impresionante!, ¡Tu lasaña esta perfecta, disfruta tu comida!")
elif decision == pollo_frito:
    print("¡Excelente elección, el pollo frito es un platillo delicioso, metamos el pollo frito en la cosinilla magica!")
    tiempo = input("¿Cuanto tiempo le quieres dar al pollo frito? del [0 al 100]")
    tiempo = int(tiempo)
    while tiempo < 20:
        print("¡Oh no!, ¡Tu pollo frito no se cocinó lo suficiente, pero no te preocupes, sigue practicando y lo lograras!")
        tiempo = input("¿Cuanto tiempo le quieres dar al pollo frito? del [0 al 100]")
        tiempo = int(tiempo)
        tiempo < 40 and tiempo >= 20
    print("Aun le falta un poco para que sea perfecto, pero ya esta mejor, ¡Sigue practicando y lo lograras!")
    tiempo = input("¿Cuanto tiempo le quieres dar al pollo frito? del [0 al 100]")
    tiempo = int(tiempo)
    while tiempo < 40 and 100:
        print("¡Wow, ese tiempo fue impresionante!, ¡Tu pollo frito esta perfecto, disfruta tu comida!")
          