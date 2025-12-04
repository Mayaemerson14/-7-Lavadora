from Lavadora_padre import Lavadora_base  # Se importa la clase principal que sirve de base para todas las lavadoras


class Lavadora_estandar(Lavadora_base):
    """
    Representa una lavadora convencional.
    Esta clase aprovecha toda la lógica definida en Lavadora_base y únicamente
    redefine el método lavar para demostrar polimorfismo.
    """

    def lavar(self):
        """
        Sobrescribe el método lavar de la clase padre, pero realmente
        reutiliza el comportamiento original llamando a super().
        Esto permite mantener el proceso estándar sin cambiarlo.
        """
        super().lavar()


class Lavadora_inteligente(Lavadora_base):
    """
    Representa una lavadora con sensores.
    Extiende el funcionamiento de la lavadora base e incluye detección automática
    del tipo de prenda antes del proceso.
    """

    def __init__(self, kilos, tipo_ropa, estrato, tiempo_lavado=45, potencia_kw=0.5):
        # Se inicializan los atributos comunes llamando al constructor de la clase padre
        super().__init__(kilos, tipo_ropa, estrato, tiempo_lavado, potencia_kw)

    def detectar_tipo_ropa(self):
        """
        Simula un sistema de sensores que identifica el tipo de ropa ingresada.
        No cambia el tipo, solo lo muestra como si fuera detectado automáticamente.
        """
        print(f"Sensor detecta tipo de prenda: {self._tipo_ropa}")

    def lavar(self):
        """
        Reutiliza el lavado estándar de la clase base.
        Gracias al polimorfismo, esta versión es llamada cuando el objeto es inteligente.
        """
        super().lavar()

    def ciclo_terminado(self, nombre_cliente, metodo_lavado, desea_secar=True):
        """
        Ejecuta todo el procedimiento de lavado pero agrega la etapa de sensores.
        Reutiliza la mayor parte del comportamiento del ciclo base.
        """

        try:
            # Encendido normal
            self.encender()

            # Validación del peso permitido
            self._validar_kilos()

            # Los sensores verifican el tipo de prenda
            self.detectar_tipo_ropa()

            # Información previa al ciclo
            print(f"Tipo de ropa ingresada: {self._tipo_ropa}")
            print(f"Tarifa por kilogramo: {self._precio_kilo}")

            # Llenado con sonido
            self._llenar()

            # Lavado polimórfico
            self.lavar()

            # Enjuague
            self._enjuagar()

            # Secado opcional
            if desea_secar:
                self._secar()

            # Cálculo de costos y consumo energético
            self._Lavadora_base__calcular_costos()
            self._Lavadora_base__calcular_consumo_energia()

            # Reporte final para el cliente
            self._mostrar_reporte_cliente(nombre_cliente, metodo_lavado)

            # Se envía un diccionario al administrador del sistema
            return {
                "nombre_cliente": nombre_cliente,
                "kilos": self._kilos,
                "tipo_ropa": self._tipo_ropa,
                "metodo_lavado": metodo_lavado,
                "costo_sin_iva": self._costo_sin_iva,
                "costo_aumento": self._costo_aumento,
                "iva_cobrado": self._iva_valor,
                "costo_total_servicio": self._costo_total_servicio,
                "consumo_kwh": self._consumo_kwh,
                "costo_energia": self._costo_energia,
                "total_pagar": self._total_pagar,
                "utilidad_empresario": self._utilidad_empresario,
            }

        except ValueError as error:
            # Si hay un error de validación, se informa y se termina el proceso
            print(f"Hubo un problema con el ciclo de lavado: {error}")
            return None
