"""Modelo de datos para cierre de caja"""

from dataclasses import dataclass

@dataclass
class CierreData:
    """Representa los datos de un cierre de caja"""
    
    ventas: int = 0
    efectivo: int = 0
    vouchers: int = 0
    gastos: int = 0
    nequi: int = 0
    devoluciones: int = 0
    novedades: str = ""
    
    def calcular_diferencia(self) -> int:
        """
        Calcula la diferencia del cuadre.
        Positivo = faltante, Negativo = sobrante
        """
        total_salidas = (self.efectivo + self.vouchers + 
                        self.gastos + self.nequi + self.devoluciones)
        return self.ventas - total_salidas
    
    def to_dict(self) -> dict:
        """Convierte a diccionario para persistencia"""
        return {
            "ventas": self.ventas,
            "efectivo": self.efectivo,
            "vouchers": self.vouchers,
            "gastos": self.gastos,
            "nequi": self.nequi,
            "devoluciones": self.devoluciones,
            "novedades": self.novedades,
            "diferencia": self.calcular_diferencia()
        }
    
    def __str__(self) -> str:
        return (f"Ventas: ${self.ventas:,} | "
                f"Efectivo: ${self.efectivo:,} | "
                f"Diferencia: ${self.calcular_diferencia():,}")