import math


class Mouse:
    def __init__(self, Pantalla):
        self._Pantalla = Pantalla
        self._Zonas = []
        self._Pantalla.onclick(self._hacer_click)

    ###Registrar zonas interactivas
    def registar_zona_circular(self, nombre, obtener_centro, radio, accion):
        if radio <= 0:
            raise ValueError("El radio debe ser mayor que cero")
        self._registar_zona(
            nombre,
            {
                "tipo": "circular",
                "obtener_centro": obtener_centro,
                "radio": radio,
                "accion": accion,
            },
        )

    def registar_zona_rectangular(self, nombre, obtener_limites, accion):
        self._registar_zona(
            nombre,
            {
                "tipo": "rectangular",
                "obtener_limites": obtener_limites,
                "accion": accion,
            },
        )

    def _registar_zona(self, nombre, zona):
        if any(z["nombre"] == nombre for z in self._Zonas):
            raise ValueError(f"Ya existe una zona con el nombre '{nombre}'")
        zona["nombre"] = nombre
        self._Zonas.append(zona)

    ###Deteccion de clicks
    def _hacer_click(self, x, y):
        for zona in reversed(self._Zonas):
            if zona["tipo"] == "circular":
                dentro = self._comprobar_zona_circular(
                    x, y, zona["obtener_centro"](), zona["radio"]
                )
            elif zona["tipo"] == "rectangular":
                dentro = self._comprobar_zona_rectangular(
                    x, y, zona["obtener_limites"]()
                )
            else:
                continue
            if dentro:
                zona["accion"]()
                return zona["nombre"]

    ###Comprobar zonas circulares
    def _comprobar_zona_circular(self, x, y, centro, radio):

        centro_x, centro_y = centro
        distancia = math.sqrt((x - centro_x) ** 2 + (y - centro_y) ** 2)
        return distancia <= radio

    ###Comprobar zonas rectangulares
    def _comprobar_zona_rectangular(self, x, y, limites):
        x_min, y_min, x_max, y_max = limites
        return x_min <= x <= x_max and y_min <= y <= y_max

    ###Eliminacion de zonas
    def eliminar_zona(self, nombre):
        for z in self._Zonas:
            if z["nombre"] == nombre:
                self._Zonas.remove(z)
                return True
        return False
