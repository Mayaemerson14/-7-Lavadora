from lavadoras_hijas import Lavadora_estandar, Lavadora_inteligente

class sistema_lava_smart:
    """
    Controlador principal del sistema de lavandería.
    Gestiona la atención de usuarios, crea las lavadoras necesarias
    y recopila la información para el informe administrativo.
    """

    def __init__(self):
        # Variables acumuladoras para estadísticas internas
        self._total_clientes = 0
        self._acumulado_iva = 0
        self._acumulado_utilidad = 0

        # Registro de pagos individuales
        self._historial_facturacion = []

    def _crear_lavadora(self, tipo_lavadora, kilos, tipo_ropa, estrato):
        """
        Crea la lavadora adecuada según la selección del usuario.
        Devuelve un objeto Lavadora_estandar o Lavadora_inteligente.
        """
        if tipo_lavadora == "estandar":
            return Lavadora_estandar(kilos, tipo_ropa, estrato)
        elif tipo_lavadora == "inteligente":
            return Lavadora_inteligente(kilos, tipo_ropa, estrato)
        else:
            raise ValueError("La opción de lavadora seleccionada no existe.")

    def atender_cliente(self):
        """Proceso principal que guía la atención del cliente paso a paso."""

        nombre_cliente = input("Nombre del cliente: ")

        # Validación de kilos
        try:
            kilos = float(input("Ingrese los kilos de ropa (5–40): "))
        except ValueError:
            print("Error: El valor ingresado para los kilos no es válido.")
            return

        tipo_ropa = input("Tipo de prenda (diario, interior, vestidos, etc.): ")

        # Validación de estrato
        try:
            estrato = int(input("Estrato (2–5): "))
        except ValueError:
            print("Error: Estrato inválido.")
            return

        # Mensaje de selección de lavadora
        print("\nSeleccione el tipo de lavadora:")
        print("1. Lavadora Estándar")
        print("2. Lavadora Inteligente")

        opcion = input("Opción: ")

        if opcion == "1":
            tipo_lavadora = "estandar"
        elif opcion == "2":
            tipo_lavadora = "inteligente"
        else:
            print("Selección incorrecta.")
            return

        # Crear la lavadora según la opción del cliente
        lavadora = self._crear_lavadora(tipo_lavadora, kilos, tipo_ropa, estrato)

        # Opción para secar
        desea_secar = input("¿Desea incluir el secado? (s/n): ").strip().lower() == "s"

        # Ejecutar ciclo completo
        resumen = lavadora.ciclo_terminado(nombre_cliente, tipo_lavadora, desea_secar)

        if resumen is None:
            # Si ocurrió un error en el ciclo, se detiene el proceso
            return

        # Acumular información estadística
        self._total_clientes += 1
        self._acumulado_iva += resumen["iva_cobrado"]
        self._acumulado_utilidad += resumen["utilidad_empresario"]

        # Registrar pago del usuario
        self._historial_facturacion.append({
            "nombre": resumen["nombre_cliente"],
            "total": resumen["total_pagar"]
        })

    def mostrar_reporte_administrador(self):
        """Muestra un resumen final de toda la actividad del día."""

        print("\n========= INFORME GENERAL =========")
        print(f"Clientes atendidos: {self._total_clientes}")
        print(f"Total IVA recaudado: {self._acumulado_iva:.0f}")
        print(f"Ganancia (30%): {self._acumulado_utilidad:.0f}")
        print("\nDetalle por cliente:")

        for factura in self._historial_facturacion:
            print(f" - {factura['nombre']} pagó: {factura['total']:.0f}")
