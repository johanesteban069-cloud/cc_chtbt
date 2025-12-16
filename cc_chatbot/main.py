"""
Bot de Cuadre de Caja - Arquitectura Modular Completa
Entry point de la aplicación
"""

import os
import logging
from telegram.ext import (
    Application,
    ApplicationBuilder,
    ConversationHandler,
    MessageHandler,
    filters
)

# Importar estados
from states import (
    SALUDO, VERIFY_CODE, ESTABLECIMIENTO, TURNO,
    VENTAS, EFECTIVO, VOUCHERS, GASTOS, NEQUI, DEVOLUCIONES,
    NOVEDADES, CONFIRMACION
)

# Importar handlers
from handlers import (
    saludo, verify_code,
    guardar_establecimiento, guardar_turno,
    ventas, efectivo, vouchers, gastos, nequi, devoluciones,
    novedades, confirmacion
)

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Token del bot
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError(
        "⚠️ No se encontró BOT_TOKEN en las variables de entorno.\n"
        "Configura: export BOT_TOKEN='tu_token_aqui'"
    )


def create_conversation_handler() -> ConversationHandler:
    """Crea y configura el ConversationHandler del bot"""
    
    return ConversationHandler(
        entry_points=[
            MessageHandler(filters.TEXT & ~filters.COMMAND, saludo)
        ],
        
        states={
            SALUDO: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, saludo)
            ],
            VERIFY_CODE: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, verify_code)
            ],
            ESTABLECIMIENTO: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, guardar_establecimiento)
            ],
            TURNO: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, guardar_turno)
            ],
            VENTAS: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, ventas)
            ],
            EFECTIVO: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, efectivo)
            ],
            VOUCHERS: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, vouchers)
            ],
            GASTOS: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, gastos)
            ],
            NEQUI: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, nequi)
            ],
            DEVOLUCIONES: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, devoluciones)
            ],
            NOVEDADES: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, novedades)
            ],
            CONFIRMACION: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, confirmacion)
            ],
        },
        
        fallbacks=[
            MessageHandler(filters.TEXT & ~filters.COMMAND, saludo)
        ],
        
        per_user=True,
        per_chat=True,
    )


async def error_handler(update, context):
    """Handler global de errores"""
    logger.error(f"Error en update {update}: {context.error}", exc_info=context.error)
    
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "😕 Ocurrió un error inesperado.\n"
            "Por favor, escribe cualquier mensaje para comenzar de nuevo."
        )


def main():
    """Función principal - Inicia el bot"""
    
    logger.info("=" * 70)
    logger.info("🤖 Bot de Cuadre de Caja - Arquitectura Modular")
    logger.info("=" * 70)
    
    # Crear aplicación
    logger.info("📦 Creando aplicación del bot...")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    # Configurar handlers
    logger.info("🔄 Configurando conversation handler...")
    conv_handler = create_conversation_handler()
    app.add_handler(conv_handler)
    
    # Error handler
    app.add_error_handler(error_handler)
    
    # Información de inicio
    logger.info("✅ Bot iniciado correctamente")
    logger.info("📁 Directorio de datos: ./data/")
    logger.info("📊 Módulos cargados:")
    logger.info("   - models (CierreData, Sesion)")
    logger.info("   - services (ValidationService, StorageService)")
    logger.info("   - handlers (auth, config, data, confirmation)")
    logger.info("   - utils (MessageTemplates, KeyboardFactory)")
    logger.info("💬 Esperando mensajes...")
    logger.info("=" * 70)
    
    # Iniciar polling
    app.run_polling(allowed_updates=["message"])


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("\n👋 Bot detenido por el usuario")
    except Exception as e:
        logger.error(f"❌ Error fatal: {e}", exc_info=True)
        raise

