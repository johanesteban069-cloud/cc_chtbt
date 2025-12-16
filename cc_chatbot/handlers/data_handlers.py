"""Handlers para ingreso de datos numéricos"""

from telegram import Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes
from config import Config
from services import ValidationService
from utils import MessageTemplates
from states import (
    SALUDO, VENTAS, EFECTIVO, VOUCHERS, GASTOS, 
    NEQUI, DEVOLUCIONES, NOVEDADES, CONFIRMACION
)
from .session_manager import reset_session, get_sesion

messages = MessageTemplates()
validation = ValidationService()


async def handle_numero_input(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    campo_actual: dict,
    estado_actual: int,
    estado_siguiente: int,
    estado_anterior: int
):
    """
    Handler genérico para campos numéricos.
    Elimina duplicación de código al manejar todos los campos de manera uniforme.
    """
    texto = update.message.text.strip().upper()
    
    # Comando CANCELAR
    if texto == "CANCELAR":
        await update.message.reply_text(messages.cierre_cancelado())
        reset_session(context)
        return SALUDO
    
    # Comando REPETIR
    if texto == "REPETIR":
        if campo_actual["nombre_anterior"]:
            await update.message.reply_text(
                messages.repetir_campo(campo_actual["nombre_anterior"])
            )
            return estado_anterior
        else:
            await update.message.reply_text(
                messages.repetir_campo(campo_actual["nombre"])
            )
            return estado_actual
    
    # Validar número
    es_valido, numero = validation.validar_numero(texto)
    
    if not es_valido:
        await update.message.reply_text(messages.valor_invalido())
        return estado_actual
    
    # Guardar en sesión
    sesion = get_sesion(context)
    setattr(sesion.cierre, campo_actual["key"], numero)
    
    # Determinar siguiente paso
    idx_actual = next(
        i for i, c in enumerate(Config.CAMPOS_DATOS) 
        if c["key"] == campo_actual["key"]
    )
    
    if idx_actual < len(Config.CAMPOS_DATOS) - 1:
        # Hay más campos numéricos
        siguiente_campo = Config.CAMPOS_DATOS[idx_actual + 1]
        await update.message.reply_text(
            messages.solicitar_campo(siguiente_campo["emoji"], siguiente_campo["nombre"])
        )
        return estado_siguiente
    else:
        # Era el último campo numérico, pasar a novedades
        await update.message.reply_text(messages.solicitar_novedades())
        return NOVEDADES


# Handlers específicos para cada campo
async def ventas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    return await handle_numero_input(
        update, context, Config.CAMPOS_DATOS[0],
        VENTAS, EFECTIVO, VENTAS
    )


async def efectivo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    return await handle_numero_input(
        update, context, Config.CAMPOS_DATOS[1],
        EFECTIVO, VOUCHERS, VENTAS
    )


async def vouchers(update: Update, context: ContextTypes.DEFAULT_TYPE):
    return await handle_numero_input(
        update, context, Config.CAMPOS_DATOS[2],
        VOUCHERS, GASTOS, EFECTIVO
    )


async def gastos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    return await handle_numero_input(
        update, context, Config.CAMPOS_DATOS[3],
        GASTOS, NEQUI, VOUCHERS
    )


async def nequi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    return await handle_numero_input(
        update, context, Config.CAMPOS_DATOS[4],
        NEQUI, DEVOLUCIONES, GASTOS
    )


async def devoluciones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    return await handle_numero_input(
        update, context, Config.CAMPOS_DATOS[5],
        DEVOLUCIONES, NOVEDADES, NEQUI
    )


async def novedades(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler para novedades (campo de texto libre)"""
    texto = update.message.text.strip().upper()
    
    if texto == "CANCELAR":
        await update.message.reply_text(messages.cierre_cancelado())
        reset_session(context)
        return SALUDO
    
    if texto == "REPETIR":
        await update.message.reply_text(messages.repetir_campo("DEVOLUCIONES"))
        return DEVOLUCIONES
    
    # Guardar novedad (texto original, no uppercase)
    sesion = get_sesion(context)
    sesion.cierre.novedades = update.message.text.strip()
    
    # Mostrar resumen
    from utils import KeyboardFactory
    keyboards = KeyboardFactory()
    
    await update.message.reply_text(
        messages.resumen(sesion),
        reply_markup=keyboards.teclado_confirmacion()
    )
    return CONFIRMACION
