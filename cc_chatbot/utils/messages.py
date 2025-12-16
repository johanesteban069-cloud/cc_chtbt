"""Templates de mensajes del bot"""

class MessageTemplates:
    """Genera mensajes estandarizados para el bot"""
    
    @staticmethod
    def saludo_inicial() -> str:
        return "👋 Hola, bienvenida.\n\nPor favor ingresa tu CÓDIGO de cajera:"
    
    @staticmethod
    def codigo_invalido() -> str:
        return "❌ Código incorrecto. Inténtalo nuevamente o escribe SALIR."
    
    @staticmethod
    def saludo_cajera(nombre: str) -> str:
        return f"✅ Hola {nombre}.\n\nSelecciona el establecimiento:"
    
    @staticmethod
    def seleccionar_turno() -> str:
        return "🕒 Selecciona tu turno:"
    
    @staticmethod
    def solicitar_campo(emoji: str, nombre: str) -> str:
        return f"{emoji} Ingresa {nombre}:"
    
    @staticmethod
    def valor_invalido() -> str:
        return "⚠️ Valor inválido. Ingresa un número, o escribe REPETIR o CANCELAR."
    
    @staticmethod
    def repetir_campo(nombre: str) -> str:
        return f"🧾 Ingresa nuevamente {nombre}:"
    
    @staticmethod
    def cierre_cancelado() -> str:
        return "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
    
    @staticmethod
    def solicitar_novedades() -> str:
        return "📋 Ahora ingresa cualquier novedad si hubo, o escribe NINGUNA:"
    
    @staticmethod
    def repetir_todo() -> str:
        return "🔄 Repetimos todo.\n\n💰 Ingresa VENTAS:"
    
    @staticmethod
    def resumen(sesion) -> str:
        """Genera el mensaje de resumen del cierre"""
        d = sesion.cierre
        diferencia = d.calcular_diferencia()
        
        return (
            f"📋 Resumen del cierre\n\n"
            f"📅 Fecha: {sesion.fecha.strftime('%Y-%m-%d')}\n"
            f"👤 Cajera: {sesion.cajera_nombre}\n"
            f"🏪 Establecimiento: {sesion.establecimiento}\n"
            f"🕒 Turno: {sesion.turno}\n\n"
            f"Ventas: ${d.ventas:,}\n"
            f"Efectivo: ${d.efectivo:,}\n"
            f"Vouchers: ${d.vouchers:,}\n"
            f"Gastos: ${d.gastos:,}\n"
            f"Nequi: ${d.nequi:,}\n"
            f"Devoluciones: ${d.devoluciones:,}\n"
            f"Novedades: {d.novedades}\n\n"
            f"💵 Diferencia: ${diferencia:,}"
        )
    
    @staticmethod
    def cierre_finalizado() -> str:
        return "👋 Cierre finalizado. ¡Gracias!"
    
    @staticmethod
    def opcion_invalida() -> str:
        return "Opción inválida."
    
    @staticmethod
    def queda_pendiente() -> str:
        return "👋 Queda pendiente tu cuadre. Cuando quieras, escribe nuevamente."
        