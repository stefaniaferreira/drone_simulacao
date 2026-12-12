#Fazer a validação de não encerrar o programa SE a altitude for >0
#Criar função de LIGAR/DESLIGAR o drone  
#O botão LIGAR/DESLIGAR deve ser apertado antes de qualquer outro comando
#O programa deve informar que o drone está desligado e não aceitar comandos de movimento 
#O drone não pode ultrapassar mais de 50 metros de altitude

MAX_ALTITUDE = 50
altitude = 0
is_on = False

print("DRONE CONTROL SYSTEM")
print("O = Turn On")
print("L = Turn Off")
print("W = Forward")
print("S = Backward")
print("X = Stop")

while True:
    command = input("Enter command: ").strip().lower()

    if command == "o":
        is_on = True
        print("Drone is now ON.")
    elif command == "l":
        if altitude > 1:
            print(f"Cannot turn OFF above 1 m (current: {altitude} m). Use 'S' to descend to 0 m first.")
        else:
            is_on = False
            print("Drone is now OFF.")
    elif command == "w":
        if not is_on:
            print("Cannot accept movement commands while drone is OFF.")
        elif altitude < MAX_ALTITUDE:
            altitude += 1
            print(f"Drone is moving forward. Height: {altitude} m")
        else:
            print(f"Cannot go higher than {MAX_ALTITUDE} m.")
    elif command == "s":
        if not is_on:
            print("Cannot accept movement commands while drone is OFF.")
        elif altitude > 0:
            altitude -= 1
            print(f"Drone is moving backward. Height: {altitude} m")
        else:
            print("Cannot go lower than 0 m.")
    elif command == "x":
        if altitude > 1:
            print(f"Cannot stop simulation above 1 m (current: {altitude} m). Use 'S' to descend to 0 m first.")
        else:
            print("Drone is stopping.")
            break
    else:
        print("Invalid command.")

print("Drone simulation ended.")