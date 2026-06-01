print('-' *10,' ¡Bienvenido al sistema de gestión de cupos del Gimnasio Titan! ', '-'*10)

cupos = 75
contador = 0
reserva = 0
baja = 0

while True:
    print('''*** MENU PRINCIPAL ***
1.- Cupos disponibles.
2.- Realizar reserva.
3.- Cancelar reserva.
4.- Historial de reservas.
5.- Salir
          ''')

    try:
        opcion = int(input('Ingrese Opción ==> '))
        if opcion < 1 or opcion > 5:
            print('ERROR: Ingrese una opción válida. Intente Nuevamente')
    except:
            print('ERROR: Ingrese una opción válida. Intente Nuevamente')
    
    
    if opcion == 1:
        print(f'{cupos} Cupos Disponibles')
    
    elif opcion == 2:
        print('Cupos que desea reservar')
        while True:
            try:
                reserva = int(input('==> '))
                if reserva > 0 and reserva <= cupos:
                    break
                else:
                    print('ERROR: No debe ser menor o igual a 0 y no debe sobre pasar el cupo disponible. Intente Nuevamente')
            except:
                print('ERROR: No debe ser menor o igual a 0 y no debe sobre pasar el cupo disponible. Intente Nuevamente')
        cupos -= reserva
        contador += reserva
    
    elif opcion == 3:
        print('¿Cuantas reservas quiere dar de baja?')
        while True:
            try:
                baja = int(input('==> '))
                if baja > 0 and baja <= cupos:
                    break
                else:
                    print('ERROR: La baja de una reserva debe ser mayor a 0 y no debe superar el cupo disponible. Intente Nuevamente')
            except:
                print('ERROR: La baja de una reserva debe ser mayor a 0 y no debe superar el cupo disponible. Intente Nuevamente')
        
        if reserva == 0 or reserva < baja:
            print('ERROR: Primero debe de haber reservado o la cantidad que desea dar de baja no debe superar lo que usted ha reservado')
        else:
            cupos += baja
            contador -= baja
    
    elif opcion == 4:
        print(f'La cantidad de reservas registradas en la sesión es de: {contador}')

    elif opcion == 5:
        print('Gracias por utilizar nuestro software, hasta la próxima.')
        break

    
