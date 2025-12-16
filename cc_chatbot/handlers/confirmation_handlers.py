"""Handlers de confirmación final"""

from telegram import Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes
import logging
from config import Config
from services import ValidationService, StorageService
from utils import MessageTemplates, KeyboardFactory
from states import SALUDO, VENTAS, CONFIRMACION
from .session_manager import reset_session, get_sesion

logger = logging.getLogger(__name__)
messages = MessageTemplates()
keyboards = KeyboardFactory()
validation = ValidationService()
storage = StorageService()


async def confirmacion(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler para la confirmación final del cierre"""
    choice = update.message.text.strip().upper()
    sesion = get_sesion(context)
    
    # REPETIR TODO
    if choice == "REPETIR TODO":
        sesion.intentos += 1
        await update.message.reply_text(
            messages.repetir_todo(),
            reply_markup=ReplyKeyboardRemove()
        )
        return VENTAS
    
    # CANCELAR
    if choice == "CANCELAR":
        await update.message.reply_text(messages.cierre_cancelado())
        reset_session(context)
        return SALUDO
    
    # INTENTAR
    if choice == "INTENTAR":
        sesion.intentos += 1
        await update.message.reply_text(
            messages.repetir_todo(),
            reply_markup=ReplyKeyboardRemove()
        )
        return VENTAS
    
    # ACEPTAR o CONFIRMAR
    if choice not in ["ACEPTAR", "CONFIRMAR"]:
        await update.message.reply_text(
            messages.opcion_invalida(),
            reply_markup=keyboards.teclado_confirmacion()
        )
        return CONFIRMACION
    
    # Validar diferencia
    diferencia = sesion.cierre.calcular_diferencia()
    resultado = validation.validar_diferencia(
        diferencia,
        sesion.intentos,
        Config.UMBRAL_DIFERENCIA,
        Config.MAX_INTENTOS
    )
    
    # Procesar según acción
    if resultado['accion'] == 'repetir':
        sesion.intentos += 1
        await update.message.reply_text(
            resultado['mensaje'] + "\n\n💰 Ingresa VENTAS:",
            reply_markup=ReplyKeyboardRemove()
        )
        return VENTAS
    
    elif resultado['accion'] == 'preguntar':
        await update.message.reply_text(
            resultado['mensaje'],
            reply_markup=keyboards.teclado_intentar_aceptar()
        )
        return CONFIRMACION
    
    else:  # finalizar
        # Guardar en archivo
        guardado = storage.guardar_cierre(sesion)
        
        if not guardado:
            logger.error("Error al guardar cierre")
            await update.message.reply_text(
                "⚠️ Hubo un problema al guardar el cierre. "
                "Por favor, reporta estos datos manualmente."
            )
        
        # Mensajes finales
        await update.message.reply_text(
            resultado['mensaje'],
            reply_markup=ReplyKeyboardRemove()
        )
        await update.message.reply_text(messages.cierre_finalizado())
        
        reset_session(context)
        return SALUDO
