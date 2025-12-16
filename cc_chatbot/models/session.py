"""Modelo de sesión de usuario"""

from dataclasses import dataclass, field
from datetime import datetime
from .cierre import CierreData

@dataclass
class Sesion:
    """Representa una sesión de cuadre de caja"""
    
    cajera_nombre: str = ""
    cajera_codigo: str = ""
    establecimiento: str = ""
    turno: str = ""
    cierre: CierreData = field(default_factory=CierreData)
    intentos: int = 1
    fecha: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> dict:
        """Convierte a diccionario para persistencia"""
        return {
            "fecha": self.fecha.isoformat(),
            "cajera_nombre": self.cajera_nombre,
            "cajera_codigo": self.cajera_codigo,
            "establecimiento": self.establecimiento,
            "turno": self.turno,
            "datos": self.cierre.to_dict(),
            "intentos": self.intentos
        }
    
    def reset(self):
        """Resetea la sesión"""
        self.cajera_nombre = ""
        self.cajera_codigo = ""
        self.establecimiento = ""
        self.turno = ""
        self.cierre = CierreData()
        self.intentos = 1
        self.fecha = datetime.now()