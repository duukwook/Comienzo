#Este fue mi examen final
def total_votantes():
    print("Revisemos cual es el total de votantes de cada candidato, para saber su ganador")

    # Se acomulan numeros de votantes para ver al candidato asignado.
    candidato1 = int(input("¿Cuantos votos recibio el primer candidato?:"))
    candidato2 = int(input("¿Cuantos votos recibio el segundo candidato?:"))

    # Calculo de cual partido electoral tiene mas numeros
    votos_total = candidato1 + candidato2
    print(f"En total la votaciones son:{votos_total}")

    # Lógica para determinar ganador, perdedor o empate
    if candidato1 > candidato2:
        print("RESULTADO: El Candidato 1 es el GANADOR.")
        print("ESTADO: El Candidato 2 es el PERDEDOR.")

    elif candidato2 > candidato1:
        print("RESULTADO: El Candidato 2 es el GANADOR.")
        print("ESTADO: El Candidato 1 es el PERDEDOR.")

    else:
        print("RESULTADO: ¡Hay un EMPATE técnico!")
        print("Ambos candidatos tienen la misma cantidad de votos.")

# Llamar a la función para que funcione
total_votantes()