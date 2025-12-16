"""Gestor de sesiones"""

from telegram.ext import ContextTypes
from models import Sesion

def reset_session(context: ContextTypes.DEFAULT_TYPE):
    """Resetea la sesión del usuario"""
    context.user_data.clear()
    context.user_data["sesion"] = Sesion()

def get_sesion(context: ContextTypes.DEFAULT_TYPE) -> Sesion:
    """Obtiene la sesión actual"""
    if "sesion" not in context.user_data:
        context.user_data["sesion"] = Sesion()
    return context.user_data["sesion"]
