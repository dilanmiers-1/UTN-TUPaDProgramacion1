#Ejercicio 1— “Caja del Kiosco”
while True:
    nombre_cliente=input("Como te llamas? ")
    if nombre_cliente=="":
        print("Vacío, pon tu nombre correctamente")
    elif  not nombre_cliente.isalpha():
          print("Introduzca un nombre válido")
    else:
        break

while True:
    cantidad_prod = input("Ingresa la cantidad de productos: ")
    if not cantidad_prod.isdigit():
         print("Ingresá un número entero.")
    elif int(cantidad_prod) == 0:
        print("La cantidad debe ser mayor a 0.")
    else:
        cantidad = int(cantidad_prod)
        break

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad + 1):
    while True:
        precio_prod = input(f"Producto {i} - Precio: ")
        if not precio_prod.isdigit():
            print("Ingresá un precio entero positivo.")
        else:
            precio = int(precio_prod)
            break
    while True:
        descuento = input("Descuento (S/N): ").lower()
        if descuento not in ("s", "n"):
            print("Ingresá S o N.")
        else:
            break

    total_sin_descuento += precio

    if descuento == "s":
        precio = precio * 0.9 

    total_con_descuento += precio

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"\nTotal sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento}")
print(f"Ahorro: ${ahorro}")
print(f"Promedio por producto: ${promedio}")

#Ejercicio 2 — “Acceso al Campus y Menú Seguro”
USUARIO_CORRECTO = "alumno"
CLAVE_CORRECTA = "python123"

acceso = False
clave_actual = CLAVE_CORRECTA

for intento in range(1, 4):
    print(f"Intento {intento}/3")
    usuario = input("Usuario: ")
    clave   = input("Clave: ")

    if usuario == USUARIO_CORRECTO and clave == clave_actual:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: credenciales inválidas.")

if not acceso:
    print("Cuenta bloqueada.")


else:
    while True:
        print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")

        opcion = input("Opción: ")

        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue

        if int(opcion) not in (1, 2, 3, 4):
            print("Error: opción fuera de rango.")
            continue

        opcion = int(opcion)

        if opcion == 1:
            print("Inscripto.")

        elif opcion == 2:
            while True:
                nueva = input("Nueva clave: ")
                if len(nueva) < 6:
                    print("Error: mínimo 6 caracteres.")
                    continue
                confirma = input("Confirmar clave: ")
                if nueva != confirma:
                    print("Error: las claves no coinciden.")
                else:
                    clave_actual = nueva
                    print("Clave actualizada correctamente.")
                    break

        elif opcion == 3:
            print("El esfuerzo de hoy es el resultado de mañana.")

        elif opcion == 4:
            print("¡Hasta pronto!")
            break

#Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”
operador = ""
while not operador.isalpha():
    operador = input("Ingrese su nombre (solo letras): ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

continuar = True

while continuar:
    print("\n=== MENÚ ===")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    opcion = input("Elija una opción: ")

    if opcion == "1":
        dia = ""
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Día (1=Lunes, 2=Martes): ")
        nombre = ""
        while not nombre.isalpha():
            nombre = input("Nombre del paciente (solo letras): ")

        if dia == "1":
            if lunes1 == nombre or lunes2 == nombre or lunes3 == nombre or lunes4 == nombre:
                print("El paciente ya tiene turno ese día.")
            elif lunes1 == "":
                lunes1 = nombre
                print("Turno reservado correctamente.")
            elif lunes2 == "":
                lunes2 = nombre
                print("Turno reservado correctamente.")
            elif lunes3 == "":
                lunes3 = nombre
                print("Turno reservado correctamente.")
            elif lunes4 == "":
                lunes4 = nombre
                print("Turno reservado correctamente.")
            else:
                print("No hay turnos disponibles para el Lunes.")
        else:
            if martes1 == nombre or martes2 == nombre or martes3 == nombre:
                print("El paciente ya tiene turno ese día.")
            elif martes1 == "":
                martes1 = nombre
                print("Turno reservado correctamente.")
            elif martes2 == "":
                martes2 = nombre
                print("Turno reservado correctamente.")
            elif martes3 == "":
                martes3 = nombre
                print("Turno reservado correctamente.")
            else:
                print("No hay turnos disponibles para el Martes.")

    elif opcion == "2":
        dia = ""
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Día (1=Lunes, 2=Martes): ")
        nombre = ""
        while not nombre.isalpha():
            nombre = input("Nombre del paciente (solo letras): ")

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
                print("Turno cancelado correctamente.")
            elif lunes2 == nombre:
                lunes2 = ""
                print("Turno cancelado correctamente.")
            elif lunes3 == nombre:
                lunes3 = ""
                print("Turno cancelado correctamente.")
            elif lunes4 == nombre:
                lunes4 = ""
                print("Turno cancelado correctamente.")
            else:
                print("No se encontró el paciente en el Lunes.")
        else:
            if martes1 == nombre:
                martes1 = ""
                print("Turno cancelado correctamente.")
            elif martes2 == nombre:
                martes2 = ""
                print("Turno cancelado correctamente.")
            elif martes3 == nombre:
                martes3 = ""
                print("Turno cancelado correctamente.")
            else:
                print("No se encontró el paciente en el Martes.")

    elif opcion == "3":
        dia = ""
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("\n--- Agenda del Lunes ---")
            if lunes1 == "": print("Turno 1: (libre)")
            else: print("Turno 1:", lunes1)
            if lunes2 == "": print("Turno 2: (libre)")
            else: print("Turno 2:", lunes2)
            if lunes3 == "": print("Turno 3: (libre)")
            else: print("Turno 3:", lunes3)
            if lunes4 == "": print("Turno 4: (libre)")
            else: print("Turno 4:", lunes4)
        else:
            print("\n--- Agenda del Martes ---")
            if martes1 == "": print("Turno 1: (libre)")
            else: print("Turno 1:", martes1)
            if martes2 == "": print("Turno 2: (libre)")
            else: print("Turno 2:", martes2)
            if martes3 == "": print("Turno 3: (libre)")
            else: print("Turno 3:", martes3)

    elif opcion == "4":
        ocupados_lunes = 0
        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        ocupados_martes = 0
        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("\n--- Resumen general ---")
        print("Lunes:  ", ocupados_lunes, "ocupados,", 4 - ocupados_lunes, "disponibles")
        print("Martes: ", ocupados_martes, "ocupados,", 3 - ocupados_martes, "disponibles")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate en cantidad de turnos.")

    elif opcion == "5":
        print("Sistema cerrado.")
        continuar = False

    else:
        print("Opción no válida.")
#Ejercicio 4 — “Escape Room: La Bóveda”
agente = ""
while not agente.isalpha():
    agente = input("Ingrese su nombre (solo letras): ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0

print("\nBienvenido,", agente, "— Escape Room: La Bóveda")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:

    print("\n--- ESTADO ---")
    print("Energía:", energia, "| Tiempo:", tiempo, "| Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma, "| Código parcial:", codigo_parcial)
    print("\n1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía máx 100, -1 tiempo)")

    opcion = ""
    while not opcion.isdigit() or opcion not in ("1", "2", "3"):
        opcion = input("Elegí una opción: ")

    if opcion == "1":
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        if forzar_seguidas >= 3:
            alarma = True
            print("¡La cerradura se trabó! Se activó la alarma automáticamente.")
        else:
            if energia < 40:
                print("¡Riesgo de alarma! Ingresá un número del 1 al 3:")
                numero = ""
                while not numero.isdigit() or numero not in ("1", "2", "3"):
                    numero = input("Número: ")
                if numero == "3":
                    alarma = True
                    print("Alarma activada.")
                else:
                    cerraduras_abiertas += 1
                    print("Cerradura abierta. Total:", cerraduras_abiertas)
            else:
                cerraduras_abiertas += 1
                print("Cerradura abierta. Total:", cerraduras_abiertas)

    elif opcion == "2":
        forzar_seguidas = 0
        energia -= 10
        tiempo -= 3
        print("Hackeando panel...")
        for paso in range(1, 5):
            print("  Paso", paso, "de 4...")
            letra = chr(64 + paso)
            codigo_parcial = codigo_parcial + letra
            print("  Código parcial:", codigo_parcial)
        if len(codigo_parcial) >= 8:
            cerraduras_abiertas += 1
            print("¡Código completo! Cerradura abierta. Total:", cerraduras_abiertas)

    elif opcion == "3":
        forzar_seguidas = 0
        tiempo -= 1
        if alarma:
            energia -= 10
            print("Alarma activa: perdés 10 energía extra al descansar.")
        else:
            energia += 15
            if energia > 100:
                energia = 100
            print("Descansaste. Energía actual:", energia)

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("\n¡BLOQUEO! Alarma activa y tiempo crítico. Sistema bloqueado.")
        print("DERROTA (bloqueo)")
        break

else:
    if cerraduras_abiertas == 3:
        print("\n¡VICTORIA! Abriste las 3 cerraduras,", agente, "!")
    elif energia <= 0 or tiempo <= 0:
        print("\nDERROTA. Te quedaste sin", "energía." if energia <= 0 else "tiempo.")