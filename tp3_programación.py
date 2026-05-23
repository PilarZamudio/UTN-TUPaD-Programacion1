#Ejercicio 1: 

# Variables para sumatorias y máximos
total_sin_descuento = 0
total_con_descuento = 0
precio_maximo = 0  # Lógica de máximo

# Validación de nombre (solo letras y no vacío)
nombre = input("Cliente: ")
while nombre == "" or not nombre.isalpha():
    print("Error: El nombre debe contener solo letras.")
    nombre = input("Cliente: ")

# Validación de cantidad (entero positivo)
cantidad_str = input("Cantidad de productos: ")
while not cantidad_str.isdigit() or int(cantidad_str) <= 0:
    cantidad_str = input("Error. Ingrese una cantidad mayor a 0: ")

cantidad = int(cantidad_str)

# Bucle por contador (for) [6]
for i in range(cantidad):
    print(f"\nProducto {i + 1}:")
    
    precio_str = input("Precio: ")
    while not precio_str.isdigit():
        precio_str = input("Error. Ingrese precio numérico: ")
    
    precio = int(precio_str)
    
    # Aplicar lógica de MÁXIMO
    if precio > precio_maximo:
        precio_maximo = precio
        
    total_sin_descuento += precio # Sumatoria [3]
    
    tiene_descuento = input("¿Tiene descuento? (S/N): ").lower()
    while tiene_descuento != "s" and tiene_descuento != "n":
        tiene_descuento = input("Error (S/N): ").lower()
    
    if tiene_descuento == "s":
        total_con_descuento += (precio * 0.90) # Aplicar 10% [5]
    else:
        total_con_descuento += precio

# Cálculos finales
ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad # Promedio

print("\n--- RESUMEN ---")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
print(f"El producto más caro costó: ${precio_maximo}")





#Ejercicio 2: 

usuario_correcto = "alumno"
clave_actual = "python123"
intentos = 0
acceso = False # Bandera para controlar el ingreso

while intentos < 3 and not acceso:
    print(f"Intento {intentos + 1}/3")
    user_in = input("Usuario: ")
    pass_in = input("Clave: ")
    
    if user_in == usuario_correcto and pass_in == clave_actual:
        print("Acceso concedido.")
        acceso = True
    else:
        print("Credenciales inválidas.")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada.")
else:
    opcion = ""
    while opcion != "4":
        print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("Opción: ")
        
        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción inválida.")
        elif opcion == "1":
            print("Estado: Inscripto")
        elif opcion == "2":
            nueva = input("Nueva clave (min 6): ")
            if len(nueva) >= 6:
                conf = input("Confirme: ")
                if nueva == conf:
                    clave_actual = nueva
                    print("Clave actualizada.")
                else:
                    print("No coinciden.")
            else:
                print("Muy corta.")
        elif opcion == "3":
            print("Frase: El éxito es aprender de fracaso en fracaso.")


#Ejercicio 3: 

# Variables individuales (sin listas [10])
l1 = ""; l2 = ""; l3 = ""; l4 = ""
m1 = ""; m2 = ""; m3 = ""

op = input("Operador: ")
while not op.isalpha():
    op = input("Solo letras: ")

menu = ""
while menu != "5":
    print("\n1. Reservar 2. Cancelar 3. Ver 4. Resumen 5. Salir")
    menu = input("Opción: ")
    
    if menu == "1":
        dia = input("Día (1=Lunes, 2=Martes): ")
        paciente = input("Paciente: ")
        if dia == "1":
            if paciente in (l1, l2, l3, l4): print("Ya existe.")
            elif l1 == "": l1 = paciente
            elif l2 == "": l2 = paciente
            elif l3 == "": l3 = paciente
            elif l4 == "": l4 = paciente
            else: print("Día lleno.")
        # (Repetir lógica similar para martes...)

    elif menu == "4":
        # Contadores para sumatoria de turnos
        cant_lunes = (l1!="") + (l2!="") + (l3!="") + (l4!="")
        cant_martes = (m1!="") + (m2!="") + (m3!="")
        
        # Lógica de MÁXIMO para comparar días [10]
        if cant_lunes > cant_martes:
            print("Día con más turnos: Lunes")
        elif cant_martes > cant_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate en cantidad de turnos.")



#Ejercicio 4: 

energia = 100
tiempo = 12
cerraduras = 0
alarma = False
racha_forzar = 0 # Contador para regla anti-spam [14]

while energia > 0 and tiempo > 0 and cerraduras < 3:
    if alarma and tiempo <= 3:
        print("SISTEMA BLOQUEADO.")
        break
    
    print(f"\nE: {energia} | T: {tiempo} | C: {cerraduras}")
    accion = input("1. Forzar  2. Hackear  3. Descansar: ")
    
    if accion == "1":
        racha_forzar += 1
        energia -= 20
        tiempo -= 2
        
        if racha_forzar >= 3: # Regla anti-spam [12, 14]
            alarma = True
            print("¡Alarma activada por forzar demasiado!")
        elif energia < 40:
            riesgo = input("Riesgo de alarma. Elija 1-3: ")
            if riesgo == "3": alarma = True
        
        if not alarma and racha_forzar < 3:
            cerraduras += 1
    
    elif accion == "3":
        racha_forzar = 0
        tiempo -= 1
        recupera = 15 if not alarma else 5
        
        # Lógica de MÍNIMO (Tope máximo de 100)
        energia += recupera
        if energia > 100:
            energia = 100
        print(f"Energía actual: {energia}")
    # ... (Resto de lógica de hackear con for [12]





#Ejercicio 5: 

hp_jugador = 100
hp_enemigo = 100
pociones = 3

nombre = input("Gladiador: ")
while not nombre.isalpha():
    nombre = input("Error: ")

while hp_jugador > 0 and hp_enemigo > 0:
    print(f"\nTu HP: {hp_jugador} | Enemigo HP: {hp_enemigo}")
    op = input("1. Pesado 2. Ráfaga 3. Curar: ")
    
    if op == "1":
        danio = 15.0 # Uso de float [15]
        if hp_enemigo < 20:
            danio *= 1.5 # Crítico
        hp_enemigo -= danio
    elif op == "2":
        for i in range(3): # Bucle for [16]
            hp_enemigo -= 5
            print("> Golpe de 5")
    elif op == "3":
        if pociones > 0:
            hp_jugador += 30
            pociones -= 1
    
    # Ataque enemigo
    hp_jugador -= 12

if hp_jugador > 0:
    print("¡VICTORIA!")
else:
    print("DERROTA.")