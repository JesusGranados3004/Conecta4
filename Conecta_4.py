import random
import os
import time
def Menu_principal():
    print("----------------------------------")
    print("|---Escoja una de las opciones---|")
    print("|                                |")
    print("|      1. Iniciar sesión         |")
    print("|      2. Registrarse            |")
    print("|                                |")
    print("----------------------------------")
    
    opcion1 = int(input("-> "))
    return opcion1
    
def Resgistro(guardado1,guardado2):
    print("Ingrese 000 para regresar")
    num1 = input("Usuario: ")
    if(num1 == "000"):
        time.sleep(0.5)
        os.system("cls")
    else:
        guardado1.append(num1)
        guardado2.append(input("Ingrese la contraseña: "))
        time.sleep(1)
        os.system("cls")
        print("--Listo te has registrado exitosamente--")

def menu_jugador():
    print("---Seleccione una de las opciones---")
    print("------------------------------------")
    print("|                                  |")
    print("|      1. Jugador vs CPU           |")
    print("|      2. Jugador vs Jugador       |")
    print("|                                  |")
    print("------------------------------------")
    
    opc = int(input("-> "))
    return opc

def Menu_final():
    print("------------------------------------")
    print("|------seleccione una opcion-------|")
    print("|                                  |")
    print("|   1.seguir con la misma cuenta   |")
    print("|   2.Crear otra cuenta            |")
    print("|                                  |")
    print("------------------------------------")

def escojer_nombre(opci):
    match opci:
        case 1:
            nombre1 = input("Ingrese un nombre: ")
            nombre2 = "Bot"
        case 2:
            nombre1 = input("Ingrese un nombre para el jugador 1: ")
            nombre2 = input("Ingrese un nombre para el jugador 2: ")
        case _:
            return "----Opción inválida----"
    return nombre1, nombre2

def ValorTablero(filas,columnas):
    for i in range(filas):
        fila = []
        for j in range(columnas):
            fila.append(0)
        tablero.append(fila)
        

def MostrarTablero():
    for fila in tablero:
        print("|", end=" ")
        for celda in fila:
            if celda == 0:
                print(".", end=" | ")
            else:
                print(celda, end=" | ")
        print()


        print("-" * (columnas * 4 + 1))
    
    for i in range(1,columnas + 1):
        if i == 1:
            print(" ",i, end="   ")
        else:
            print(i, end="   ")
    print()

def insertar_ficha(tablero, columna, ficha):
    for i in range(len(tablero) - 1, -1, -1):
        if tablero[i][columna] == 0:
            tablero[i][columna] = ficha
            return True
    return False 

def verificar_horizontal(tablero, ficha):
    for fila in range(filas):
        for columna in range(columnas - 3):
            if (tablero[fila][columna] == ficha and
                tablero[fila][columna + 1] == ficha and
                tablero[fila][columna + 2] == ficha and
                tablero[fila][columna + 3] == ficha):
                    return False
    return True

def verificar_vertical(tablero, ficha):
    for columna in range(columnas):
        for fila in range(filas - 3):
            if (tablero[fila][columna] == ficha and
                tablero[fila + 1][columna] == ficha and
                tablero[fila + 2][columna] == ficha and
                tablero[fila + 3][columna] == ficha):
                return False
    return True

def verificar_diagonal_positiva(tablero, ficha):
    for fila in range(3, filas):
        for columna in range(columnas - 3):
            if (tablero[fila][columna] == ficha and
                tablero[fila - 1][columna + 1] == ficha and
                tablero[fila - 2][columna + 2] == ficha and
                tablero[fila - 3][columna + 3] == ficha):
                return False
    return True

def verificar_diagonal_negativa(tablero, ficha):
    for fila in range(filas - 3):
        for columna in range(columnas - 3):
            if (tablero[fila][columna] == ficha and
                tablero[fila + 1][columna + 1] == ficha and
                tablero[fila + 2][columna + 2] == ficha and
                tablero[fila + 3][columna + 3] == ficha):
                return False
    return True


guardado1 = []
guardado2 = []
principal = True
while(principal):
    empezar = True
    cuenta=1
    numcuenta=0
    while(empezar):
        opcion2 = Menu_principal()
        time.sleep(2)
        os.system("cls")
        match opcion2:
            case 1:
                intentos=0
                encontrado = False
                while intentos < 3 and not encontrado:
                    print("Ingrese 000 para regresar")
                    num1 = input("Usuario: ")
                    if(num1 == "000"):
                        time.sleep(1)
                        os.system("cls")
                        break
                    n1 = input("Contraseña: ")
                    time.sleep(2)
                    os.system("cls")
                    for cuenta in range(0,len(guardado1),1):
                        if num1 == guardado1[cuenta] and n1 == guardado2[cuenta]:
                            print("Bienvenido")
                            time.sleep(2)
                            os.system("cls")
                            encontrado = True
                            empezar = False
                            break          
                    if not encontrado:
                        intentos+=1
                        if intentos < 3:
                            print("Vuelva a intentarlo")
                            time.sleep(2)
                            os.system("cls")
                        else:
                            print("Cuenta bloqueada o no te has registrado")
                            time.sleep(2)
                            os.system("cls")
                            
            case 2:
                Resgistro(guardado1,guardado2)
                
                time.sleep(2)
                os.system("cls")
            case _:
                print("Intente de nuevo")
                time.sleep(2)
                os.system("cls")

    filas = 6
    columnas = 7
    tablero = []
    salir = True

    while(salir):
        opc1 = menu_jugador()
        time.sleep(2)
        os.system("cls")
        
        match opc1:
            case 1:
                jugador_1 = 1
                jugador_2 = 2

                nombre1,nombre2 = escojer_nombre(opc1)
                time.sleep(2)
                os.system("cls")
                turno = random.randint(jugador_1,jugador_2)
                ganador = True
                contador_ficha = 0

                ValorTablero(filas,columnas)

                while ganador:
                    MostrarTablero()
                    if(turno == jugador_1):
                        columna = int(input(f"\nJugador {turno}, elige una columna (1-{columnas}): "))
                        columna-=1
                        time.sleep(2)
                        os.system("cls")
                    else:
                        columna = random.randint(1,7)
                        print(f"\nJugador {turno}, elige una columna (1-{columnas}): {columna}")
                        time.sleep(2)
                        os.system("cls")
                        columna-=1

                    if(columna < 0 or columna > 6):
                        print(f"Columna inválida. Debe estar entre 1 y {columnas}")
                        time.sleep(2)
                        os.system("cls")
                    else:
                        espacio = False
                        for fila in range(filas):
                            if tablero[fila][columna] == 0:
                                espacio = True
                                break
                        if espacio:
                            if(turno == jugador_1):
                                ficha = "X"
                            else:
                                if(turno == jugador_2):
                                    ficha = "O"

                            insertar_ficha(tablero, columna, ficha)
                            contador_ficha+=1
                            ganador = True

                            ganadorH = verificar_horizontal(tablero, ficha)
                            ganadorV = verificar_vertical(tablero,ficha)
                            ganadorDN = verificar_diagonal_negativa(tablero,ficha)
                            ganadorDP = verificar_diagonal_positiva(tablero,ficha)

                            if(ganadorH == False):
                                if(turno == 1):
                                    print(f"Gana el jugador {nombre1} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                else:
                                    print(f"Gana el jugador {nombre2} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                ganador = False
                            elif(ganadorV == False):
                                if(turno == 1):
                                    print(f"Gana el jugador {nombre1} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                else:
                                    print(f"Gana el jugador {nombre2} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                ganador = False
                            elif(ganadorDN == False):
                                if(turno == 1):
                                    print(f"Gana el jugador {nombre1} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                else:
                                    print(f"Gana el jugador {nombre2} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                ganador = False
                            elif(ganadorDP == False):
                                if(turno == 1):
                                    print(f"Gana el jugador {nombre1} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                else:
                                    print(f"Gana el jugador {nombre2} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                ganador = False
                            else:
                                if(turno == jugador_1):
                                    turno = jugador_2
                                else:
                                    turno = jugador_1
                            if(contador_ficha == 42 and ganador == True):
                                print(("Empate"))
                                ganador = False
                                time.sleep(2)
                                os.system("cls")
                        else:
                            print(" Esa columna está llena. Intenta otra.")
                            time.sleep(2)
                            os.system("cls")
            case 2:
                jugador_1 = 1
                jugador_2 = 2

                nombre1,nombre2 = escojer_nombre(opc1)
                turno = random.randint(jugador_1,jugador_2)
                ganador = True
                contador_ficha = 0

                ValorTablero(filas,columnas)

                while ganador:
                    MostrarTablero()
                    if(turno == jugador_1):
                        columna = int(input(f"\nJugador {turno}, elige una columna (1-{columnas}): "))
                        columna-=1
                        time.sleep(2)
                        os.system("cls")
                    else:
                        columna = int(input(f"\nJugador {turno}, elige una columna (1-{columnas}): "))
                        columna-=1
                        time.sleep(2)
                        os.system("cls")

                    if(columna < 0 or columna > 6):
                        print(f"Columna inválida. Debe estar entre 1 y {columnas}")
                        time.sleep(2)
                        os.system("cls")
                    else:
                        espacio = False
                        for fila in range(filas):
                            if tablero[fila][columna] == 0:
                                espacio = True
                                break
                        if espacio:
                            if(turno == jugador_1):
                                ficha = "X"
                            else:
                                if(turno == jugador_2):
                                    ficha = "O"

                            insertar_ficha(tablero, columna, ficha)
                            contador_ficha+=1
                            ganador = True

                            ganadorH = verificar_horizontal(tablero, ficha)
                            ganadorV = verificar_vertical(tablero,ficha)
                            ganadorDN = verificar_diagonal_negativa(tablero,ficha)
                            ganadorDP = verificar_diagonal_positiva(tablero,ficha)

                            if(ganadorH == False):
                                if(turno == 1):
                                    print(f"Gana el jugador {nombre1} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                else:
                                    print(f"Gana el jugador {nombre2} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                ganador = False
                            elif(ganadorV == False):
                                if(turno == 1):
                                    print(f"Gana el jugador {nombre1} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                else:
                                    print(f"Gana el jugador {nombre2} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                ganador = False
                            elif(ganadorDN == False):
                                if(turno == 1):
                                    print(f"Gana el jugador {nombre1} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                else:
                                    print(f"Gana el jugador {nombre2} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                ganador = False
                            elif(ganadorDP == False):
                                if(turno == 1):
                                    print(f"Gana el jugador {nombre1} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                else:
                                    print(f"Gana el jugador {nombre2} de turno {turno}")
                                    time.sleep(2)
                                    os.system("cls")
                                ganador = False
                            else:
                                if(turno == jugador_1):
                                    turno = jugador_2
                                else:
                                    turno = jugador_1
                            if(contador_ficha == 42 and ganador == True):
                                print(("Empate"))
                                ganador = False
                                time.sleep(2)
                                os.system("cls")
                        else:
                            print(" Esa columna está llena. Intenta otra.")
                            time.sleep(2)
                            os.system("cls")
            case _:
                print(" Opcion incorrecta.")
                time.sleep(2)
                os.system("cls")

        print("Quiere jugar de nuevo s/n")
        opc2 = input("-> ")
        time.sleep(2)
        os.system("cls")
        if(opc2 == "n" or opc2 == "N"):
            salir = False
            principal = False
        else:
            if( opc2 == "s" or opc2 == "S"):
                
                Menu_final()
                opc3 = int(input("-> "))
                time.sleep(2)
                os.system("cls")
                match opc3:
                    case 1:
                        salir = True
                        tablero.clear()
                    case 2:
                        salir = False
                        principal = True
                        tablero.clear()