from abc import ABC, abstractmethod
from enum import Enum

class EstadoBot(Enum):
    """Enumeración de estados del bot"""
    SALUDO = "saludo"
    VERIFY_CODE = "verify_code"
    ESTABLECIMIENTO = "establecimiento"
    TURNO = "turno"
    VENTAS = "ventas"
    EFECTIVO = "efectivo"
    VOUCHERS = "vouchers"
    GASTOS = "gastos"
    NEQUI = "nequi"
    DEVOLUCIONES = "devoluciones"
    NOVEDADES = "novedades"
    RESUMEN = "resumen"
    CONFIRMACION = "confirmacion"


class BaseState(ABC):
    """Clase base para manejo de estados"""
    
    def __init__(self, validation_service: ValidationService):
        self.validation = validation_service
    
    @abstractmethod
    async def handle(self, update, context):
        """Maneja el estado actual"""
        pass
    
    def puede_cancelar(self) -> bool:
        """Indica si se puede cancelar desde este estado"""
        return True
    
    def puede_repetir(self) -> bool:
        """Indica si se puede repetir desde este estado"""
        return True