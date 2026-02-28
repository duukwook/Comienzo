#Pondre cada clase de mi estudio basico sobre phyton, para verificar lo aprendido. Pero buscando inovar yendo mas alla de lo sencillo.
#La clase uno lo que se vio fue el print, el input y las variables, ademas de los tipos de datos.
#Contexto: Una tienda de mascota esta regalando un pug e implica datos de la persona para poder adoptarlo para saber que estara bien.

print("Bienvenido a shopet, queremos ofrecerles un pug recien llegado sin pago solo compromiso")
nombre = input("¿cual es su nombre?")
edad = input(f"hola {nombre}, ¿podrias indicarnos su edad?, porfavor")
direccion = input(f"{nombre}porfavor podrias indicarnos su localidad?")
jugetes_comida = input ("¿Que regalito le compraria a su nuevo amigo o quiere comidita? ")
print("Que generoso con este perruno y por ultimo")
nombre_perro = input("¿como le gustaria llamar a su nuevo amigo?")
datos = (nombre, edad, direccion, jugetes_comida, nombre_perro) 
print(f"Ya estamos listo entonces estos son sus datos: {datos}")
print(f"Muchas gracias acoger a {nombre_perro}, cuidelo mucho {nombre}")
print("QUE TENGAN UN FELIZ DIA")