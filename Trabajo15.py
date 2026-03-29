
# SISTEMA DE CONTROL

class NodoArticulo:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self.stock = stock
        self.sig = None


class Almacen:
    def __init__(self):
        self.inicio = None

    def insertar_articulo(self, nombre, stock):
        nuevo = NodoArticulo(nombre, stock)
        nuevo.sig = self.inicio
        self.inicio = nuevo
        print(f"Artículo añadido: {nombre} ({stock})")

    def ver_articulos(self):
        aux = self.inicio
        print("\nLista de artículos:")
        while aux:
            print(f"{aux.nombre}: {aux.stock}")
            aux = aux.sig

    def descontar_stock(self, nombre, cantidad):
        aux = self.inicio
        while aux:
            if aux.nombre == nombre:
                aux.stock -= cantidad
                return True
            aux = aux.sig
        return False

# COLA (SOLICITUDES)

class Solicitud:
    def __init__(self, usuario, articulo, cantidad):
        self.usuario = usuario
        self.articulo = articulo
        self.cantidad = cantidad

class ColaSolicitudes:
    def __init__(self):
        self.lista = []

    def agregar(self, solicitud):
        self.lista.append(solicitud)
        print(f"Solicitud registrada: {solicitud.usuario} -> {solicitud.articulo}")

    def atender(self):
        if self.vacia():
            return None
        return self.lista.pop(0)

    def vacia(self):
        return len(self.lista) == 0


# PILA (REGISTRO)

class Registro:
    def __init__(self):
        self.datos = []

    def guardar(self, accion):
        self.datos.append(accion)

    def eliminar(self):
        if self.vacia():
            return None
        return self.datos.pop()

    def vacia(self):
        return len(self.datos) == 0

# SISTEMA GENERAL


class ControlAlmacen:
    def __init__(self):
        self.almacen = Almacen()
        self.solicitudes = ColaSolicitudes()
        self.registro = Registro()

    def agregar_articulo(self, nombre, stock):
        self.almacen.insertar_articulo(nombre, stock)
        self.registro.guardar(f"Ingreso {nombre}")

    def nueva_solicitud(self, usuario, articulo, cantidad):
        s = Solicitud(usuario, articulo, cantidad)
        self.solicitudes.agregar(s)

    def procesar_solicitud(self):
        s = self.solicitudes.atender()

        if s is None:
            print("No hay solicitudes pendientes")
            return

        if self.almacen.descontar_stock(s.articulo, s.cantidad):
            print(f"Solicitud atendida: {s.usuario}")
            self.registro.guardar(f"Atendido {s.usuario}")
        else:
            print("Artículo no disponible")

    def deshacer_accion(self):
        accion = self.registro.eliminar()
        if accion:
            print(f"Revirtiendo: {accion}")
        else:
            print("No hay acciones para revertir")

    def mostrar_almacen(self):
        self.almacen.ver_articulos()

# EJECUCIÓN 

control = ControlAlmacen()

# agregar artículos
control.agregar_articulo("Teclado", 15)
control.agregar_articulo("Monitor", 8)

# solicitudes
control.nueva_solicitud("Carlos", "Teclado", 3)
control.nueva_solicitud("María", "Monitor", 2)

# procesar
control.procesar_solicitud()
control.procesar_solicitud()

# mostrar
control.mostrar_almacen()

# deshacer
control.deshacer_accion()