"""Handlers de autenticación"""

from telegram import Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes
from config import Config
from services import ValidationService
from utils import MessageTemplates, KeyboardFactory
from states import VERIFY_CODE, ESTABLECIMIENTO, SALUDO
from .session_manager import reset_session, get_sesion

messages = MessageTemplates()
keyboards = KeyboardFactory()
validation = ValidationService()


async def saludo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler inicial del bot"""
    reset_session(context)
    await update.message.reply_text(
        messages.saludo_inicial(),
        reply_markup=ReplyKeyboardRemove()
    )
    return VERIFY_CODE


async def verify_code(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Verifica el código de la cajera"""
    code = update.message.text.strip()
    
    if code.lower() == "salir":
        await update.message.reply_text(messages.queda_pendiente())
        return SALUDO
    
    es_valido, nombre = validation.validar_codigo_cajera(code, Config.CAJERAS)
    
    if not es_valido:
        await update.message.reply_text(messages.codigo_invalido())
        return VERIFY_CODE
    
    sesion = get_sesion(context)
    sesion.cajera_codigo = code
    sesion.cajera_nombre = nombre
    
    await update.message.reply_text(
        messages.saludo_cajera(nombre),
        reply_markup=keyboards.teclado_establecimientos(Config.ESTABLECIMIENTOS)
    )
    return ESTABLECIMIENTO