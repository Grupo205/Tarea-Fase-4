# =============================================================================
# Sistema Integral de Gestion de Clientes, Servicios y Reservas
# Empresa: Software FJ
# Autor: Equipo de Desarrollo 
# Descripcion:
# Sistema orientado a objetos sin base de datos que implementa:
# - Abstraccion 
# - Herencia
# - Polimorfismo 
# - Encapsulacion
# - Manejo avanzado de excepciones
# - Registro de logs
# ===================================================================================

from abc import ABC, abstractmethod
from datetime import datetime
import logging

# ====================================================================================
# CONFIGURACION DE LOGS
# =====================================================================================

logging.basicConfig(
    filename="softwarefj_logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ======================================================================================
# EXCEPCIONES PERSONALIZADAS 
# ========================================================================================

class ClienteError(Exception):
    pass

class ServicioError(Exception):
    pass

class ReservaError(Exception):
    pass

# ========================================================================================
# CLASE ABSTRACTA PERSONA
# ======================================================================================

class Persona(ABC):

    @abstractmethod
    def mostrar_datos(self):
        pass

# =========================================================================================
# CLASE CLIENTE
# ============================================================================================

class Cliente(Persona):

    def __init__(self, nombre, correo, telefono):

        try:
            if not nombre.strip():
                raise ClienteError("El nombre no puede estar vacio.")
            
            if "@" not in correo:
                raise ClienteError("Correo electronico invalido.")
            
            if not telefono.isdigit():
                raise ClienteError("El telefono solo debe contener numeros.")
            
            self.__nombre = nombre
            self.__correo = correo
            self.__telefono = telefono 

            logging.info(f"Cliente registrado: {nombre}")


        except ClienteError as e:
            logging.error(f"Error al crear cliente: {e}")
            raise

    # Encapsulacion
    @property
    def nombre(self):
        return self.__nombre
    
    @property
    def correo(self):
        return self.__correo
    
    @property
    def telefono(self):
        return self.__telefono
    
    def mostrar_datos(self):
        return f"Cliente: {self.__nombre} | Correo: {self.__correo}"
    
# =============================================================================
# CLASE ABSTRACTA SERVICIO
# ============================================================================

class Servicio(ABC):

    def __init__(self, nombre, tarifa):

        if tarifa <= 0:
            raise ServicioError("La tarifa debe ser mayor que cero.")
        
        self.nombre = nombre
        self.tarifa = tarifa

    @abstractmethod
    def calcular_costo(self, tiempo):
        pass

    @abstractmethod
    def descripcion(self):
        pass

# =============================================================================
# SERVICIO 1: RESERVA DE SALAS
# ============================================================================

class ReservaSala(Servicio):

    def __init__(self, nombre, tarifa, capacidad):

        super().__init__(nombre, tarifa)

        if capacidad <= 0:
            raise ServicioError("Capacidad invalida.")
        
        self.capacidad = capacidad

    def calcular_costo(self, horas, impuesto=0):

        costo = self.tarifa * horas
        return costo + (costo * impuesto)
    
    def descripcion(self):
        return f"Sala con capacidad para {self.capacidad} personas."
    

# ===========================================================================
# SERVICIO 2: ALQUILER DE EQUIPOS
# =============================================================================

class AlquilerEquipo(Servicio):

    def __init__(self, nombre, tarifa, tipo_equipo):

        super().__init__(nombre, tarifa)
        self.tipo_equipo = tipo_equipo

    def calcular_costo(self, dias, descuento=0):

        costo = self.tarifa * dias
        return costo -descuento
    
    def descripcion(self):
        return f"Alquiler de equipo tipo: {self.tipo_equipo}"
    

# ===========================================================================
# SERVICIO 3: ASESORIA ESPECIALIZADA
# ==========================================================================

class AsesoriaEspecializada(Servicio):

    def __init__(self, nombre, tarifa, especialista):

        super().__init__(nombre, tarifa)
        self.especialista = especialista

    def calcular_costo(self, horas, impuesto=0.19):

        subtotal = self.tarifa * horas
        return subtotal + (subtotal * impuesto)
    
    def descripcion(self):
        return f"Asesoria realizada por {self.especialista}"
    

# ==============================================================================
# CLASE RESERVA 
# =============================================================================

class Reserva:
    
    def __init__(self, cliente, servicio, duracion):

        try: 

            if not isinstance(cliente, Cliente):
                raise ReservaError("Cliente invalido.")
            
            if not isinstance(servicio, Servicio):
                raise ReservaError("Servicio invalido.")
            
            if duracion <= 0:
                raise ReservaError("La duracion debe ser mayor que cero.")
            
            self.cliente = cliente
            self.servicio = servicio
            self.duracion = duracion
            self.estado = "Pendiente"

            logging.info(
                f"Reserva creada para {cliente.nombre}"
            )        

        except ReservaError as e:
            logging.error(f"Error al crear reserva: {e}")
            raise

    def confirmar(self):

        try: 
            if self.estado == "Cancelada":
                raise ReservaError(
                    "No se puede confirmar una reserva cancelada."
                )
            
            self.estado = "Confirmada"

            logging.info(
                f"Reserva confirmada para {self.cliente.nombre}"
            )

        except ReservaError as e:
            logging.error(e)
            print(e)

    def cancelar(self):
        
        self.estado = "Cancelada"

        logging.warning(
            f"Reserva cancelada para {self.cliente.nombre}"
        )
        
    def procesar_pago(self):

        try:
            costo = self.servicio.calcular_costo(self.duracion)

        except Exception as e:

            logging.error(f"Error calculando costo: {e}")

            raise ReservaError(
                "No fue posible procesar el pago."
            ) from e
        
        else:

            print(f"Pago procesado correctamente: ${costo}")

            logging.info(
                f"Pago exitoso para {self.cliente.nombre}"
            )

        finally:

            print("Finalizando proceso de pago...\n")

# =======================================================================
# LISTAS INTERNAS
# =======================================================================

clientes = []
servicios = []
reservas = []

# ========================================================================
# FUNCIONES AUXILIARES
# =========================================================================

def registrar_cliente(nombre, correo, telefono):

    try:
        cliente = Cliente(nombre, correo, telefono)
        clientes.append(cliente)

        print("Cliente registrado correctamente.\n")

    except Exception as e:
        print(f"Error registrado cliente: {e}\n")

def crear_servicio(servicio):

    try: 
        servicios.append(servicio)

        print(
            f"Servicio '{servicio.nombre}' creado correctamente.\n"
        )

    except Exception as e:
        logging.error(e)
        print(f"Error creando servicio: {e}\n")
              
def crear_reserva(cliente, servicio, duracion):

    try: 

        reserva = Reserva(cliente, servicio, duracion)
        reservas.append(reserva)

        reserva.confirmar()
        reserva.procesar_pago()

    except Exception as e:
        
        logging.error(f"Error en reservas: {e}")
        
        print(f"No fue posible crear reserva: {e}\n")


# ===============================================================
# SIMULACION DE OPERACIONES
# ==============================================================
print ("\n========= SOFTWARE FJ ==========\n")

# 1 Registro valido
registrar_cliente(
    "Carlos Perez",
    "carlos@gmail.com",
    "3204567890"
)
              
# 2 Registro invalido
registrar_cliente(
    "",
    "correo_invalido",
    "abc123"
)

# 3 Registro valido
registrar_cliente(
    "Ana Torres",
    "ana@gmail.com",
    "3001234567"
)   

# 4 Servicio valido
try:
    sala = ReservaSala(
        "Sala Ejecutiva",
        100,
        20
    )

    crear_servicio(sala)

except Exception as e: 
    print(e)

# 5 Servicio invalido
try: 
    equipo_malo = AlquilerEquipo(
        "Computador",
        -50,
        "Portatil"
    )

    crear_servicio(equipo_malo)

except Exception as e:
    print(f"Servicio invalido: {e}\n")

# 6 Servicio valido
try: 
    asesoria = AsesoriaEspecializada(
        "Asesoria Python",
        200,
        "Ingeniero Senior"
    )

    crear_servicio(asesoria)

except Exception as e:
    print(e)

# 7 Reserva valida 
crear_reserva(
    clientes[0],
    sala,
    3
)

# 8 Reserva invalida
try:
    crear_reserva(
        clientes[0],
        sala,
        -5
    )
        
except Exception as e:
    print(e)

# 9 Reserva valida
crear_reserva(
    clientes[1],
    asesoria,
    2
)

# 10 Reserva con error de cliente
try: 
    crear_reserva(
        "Cliente falso",
        asesoria,
        2
    )     

except Exception as e:
    print(e)

# ===========================================================
# MOSTRAR RESUMEN
# ============================================================
print("=============== RESUMEN ================\n")

print(f"Clientes registrados: {len(clientes)}")

print(f"Servicios registrados: {len(servicios)}")
print(f"Reservas realizadas: {len(reservas)}")

print("\nSistema ejecutado correctamente.")
print("Revisar archivo 'softwarefj_logs.txt' para ver logs.")
        
        