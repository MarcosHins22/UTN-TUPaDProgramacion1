#Ejercicio 1
nombre = input("Cliente: ")
while not nombre.isalpha():
    nombre = input("Cliente: ")


cantidad_str = input("Cantidad de productos: ")
while not cantidad_str.isdigit() or int(cantidad_str) == 0:
    cantidad_str = input("Cantidad de productos: ")
cantidad = int(cantidad_str)

total_sin_descuento = 0
total_con_descuento = 0


for i in range(1, cantidad + 1):
    
    precio_str = input(f"Producto {i} - Precio: ")
    while not precio_str.isdigit():
        precio_str = input(f"Producto {i} - Precio: ")
    precio = int(precio_str)

   
    descuento = input(f"Descuento (S/N): ")
    while descuento.lower() not in ["s", "n"]:
        descuento = input(f"Descuento (S/N): ")

    
    if descuento.lower() == "s":
        precio_final = precio * 0.90
    else:
        precio_final = precio

    total_sin_descuento += precio
    total_con_descuento += precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

#Ejercio 2
USUARIO_CORRECTO = "alumno"
CLAVE_CORRECTA = "python123"


intentos = 0
acceso = False

while intentos < 3:
    intentos += 1
    print(f"Intento {intentos}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == USUARIO_CORRECTO and clave == CLAVE_CORRECTA:
        acceso = True
        break
    else:
        print("Error: credenciales inválidas.")

if not acceso:
    print("Cuenta bloqueada.")
else:
    print("Acceso concedido.")
    clave_actual = CLAVE_CORRECTA

   
    while True:
        print("\n1) Estado")
        print("2) Cambiar clave")
        print("3) Mensaje")
        print("4) Salir")

        opcion = input("Opción: ")

        
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue

        
        if int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
            continue

        opcion = int(opcion)

        if opcion == 1:
            print("Estado: Inscripto.")

        elif opcion == 2:
            while True:
                nueva_clave = input("Nueva clave: ")
                if len(nueva_clave) < 6:
                    print("Error: mínimo 6 caracteres.")
                    continue
                confirmacion = input("Confirmá la clave: ")
                if nueva_clave != confirmacion:
                    print("Error: las claves no coinciden.")
                else:
                    clave_actual = nueva_clave
                    print("Clave actualizada correctamente.")
                    break

        elif opcion == 3:
            print("Mensaje: ¡Cada línea de código te acerca a tu título!")

        elif opcion == 4:
            print("Hasta luego.")
            break

#Ejercicio 3
nombre_operador = input("Nombre del operador: ")
while not nombre_operador.isalpha():
    nombre_operador = input("Nombre del operador: ")

print(f"Bienvenido, {nombre_operador}.")


lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    print("\n1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Ver resumen general")
    print("5) Cerrar sistema")

    opcion = input("Opción: ")
    if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Error: opción inválida.")
        continue
    opcion = int(opcion)

    
    if opcion == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            dia = input("Día (1=Lunes, 2=Martes): ")
        dia = int(dia)

        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            paciente = input("Nombre del paciente: ")

        if dia == 1:
            
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: el paciente ya tiene turno ese día.")
            
            elif lunes1 == "":
                lunes1 = paciente
                print(f"Turno reservado: Lunes - Turno 1 - {paciente}.")
            elif lunes2 == "":
                lunes2 = paciente
                print(f"Turno reservado: Lunes - Turno 2 - {paciente}.")
            elif lunes3 == "":
                lunes3 = paciente
                print(f"Turno reservado: Lunes - Turno 3 - {paciente}.")
            elif lunes4 == "":
                lunes4 = paciente
                print(f"Turno reservado: Lunes - Turno 4 - {paciente}.")
            else:
                print("Error: no hay turnos disponibles el Lunes.")

        else:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: el paciente ya tiene turno ese día.")
            elif martes1 == "":
                martes1 = paciente
                print(f"Turno reservado: Martes - Turno 1 - {paciente}.")
            elif martes2 == "":
                martes2 = paciente
                print(f"Turno reservado: Martes - Turno 2 - {paciente}.")
            elif martes3 == "":
                martes3 = paciente
                print(f"Turno reservado: Martes - Turno 3 - {paciente}.")
            else:
                print("Error: no hay turnos disponibles el Martes.")

   
    elif opcion == 2:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            dia = input("Día (1=Lunes, 2=Martes): ")
        dia = int(dia)

        paciente = input("Nombre del paciente a cancelar: ")
        while not paciente.isalpha():
            paciente = input("Nombre del paciente a cancelar: ")

        if dia == 1:
            if paciente == lunes1:
                lunes1 = ""
                print(f"Turno de {paciente} cancelado (Lunes - Turno 1).")
            elif paciente == lunes2:
                lunes2 = ""
                print(f"Turno de {paciente} cancelado (Lunes - Turno 2).")
            elif paciente == lunes3:
                lunes3 = ""
                print(f"Turno de {paciente} cancelado (Lunes - Turno 3).")
            elif paciente == lunes4:
                lunes4 = ""
                print(f"Turno de {paciente} cancelado (Lunes - Turno 4).")
            else:
                print("Error: paciente no encontrado el Lunes.")
        else:
            if paciente == martes1:
                martes1 = ""
                print(f"Turno de {paciente} cancelado (Martes - Turno 1).")
            elif paciente == martes2:
                martes2 = ""
                print(f"Turno de {paciente} cancelado (Martes - Turno 2).")
            elif paciente == martes3:
                martes3 = ""
                print(f"Turno de {paciente} cancelado (Martes - Turno 3).")
            else:
                print("Error: paciente no encontrado el Martes.")

    
    elif opcion == 3:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            dia = input("Día (1=Lunes, 2=Martes): ")
        dia = int(dia)

        if dia == 1:
            print("\nAgenda Lunes")
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        else:
            print("\n--- Agenda Martes ---")
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    
    elif opcion == 4:
        
        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        libres_lunes = 4 - ocupados_lunes
        libres_martes = 3 - ocupados_martes

        print("\n--- Resumen General ---")
        print(f"Lunes  → Ocupados: {ocupados_lunes} | Disponibles: {libres_lunes}")
        print(f"Martes → Ocupados: {ocupados_martes} | Disponibles: {libres_martes}")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes.")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes.")
        else:
            print("Empate: ambos días tienen la misma cantidad de turnos ocupados.")

    
    elif opcion == 5:
        print("Sistema cerrado. ¡Hasta luego!")
        break

#Ejercicio 4
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0


nombre = input("Nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Nombre del agente: ")

print(f"\nBienvenido, agente {nombre}. La misión comienza ahora.")


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    
    if alarma and tiempo <= 3:
        print("\nSISTEMA BLOQUEADO: la alarma está activa y el tiempo es crítico.")
        print("DERROTA — La bóveda quedó sellada para siempre.")
        break

    
    print("\n══════════════════════════════")
    print(f"  Agente     : {nombre}")
    print(f"  Energía    : {energia}")
    print(f"  Tiempo     : {tiempo}")
    print(f"  Cerraduras : {cerraduras_abiertas}/3")
    print(f"  Alarma     : {'ACTIVA ⚠️' if alarma else 'inactiva'}")
    print(f"  Código     : {codigo_parcial if codigo_parcial != '' else '(vacío)'}")
    print("══════════════════════════════")
    print("1) Forzar cerradura  (-20 energía, -2 tiempo)")
    print("2) Hackear panel     (-10 energía, -3 tiempo)")
    print("3) Descansar         (+15 energía, -1 tiempo)")

    opcion = input("Acción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion = input("Acción inválida. Elegí 1, 2 o 3: ")
    opcion = int(opcion)

    
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        
        if forzar_seguidas >= 3:
            print("La cerradura se trabó. ¡Alarma activada!")
            alarma = True
            forzar_seguidas = 0

        else:
           
            if energia < 40:
                print("Energía baja. Riesgo de alarma.")
                numero = input("Elegí un número del 1 al 3: ")
                while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
                    numero = input("Número inválido. Elegí 1, 2 o 3: ")
                if int(numero) == 3:
                    print("Mala suerte... ¡Alarma activada!")
                    alarma = True
                else:
                    cerraduras_abiertas += 1
                    print(f"Cerradura forzada. Cerraduras abiertas: {cerraduras_abiertas}/3.")
            else:
                cerraduras_abiertas += 1
                print(f"Cerradura forzada. Cerraduras abiertas: {cerraduras_abiertas}/3.")

   
    elif opcion == 2:
        forzar_seguidas = 0
        energia -= 10
        tiempo -= 3

        print("Hackeando panel...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"  Paso {paso}/4 → código: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print(f"¡Código completo! Cerradura abierta automáticamente. Cerraduras: {cerraduras_abiertas}/3.")

   
    elif opcion == 3:
        forzar_seguidas = 0
        tiempo -= 1

        if alarma:
            energia -= 10
            print("La alarma te drena energía mientras descansás.")
        else:
            energia += 15
            if energia > 100:
                energia = 100
            print("Descansaste. Energía recuperada.")

    
    if energia <= 0:
        print("\n Sin energía. DERROTA — No pudiste abrir la bóveda.")
        break
    if tiempo <= 0:
        print("\nSin tiempo. DERROTA — La misión expiró.")
        break
    if cerraduras_abiertas == 3:
        print("\n¡Las 3 cerraduras abiertas! VICTORIA — La bóveda es tuya, agente.")
        break

#Ejercicio 5
print("--- BIENVENIDO A LA ARENA ---")
nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# Variables iniciales
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_gladiador = True

print(f"\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    if turno_gladiador:
        print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")
        opcion = int(opcion)

        # Ataque Pesado
        if opcion == 1:
            if vida_enemigo < 20:
                danio_final = float(danio_pesado * 1.5)
                print(f"¡GOLPE CRÍTICO! Atacaste al enemigo por {danio_final} puntos de daño!")
            else:
                danio_final = float(danio_pesado)
                print(f"¡Atacaste al enemigo por {int(danio_final)} puntos de daño!")
            vida_enemigo -= int(danio_final)

        # Ráfaga Veloz
        elif opcion == 2:
            print(">> ¡Inicias una ráfaga de golpes!")
            for _ in range(3):
                vida_enemigo -= 5
                print("  > Golpe conectado por 5 de daño")

        # Curar
        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                if vida_jugador > 100:
                    vida_jugador = 100
                pociones -= 1
                print(f"Te curaste. HP actual: {vida_jugador}. Pociones restantes: {pociones}.")
            else:
                print("¡No quedan pociones! Perdiste el turno.")

        turno_gladiador = False

    # Turno del enemigo
    else:
        vida_jugador -= danio_enemigo
        print(f">> ¡El enemigo contraataca por {danio_enemigo} puntos!")
        turno_gladiador = True
        print("\n=== NUEVO TURNO ===")

# Resultado final
print("\n══════════════════════════════")
if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
print("══════════════════════════════")