from telegram import ReplyKeyboardMarkup
from datetime import datetime

# =========================
# ESTADOS
# =========================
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

# =========================
# CONFIGURACIÓN SIMPLE
# =========================
CAJERAS = {
    "1234": "Ana",
    "5678": "Laura",
    "9999": "María"
}

ESTABLECIMIENTOS = [
    "CHOCOLATE",
    "DCACHE",
    "FETICHE",
    "MOON",
    "PLENITUD",
]

# =========================
# UTILIDADES
# =========================
def reset_session(context):
    context.user_data.clear()
    context.user_data["intentos"] = 1

def teclado(opciones):
    return ReplyKeyboardMarkup(
        [[o] for o in opciones],
        one_time_keyboard=True,
        resize_keyboard=True
    )

# =========================
# FLUJO
# =========================
async def saludo(update, context):
    reset_session(context)
    await update.message.reply_text(
        "👋 Hola, bienvenida.\n\nPor favor ingresa tu CÓDIGO de cajera:"
    )
    return VERIFY_CODE


async def verify_code(update, context):
    code = update.message.text.strip()

    if code.lower() == "salir":
        await update.message.reply_text(
            "👋 Queda pendiente tu cuadre. Cuando quieras, escribe nuevamente."
        )
        return SALUDO

    if code not in CAJERAS:
        await update.message.reply_text(
            "❌ Código incorrecto. Inténtalo nuevamente o escribe SALIR."
        )
        return VERIFY_CODE

    context.user_data["cajera"] = CAJERAS[code]

    await update.message.reply_text(
        f"✅ Hola {CAJERAS[code]}.\n\nSelecciona el establecimiento:",
        reply_markup=teclado(ESTABLECIMIENTOS)
    )
    return ESTABLECIMIENTO


async def guardar_establecimiento(update, context):
    context.user_data["establecimiento"] = update.message.text

    await update.message.reply_text(
        "🕒 Selecciona tu turno:",
        reply_markup=teclado(["DÍA", "TARDE", "NOCHE"])
    )
    return TURNO


async def guardar_turno(update, context):
    context.user_data["turno"] = update.message.text.upper()

    # 🔒 INICIALIZAMOS TODOS LOS CAMPOS DESDE EL INICIO
    context.user_data["data"] = {
        "ventas": 0,
        "efectivo": 0,
        "vouchers": 0,
        "gastos": 0,
        "nequi": 0,
        "devoluciones": 0,
        "novedades": ""
    }

    await update.message.reply_text("💰 Ingresa las VENTAS del día:")
    return VENTAS


# =========================
# INGRESO DE DATOS
# =========================
# ===================== FUNCIONES DE ENTRADA =====================

async def ventas(update, context):
    text = update.message.text.strip().upper()

    if text == "CANCELAR":
        await update.message.reply_text(
            "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
        )
        context.user_data.clear()
        return SALUDO

    if text == "REPETIR":
        await update.message.reply_text("🧾 Ingresa nuevamente VENTAS:")
        return VENTAS

    if not text.isdigit():
        await update.message.reply_text(
            "⚠️ Valor inválido. Ingresa un número, o escribe REPETIR o CANCELAR."
        )
        return VENTAS

    context.user_data["data"]["ventas"] = int(text)
    await update.message.reply_text("💰 Ingresa EFECTIVO:")
    return EFECTIVO


async def efectivo(update, context):
    text = update.message.text.strip().upper()

    if text == "CANCELAR":
        await update.message.reply_text(
            "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
        )
        context.user_data.clear()
        return SALUDO

    if text == "REPETIR":
        await update.message.reply_text("🧾 Ingresa nuevamente VENTAS DEL DIA:")
        return VENTAS

    if not text.isdigit():
        await update.message.reply_text(
            "⚠️ Valor inválido. Ingresa un número, o escribe REPETIR o CANCELAR."
        )
        return EFECTIVO

    context.user_data["data"]["efectivo"] = int(text)
    await update.message.reply_text("📲 Ingresa VOUCHERS:")
    return VOUCHERS


async def vouchers(update, context):
    text = update.message.text.strip().upper()

    if text == "CANCELAR":
        await update.message.reply_text(
            "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
        )
        context.user_data.clear()
        return SALUDO

    if text == "REPETIR":
        await update.message.reply_text("🧾 Ingresa nuevamente EFECTIVO:")
        return EFECTIVO

    if not text.isdigit():
        await update.message.reply_text(
            "⚠️ Valor inválido. Ingresa un número, o escribe REPETIR o CANCELAR."
        )
        return VOUCHERS

    context.user_data["data"]["vouchers"] = int(text)
    await update.message.reply_text("💸 Ingresa GASTOS:")
    return GASTOS


async def gastos(update, context):
    text = update.message.text.strip().upper()

    if text == "CANCELAR":
        await update.message.reply_text(
            "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
        )
        context.user_data.clear()
        return SALUDO

    if text == "REPETIR":
        await update.message.reply_text("🧾 Ingresa nuevamente VOUCHERS:")
        return VOUCHERS

    if not text.isdigit():
        await update.message.reply_text(
            "⚠️ Valor inválido. Ingresa un número, o escribe REPETIR o CANCELAR."
        )
        return GASTOS

    context.user_data["data"]["gastos"] = int(text)
    await update.message.reply_text("📲 Ingresa NEQUI:")
    return NEQUI


async def nequi(update, context):
    text = update.message.text.strip().upper()

    if text == "CANCELAR":
        await update.message.reply_text(
            "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
        )
        context.user_data.clear()
        return SALUDO

    if text == "REPETIR":
        await update.message.reply_text("🧾 Ingresa nuevamente GASTOS:")
        return GASTOS

    if not text.isdigit():
        await update.message.reply_text(
            "⚠️ Valor inválido. Ingresa un número, o escribe REPETIR o CANCELAR."
        )
        return NEQUI

    context.user_data["data"]["nequi"] = int(text)
    await update.message.reply_text("🔄 Ingresa DEVOLUCIONES:")
    return DEVOLUCIONES


async def devoluciones(update, context):
    text = update.message.text.strip().upper()

    if text == "CANCELAR":
        await update.message.reply_text(
            "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
        )
        context.user_data.clear()
        return SALUDO

    if text == "REPETIR":
        await update.message.reply_text("🧾 Ingresa nuevamente NEQUI:")
        return NEQUI

    if not text.isdigit():
        await update.message.reply_text(
            "⚠️ Valor inválido. Ingresa un número, o escribe REPETIR o CANCELAR."
        )
        return DEVOLUCIONES

    context.user_data["data"]["devoluciones"] = int(text)
    await update.message.reply_text("📋 Ahora ingresa cualquier novedad si hubo, o escribe NINGUNA:")
    return NOVEDADES


async def novedades(update, context):
    text = update.message.text.strip().upper()  # <-- definir 'text'

    if text == "CANCELAR":
        await update.message.reply_text(
            "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
        )
        context.user_data.clear()
        return SALUDO

    if text == "REPETIR":
        await update.message.reply_text("🧾 Ingresa nuevamente DEVOLUCIONES:")
        return DEVOLUCIONES

    # Guardar la novedad tal cual la escribió la cajera
    context.user_data["data"]["novedades"] = update.message.text

    # Continuar al resumen
    return await resumen(update, context)


# =========================
# RESUMEN Y CIERRE
# =========================
async def resumen(update, context):
    d = context.user_data["data"]
    fecha = datetime.now().strftime("%Y-%m-%d")

    resumen_text = (
        f"📋 Resumen del cierre\n\n"
        f"📅 Fecha: {fecha}\n"
        f"👤 Cajera: {context.user_data['cajera']}\n"
        f"🏪 Establecimiento: {context.user_data['establecimiento']}\n"
        f"🕒 Turno: {context.user_data['turno']}\n\n"
        f"Ventas: ${d['ventas']}\n"
        f"Efectivo: ${d['efectivo']}\n"
        f"Vouchers: ${d['vouchers']}\n"
        f"Gastos: ${d['gastos']}\n"
        f"Nequi: ${d['nequi']}\n"
        f"Devoluciones: ${d['devoluciones']}\n"
        f"Novedades: {d['novedades']}"
    )

    await update.message.reply_text(
        resumen_text,
        reply_markup=teclado(["CONFIRMAR", "REPETIR TODO", "CANCELAR"])
    )
    return CONFIRMACION


async def confirmacion(update, context):
    choice = update.message.text.upper()
    d = context.user_data["data"]

    if choice == "REPETIR TODO":
        context.user_data["intentos"] += 1
        await update.message.reply_text("🔄 Repetimos todo.\n\n💰 Ingresa VENTAS:")
        return VENTAS

    if choice == "CANCELAR":
        await update.message.reply_text("❌ Cierre cancelado.")
        return SALUDO

    if choice != "CONFIRMAR":
        await update.message.reply_text("Opción inválida.")
        return CONFIRMACION

    diff = (
        d["ventas"]
        - d["efectivo"]
        - d["vouchers"]
        - d["gastos"]
        - d["nequi"]
        - d["devoluciones"]
    )

    if abs(diff) > 10000 and context.user_data["intentos"] < 2:
        context.user_data["intentos"] += 1
        await update.message.reply_text(
            "⚠️ Diferencia mayor a $10.000.\nDebes intentar nuevamente."
        )
        return VENTAS

    if abs(diff) <= 10000 and context.user_data["intentos"] < 2:
        await update.message.reply_text(
            "⚠️ Diferencia menor a $10.000.\n¿Deseas INTENTAR o ACEPTAR?",
            reply_markup=teclado(["INTENTAR", "ACEPTAR"])
        )
        return CONFIRMACION

    if diff < 0:
        await update.message.reply_text(
            f"❌ Faltante de ${abs(diff)}.\nDebes colocarlo en el sobre."
        )
    else:
        await update.message.reply_text(
            f"✅ Sobrante de ${diff}.\nColoca el total en el sobre."
        )

    await update.message.reply_text("👋 Cierre finalizado. ¡Gracias!")
    return SALUDO
