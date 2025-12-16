"""Estados del bot"""

from enum import IntEnum

class Estados(IntEnum):
    """Enumeración de estados del bot"""
    SALUDO = 0
    VERIFY_CODE = 1
    ESTABLECIMIENTO = 2
    TURNO = 3
    VENTAS = 4
    EFECTIVO = 5
    VOUCHERS = 6
    GASTOS = 7
    NEQUI = 8
    DEVOLUCIONES = 9
    NOVEDADES = 10
    RESUMEN = 11
    CONFIRMACION = 12

# Exportar constantes para compatibilidad
SALUDO = Estados.SALUDO
VERIFY_CODE = Estados.VERIFY_CODE
ESTABLECIMIENTO = Estados.ESTABLECIMIENTO
TURNO = Estados.TURNO
VENTAS = Estados.VENTAS
EFECTIVO = Estados.EFECTIVO
VOUCHERS = Estados.VOUCHERS
GASTOS = Estados.GASTOS
NEQUI = Estados.NEQUI
DEVOLUCIONES = Estados.DEVOLUCIONES
NOVEDADES = Estados.NOVEDADES
RESUMEN = Estados.RESUMEN
CONFIRMACION = Estados.CONFIRMACION

__all__ = ['Estados'] + [e.name for e in Estados]
