"""Handlers de configuración inicial"""

from telegram import Update
from telegram.ext import ContextTypes
from config import Config
from services import ValidationService
from utils import MessageTemplates, KeyboardFactory
from states import ESTABLECIMIENTO, TURNO, VENTAS
from .session_manager import get_sesion

messages = MessageTemplates()
keyboards = KeyboardFactory()
validation = ValidationService()


async def guardar_establecimiento(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Guarda el establecimiento seleccionado"""
    establecimiento = update.message.text.strip()
    
    if not validation.validar_establecimiento(establecimiento, Config.ESTABLECIMIENTOS):
        await update.message.reply_text(
            "⚠️ Establecimiento no válido. Selecciona uno de la lista.",
            reply_markup=keyboards.teclado_establecimientos(Config.ESTABLECIMIENTOS)
        )
        return ESTABLECIMIENTO
    
    sesion = get_sesion(context)
    sesion.establecimiento = establecimiento.upper()
    
    await update.message.reply_text(
        messages.seleccionar_turno(),
        reply_markup=keyboards.teclado_turnos(Config.TURNOS)
    )
    return TURNO


async def guardar_turno(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Guarda el turno seleccionado"""
    turno = update.message.text.strip()
    
    if not validation.validar_turno(turno, Config.TURNOS):
        await update.message.reply_text(
            "⚠️ Turno no válido. Selecciona uno de la lista.",
            reply_markup=keyboards.teclado_turnos(Config.TURNOS)
        )
        return TURNO
    
    sesion = get_sesion(context)
    sesion.turno = turno.upper()
    
    primer_campo = Config.CAMPOS_DATOS[0]
    await update.message.reply_text(
        messages.solicitar_campo(primer_campo["emoji"], primer_campo["nombre"])
    )
    return VENTAS