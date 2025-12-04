import time
from datetime import datetime
import winsound
import os


class Lavadora_base:
    def __init__(self, kilos, tipo_ropa, estrato, tiempo_lavado=45, potencia_kw=0.5):
        # Atributos principales del funcionamiento interno
        self._kilos = kilos
        self._tipo_ropa = tipo_ropa

        # Estado privado: solo la lavadora puede modificarlo directamente
        self.__estado = "apagada"

        # Datos que intervienen en el costo y duración del servicio
        self._tiempo_lavado = tiempo_lavado
        self._precio_kilo = 10000
        self._aumento_especial = 0.05
        self._iva = 0.19
        self._potencia_kw = potencia_kw
        self._estrato = estrato

        # Variables auxiliares para llevar los cálculos económicos
        self._costo_sin_iva = 0
        self._costo_aumento = 0
        self._iva_valor = 0
        self._costo_total_servicio = 0
        self._consumo_kwh = 0
        self._costo_energia = 0
        self._utilidad_empresario = 0
        self._total_pagar = 0

    def encender(self):
        """Activa la lavadora y reproduce un sonido de inicio."""
        if self.__estado == "encendida":
            print("Aviso: La lavadora ya estaba encendida.")
            return

        self.__estado = "encendida"
        print("Encendiendo máquina...")

        base_dir = os.path.dirname(__file__)
        sound_path = os.path.join(base_dir, "lavadora_encendido.wav")

        winsound.PlaySound(sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        time.sleep(2)
        winsound.PlaySound(None, 0)

    def _validar_kilos(self):
        """Revisa que la carga ingresada esté dentro del rango permitido."""
        if not (5 <= self._kilos <= 50):
            raise ValueError("La carga debe estar entre 5 y 40 kg.")

    def _llenar(self):
        """Simula proceso de llenado y reproduce un sonido."""
        print("Agregando agua al tambor...")
        base_dir = os.path.dirname(__file__)
        sound_path = os.path.join(base_dir, "lavadora_llenado.wav")

        winsound.PlaySound(sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        time.sleep(6)
        winsound.PlaySound(None, 0)

    def lavar(self):
        """Proceso básico de lavado (puede cambiar en clases hijas)."""
        print("Iniciando ciclo de lavado...")
        base_dir = os.path.dirname(__file__)
        sound_path = os.path.join(base_dir, "lavadora.wav")

        winsound.PlaySound(sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        time.sleep(6)
        winsound.PlaySound(None, 0)

    def _enjuagar(self):
        """Proceso de enjuague de la ropa."""
        print("Realizando enjuague...")
        base_dir = os.path.dirname(__file__)
        sound_path = os.path.join(base_dir, "lavadora_enjuagado.wav")

        try:
            winsound.PlaySound(sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
            time.sleep(6)
            winsound.PlaySound(None, 0)
        except Exception:
            pass

    def _secar(self):
        """Simula el secado y ejecuta sonido."""
        print("Secando prendas...")
        base_dir = os.path.dirname(__file__)
        sound_path = os.path.join(base_dir, "lavadora_secado.wav")

        winsound.PlaySound(sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        time.sleep(5)
        winsound.PlaySound(None, 0)

    def __calcular_costos(self):
        """Calcula los valores económicos del servicio."""
        self._costo_sin_iva = self._kilos * self._precio_kilo

        ropa_con_recargo = ["interior", "pijamas", "vestidos"]
        self._costo_aumento = (
            self._costo_sin_iva * self._aumento_especial
            if self._tipo_ropa.lower() in ropa_con_recargo
            else 0
        )

        subtotal = self._costo_sin_iva + self._costo_aumento
        self._iva_valor = subtotal * self._iva
        self._costo_total_servicio = subtotal + self._iva_valor

        self._utilidad_empresario = self._costo_total_servicio * 0.30

    def __calcular_consumo_energia(self):
        """Calcula energía por estrato y consumo de la máquina."""
        self._consumo_kwh = self._potencia_kw * (self._tiempo_lavado / 60)

        tarifas = {
            2: 867.8,
            3: 737.6,
            4: 867.8,
            5: 1041,
        }

        valor_kwh = tarifas.get(self._estrato, 737.6)
        self._costo_energia = self._consumo_kwh * valor_kwh

    def _mostrar_reporte_cliente(self, nombre_cliente, metodo_lavado):
        """Genera un resumen completo del proceso y los costos."""
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._total_pagar = self._costo_total_servicio + self._costo_energia

        print("\n======= RESUMEN DEL SERVICIO =======")
        print(f"Fecha: {fecha}")
        print(f"Cliente: {nombre_cliente}")
        print(f"Peso lavado: {self._kilos} kg")
        print(f"Tipo de prenda: {self._tipo_ropa}")
        print(f"Método aplicado: {metodo_lavado}")
        print(f"Valor base sin IVA: {self._costo_sin_iva:.0f}")
        print(f"Recargo adicional: {self._costo_aumento:.0f}")
        print(f"IVA: {self._iva_valor:.0f}")
        print(f"Costo servicio: {self._costo_total_servicio:.0f}")
        print(f"Energía consumida: {self._consumo_kwh:.2f} kWh")
        print(f"Costo energético: {self._costo_energia:.0f}")
        print(f"Total a pagar: {self._total_pagar:.0f}")
        print("Gracias por preferir nuestro sistema.")

    def ciclo_terminado(self, nombre_cliente, metodo_lavado, desea_secar=True):
        """Realiza todo el proceso completo de lavado de inicio a fin."""
        try:
            self.encender()
            self._validar_kilos()

            print(f"Procesando ropa tipo: {self._tipo_ropa}")
            self._llenar()
            self.lavar()
            self._enjuagar()

            if desea_secar:
                self._secar()

            self.__calcular_costos()
            self.__calcular_consumo_energia()

            self._mostrar_reporte_cliente(nombre_cliente, metodo_lavado)

            return {
                "cliente": nombre_cliente,
                "kilos": self._kilos,
                "prenda": self._tipo_ropa,
                "lavado": metodo_lavado,
                "costo_sin_iva": self._costo_sin_iva,
                "extra": self._costo_aumento,
                "iva": self._iva_valor,
                "total_servicio": self._costo_total_servicio,
                "energia_kwh": self._consumo_kwh,
                "costo_energia": self._costo_energia,
                "valor_final": self._total_pagar,
                "ganancia": self._utilidad_empresario,
            }

        except ValueError as e:
            print(f"Error detectado: {e}")
            return None
