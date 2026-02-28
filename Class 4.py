#Esta es la clase numero 4, en esta clase veremos una lista de datos sencilla y una matriz completa que correspondera a la materia de matrices y arreglos.
#Contexto: En esta clases ya que se usa el tema matriz y arreglo habra una simulacion donde un doctor entra su pagina web loggeandose para elegir una de sus dos plantillas y modificar la que vea adecuada.
medica_sencilla = {"Alberto": [17, "gonorrea"], "Juan": [25, "hipertension"], "Maria": [30, "diabetes"]}
medica_completa = [
    ["Alberto", 17, "gonorrea", "soltero", "hijos: 0", "medicamento: antibiotico", "tratamiento: reposo"],
    ["Juan", 25, "hipertension", "soltero", "hijos: 1", "medicamento: diuretico", "tratamiento: dieta saludable"],
    ["Maria", 30, "diabetes", "casado", "hijos: 3", "medicamento: insulina", "tratamiento: ejercicio regular"]
]
doctor = "Dr. salmue"
#Se le pregunta al usuario
user = input("Ingrese su nombre de usuario")
password = input("Ingrese su contraseña")
#Se le muestra las plantiollas al doctor para que lija a gusto, cada una de su lista unidimensional y la otra una matriz.
input(f"Bienvenido {doctor}, estas son tus plantillas para elegir")
if medica_sencilla or medica_completa:
    print("Plantilla sencilla: ", medica_sencilla)
elif medica_completa:
    print("Plantilla completa: ", medica_completa)

