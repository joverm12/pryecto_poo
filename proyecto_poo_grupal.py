
class Aspirante:
    status = 'Aspirante'
    
    def __init__(self, nombre, apellido, edad, cedula, contrasena):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.cedula = cedula 
        self.contrasena = contrasena
        self.carrera_asignada = None
        self.estado_cupo = "PENDIENTE" 
        print(f"Nuevo {Aspirante.status}: {nombre} {apellido} ({cedula})")

    def inscribir(self, carrera):
        return f"El {Aspirante.status} {self.nombre} se ha pre-inscrito en la carrera {carrera}."

    def ingresar(self):
        return f"El {Aspirante.status} {self.nombre} ha **ingresado** al sistema."
    
    def salir(self):
        return f"El {Aspirante.status} {self.nombre} ha **salido** del sistema."

    def __str__(self):
        return f"{self.nombre} {self.apellido} (Cédula: {self.cedula}, Cupo: {self.estado_cupo})"

class SistemaAsignacion:
    
    def __init__(self, nombre_universidad):
        self.nombre = nombre_universidad
        self.usuarios = {} 
        self.cupos_carreras = [
            ["INGENIERÍA CIVIL", 100, 100],
            ["MEDICINA", 50, 50],
            ["DERECHO", 120, 120],
            ["AGROPECUARIA", 80, 80]
        ]


    def registrar_aspirante(self, aspirante):
        self.usuarios[aspirante.cedula] = aspirante
        print(f"\n[BD] Usuario {aspirante.cedula} cargado en el sistema.")

    def iniciar_sesion(self, cedula, contrasena):
        if cedula in self.usuarios:
            aspirante = self.usuarios[cedula]
            if aspirante.contrasena == contrasena:
                print(f"\n INICIO DE SESIÓN EXITOSO para {aspirante.nombre} {aspirante.apellido}.")
                return aspirante
            else:
                print("\n Error: Contraseña incorrecta.")
                return None
        else:
            print("\n Error: Cédula no registrada en el sistema.")
            return None

    def cambiar_contrasena(self, cedula, nueva_contrasena):
        if cedula in self.usuarios:
            aspirante = self.usuarios[cedula]
            aspirante.contrasena = nueva_contrasena
            print(f"\n Contraseña de {aspirante.nombre} {aspirante.apellido} (Cédula: {cedula}) ha sido **actualizada**.")
            return True
        else:
            print("\n Error al cambiar contraseña: Cédula no encontrada.")
            return False

    # --- LÓGICA DE ASIGNACIÓN DE CUPOS ---
    def mostrar_cupos_disponibles(self):
        print("\n---  CARRERAS Y CUPOS DISPONIBLES ---")
        for i, carrera in enumerate(self.cupos_carreras):
            print(f"[{i+1}] {carrera[0]}: Cupos Asignables: {carrera[2]}")
        print("---------------------------------------")

    def asignar_cupo(self, aspirante, indice_carrera):
        if 0 <= indice_carrera < len(self.cupos_carreras):
            carrera_info = self.cupos_carreras[indice_carrera]
            nombre_carrera = carrera_info[0]
            cupos_disponibles = carrera_info[2]
            
            if cupos_disponibles > 0:
                aspirante.carrera_asignada = nombre_carrera
                aspirante.estado_cupo = "ASIGNADO"
                self.cupos_carreras[indice_carrera][2] -= 1
                
                print(f"\n CUPOS: ¡Cupo **ASIGNADO** a {aspirante.nombre} en **{nombre_carrera}**!")
                print(f"Quedan {self.cupos_carreras[indice_carrera][2]} cupos para {nombre_carrera}.")
                return True
            else:
                print(f"\n CUPOS: La carrera {nombre_carrera} ya no tiene cupos disponibles.")
                aspirante.estado_cupo = "NO ASIGNADO"
                return False
        else:
            print("\n Error: Opción de carrera inválida.")
            return False

    def aceptar_cupo(self, aspirante):
        if aspirante.estado_cupo == "ASIGNADO":
            aspirante.estado_cupo = "ACEPTADO"
            Aspirante.status = "Estudiante" 
            print(f"\n ¡FELICIDADES! {aspirante.nombre} ha **ACEPTADO** el cupo y ahora es {Aspirante.status} de la ULEAM.")
        elif aspirante.estado_cupo == "RECHAZADO":
            print(f"\n {aspirante.nombre} ya había **RECHAZADO** su cupo. No se puede aceptar.")
        else:
            print(f"\n {aspirante.nombre} no tiene un cupo asignado para aceptar.")

    def rechazar_cupo(self, aspirante):
        if aspirante.estado_cupo == "ASIGNADO":
            aspirante.estado_cupo = "RECHAZADO"
            print(f"\n {aspirante.nombre} ha **RECHAZADO** el cupo.")
    
            for i in range(len(self.cupos_carreras)):
                if self.cupos_carreras[i][0] == aspirante.carrera_asignada:
                    self.cupos_carreras[i][2] += 1
                    print(f"Cupo devuelto a {aspirante.carrera_asignada}. Disponibles: {self.cupos_carreras[i][2]}")
                    break
            aspirante.carrera_asignada = None
        else:
            print(f"\n {aspirante.nombre} no tiene un cupo asignado para rechazar.")

    def cambiar_cupo(self, aspirante):

        
        if aspirante.estado_cupo not in ["ASIGNADO", "ACEPTADO"]:
            print(f"\n {aspirante.nombre} no tiene un cupo asignado o aceptado para cambiar.")
            return False

        if aspirante.carrera_asignada:
            for i in range(len(self.cupos_carreras)):
                if self.cupos_carreras[i][0] == aspirante.carrera_asignada:
                    self.cupos_carreras[i][2] += 1
                    print(f" Cupo de **{aspirante.carrera_asignada}** devuelto. Disponibles: {self.cupos_carreras[i][2]}")
                    break
        
        aspirante.carrera_asignada = None
        aspirante.estado_cupo = "PENDIENTE" 
        Aspirante.status = 'Aspirante' 
        print(f"\n **CUPOS:** {aspirante.nombre} ha liberado su cupo anterior y ahora su estado es **PENDIENTE**. Puede solicitar una nueva asignación.")
        return True

def simular_sistema():

    sistema_uleam = SistemaAsignacion("ULEAM")
    aspirante1 = Aspirante("Jover", "Moreira", 19, "1301", "clave123")
    aspirante2 = Aspirante("Kevin", "Pinkay", 17, "1302", "clave456")
    
    sistema_uleam.registrar_aspirante(aspirante1)
    sistema_uleam.registrar_aspirante(aspirante2)

    usuario_actual = None
    
    while usuario_actual is None:
        print("\n=== MENÚ DE ACCESO ULEAM PRE ===")
        print("[1] Iniciar Sesión")
        print("[2] Cambiar Contraseña")
        print("[3] Salir del Sistema")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            cedula = input("Ingrese su cédula (usuario): ")
            contrasena = input("Ingrese su contraseña: ")
            usuario_actual = sistema_uleam.iniciar_sesion(cedula, contrasena)
            if usuario_actual:
                print(usuario_actual.ingresar())
        
        elif opcion == '2':
            cedula = input("Ingrese su cédula para cambiar contraseña: ")
            nueva_contrasena = input("Ingrese la **nueva** contraseña: ")
            sistema_uleam.cambiar_contrasena(cedula, nueva_contrasena)
        
        elif opcion == '3':
            print("Cerrando el programa. ¡Hasta pronto!")
            return
        
        else:
            print("Opción no válida. Intente de nuevo.")
    
    while usuario_actual:
        
        print("\n=== MENÚ DE ASIGNACIÓN ===")
        print(f"Bienvenido(a) {usuario_actual.nombre}. Su estado de cupo es: **{usuario_actual.estado_cupo}**")
        print("[1] Ver Cupos Disponibles")
        
        if usuario_actual.estado_cupo == "PENDIENTE":
            print("[2] Solicitar Asignación de Cupo")
        
        if usuario_actual.estado_cupo == "ASIGNADO":
            print("[3] Aceptar Cupo Asignado")
            print("[4] Rechazar Cupo Asignado")
        
        if usuario_actual.estado_cupo in ["ASIGNADO", "ACEPTADO"]:
            print("[5] Cambiar Cupo Asignado")
        
        print("[6] Cerrar Sesión") 

        opcion_menu = input("Seleccione una opción: ")

        if opcion_menu == '1':
            sistema_uleam.mostrar_cupos_disponibles()
            
        elif opcion_menu == '2' and usuario_actual.estado_cupo == "PENDIENTE":
            sistema_uleam.mostrar_cupos_disponibles()
            
            try:
                while True:
                    eleccion = input("Ingrese el número de la carrera a la que desea aplicar (1, 2, 3...): ")
                    indice = int(eleccion) - 1
                    if 0 <= indice < len(sistema_uleam.cupos_carreras):
                        break
                    else:
                        print("Número de carrera fuera de rango. Intente de nuevo.")
                        
                sistema_uleam.asignar_cupo(usuario_actual, indice)
            except ValueError:
                print("Entrada inválida. Debe ser un número.")
                
        elif opcion_menu == '3' and usuario_actual.estado_cupo == "ASIGNADO":
            sistema_uleam.aceptar_cupo(usuario_actual)
            
        elif opcion_menu == '4' and usuario_actual.estado_cupo == "ASIGNADO":
            sistema_uleam.rechazar_cupo(usuario_actual)

        elif opcion_menu == '5' and usuario_actual.estado_cupo in ["ASIGNADO", "ACEPTADO"]:
            sistema_uleam.cambiar_cupo(usuario_actual)
            
        elif opcion_menu == '6':
            print(usuario_actual.salir())
            usuario_actual = None 
        
        else:
            print("Opción no válida o no disponible en su estado actual.")

# Ejecutar la simulación

simular_sistema()
