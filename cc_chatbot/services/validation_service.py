"""Servicio de validaciones de negocio"""

from typing import Optional, Tuple, Dict

class ValidationService:
    """Maneja todas las validaciones del sistema"""
    
    @staticmethod
    def validar_codigo_cajera(codigo: str, cajeras: dict) -> Tuple[bool, Optional[str]]:
        """
        Valida código de cajera.
        Returns: (es_valido: bool, nombre: Optional[str])
        """
        return (codigo in cajeras, cajeras.get(codigo))
    
    @staticmethod
    def validar_establecimiento(establecimiento: str, validos: list) -> bool:
        """Valida que el establecimiento sea válido"""
        return establecimiento.upper() in [e.upper() for e in validos]
    
    @staticmethod
    def validar_turno(turno: str, turnos_validos: list) -> bool:
        """Valida que el turno sea válido"""
        return turno.upper() in [t.upper() for t in turnos_validos]
    
    @staticmethod
    def validar_numero(texto: str) -> Tuple[bool, Optional[int]]:
        """
        Valida que el texto sea un número válido.
        Returns: (es_valido: bool, numero: Optional[int])
        """
        try:
            texto_limpio = texto.strip()
            if not texto_limpio:
                return (False, None)
            numero = int(texto_limpio)
            if numero < 0:
                return (False, None)
            return (True, numero)
        except ValueError:
            return (False, None)
    
    @staticmethod
    def validar_diferencia(diferencia: int, intentos: int, 
                          umbral: int, max_intentos: int) -> Dict[str, any]:
        """
        Valida la diferencia del cuadre y determina acción.
        
        Returns: {
            'accion': 'repetir' | 'preguntar' | 'finalizar',
            'mensaje': str,
            'tipo': 'faltante' | 'sobrante' | 'perfecto' | None
        }
        """
        abs_diff = abs(diferencia)
        
        # Diferencia grande con intentos disponibles
        if abs_diff > umbral and intentos < max_intentos:
            return {
                'accion': 'repetir',
                'mensaje': f"⚠️ Diferencia mayor a ${umbral:,}.\nDebes intentar nuevamente.",
                'tipo': None
            }
        
        # Diferencia pequeña con intentos disponibles
        if abs_diff <= umbral and intentos < max_intentos:
            return {
                'accion': 'preguntar',
                'mensaje': f"⚠️ Diferencia menor a ${umbral:,}.\n¿Deseas INTENTAR o ACEPTAR?",
                'tipo': None
            }
        
        # Finalizar
        if diferencia < 0:
            return {
                'accion': 'finalizar',
                'mensaje': f"❌ Faltante de ${abs(diferencia):,}.\nDebes colocarlo en el sobre.",
                'tipo': 'faltante'
            }
        elif diferencia > 0:
            return {
                'accion': 'finalizar',
                'mensaje': f"✅ Sobrante de ${diferencia:,}.\nColoca el total en el sobre.",
                'tipo': 'sobrante'
            }
        else:
            return {
                'accion': 'finalizar',
                'mensaje': "✅ Cuadre perfecto. No hay diferencia.",
                'tipo': 'perfecto'
            }