from typing import Dict, List

class Config:
    """Configuración centralizada"""
    
    CAJERAS: Dict[str, str] = {
        "1234": "Ana",
        "5678": "Laura",
        "9999": "María"
    }
    
    ESTABLECIMIENTOS: List[str] = [
        "CHOCOLATE",
        "DCACHE",
        "FETICHE",
        "MOON",
        "PLENITUD",
    ]
    
    TURNOS: List[str] = ["DÍA", "TARDE", "NOCHE"]
    
    UMBRAL_DIFERENCIA: int = 10000
    MAX_INTENTOS: int = 2
    
    # Campos de datos en orden
    CAMPOS_DATOS = [
        {"nombre": "VENTAS", "emoji": "💰", "key": "ventas"},
        {"nombre": "EFECTIVO", "emoji": "💵", "key": "efectivo"},
        {"nombre": "VOUCHERS", "emoji": "📲", "key": "vouchers"},
        {"nombre": "GASTOS", "emoji": "💸", "key": "gastos"},
        {"nombre": "NEQUI", "emoji": "📲", "key": "nequi"},
        {"nombre": "DEVOLUCIONES", "emoji": "🔄", "key": "devoluciones"},
    ]