cantidad_pilotos = 0

while True:
    print('Ingrese la cantidad de pilotos que desea registrar')
    try:
        cantidad_pilotos = int(input('==> '))
        if cantidad_pilotos > 0:
            break
        else:
            print('¡Número inválido! Ingresa un entero positivo para continuar el entrenamiento.')
    except:
        print('¡Número inválido! Ingresa un entero positivo para continuar el entrenamiento.')

comandante_galactico = 0
cadete_estelar = 0

for i in range(cantidad_pilotos):
    while True:
        print(f'Ingrese el Nombre Cósmico del piloto N° {i + 1}')
        try:
            nombre_cosmico = input('==> ')
            if len(nombre_cosmico) >= 6 and ' ' not in nombre_cosmico:
                break
            else:
                print('ERROR: Debe contener al menos 6 caracteres y no debe contener espacios. Intente Nuevamente')
        except:
            print('ERROR: Debe contener al menos 6 caracteres y no debe contener espacios. Intente Nuevamente')
        
    while True:
        print(f'Ingrese Nivel de Vuelo del piloto N°{i + 1}')
        try:
            nivel_vuelo = int(input('==> '))
            if nivel_vuelo > 0:
                if nivel_vuelo > 40:
                    comandante_galactico += 1
                else:
                    cadete_estelar += 1
                break
            else:
                print('¡Error de calibración! Ingresa un número entero positivo para el nivel de vuelo.')
        except:
            print('¡Error de calibración! Ingresa un número entero positivo para el nivel de vuelo.')

print(f'¡La flota estelar cuenta con {comandante_galactico} Comandantes Galácticos y {cadete_estelar} Cadetes Estelares! ¡Prepárense para despegar!')
            