"""Factory para teclados de Telegram"""

from telegram import ReplyKeyboardMarkup
from typing import List

class KeyboardFactory:
    """Crea teclados personalizados para el bot"""
    
    @staticmethod
    def crear_teclado(opciones: List[str]) -> ReplyKeyboardMarkup:
        """Crea un teclado genérico con las opciones dadas"""
        return ReplyKeyboardMarkup(
            [[opcion] for opcion in opciones],
            one_time_keyboard=True,
            resize_keyboard=True
        )
    
    @staticmethod
    def teclado_establecimientos(establecimientos: List[str]) -> ReplyKeyboardMarkup:
        """Crea teclado de establecimientos"""
        return KeyboardFactory.crear_teclado(establecimientos)
    
    @staticmethod
    def teclado_turnos(turnos: List[str]) -> ReplyKeyboardMarkup:
        """Crea teclado de turnos"""
        return KeyboardFactory.crear_teclado(turnos)
    
    @staticmethod
    def teclado_confirmacion() -> ReplyKeyboardMarkup:
        """Crea teclado de confirmación final"""
        return KeyboardFactory.crear_teclado(["CONFIRMAR", "REPETIR TODO", "CANCELAR"])
    
    @staticmethod
    def teclado_intentar_aceptar() -> ReplyKeyboardMarkup:
        """Crea teclado para intentar o aceptar diferencia"""
        return KeyboardFactory.crear_teclado(["INTENTAR", "ACEPTAR"])

