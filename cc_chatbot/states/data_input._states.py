class DataInputState(BaseState):
    """Estado genérico para ingreso de datos numéricos"""
    
    def __init__(self, validation_service: ValidationService, 
                 campo_nombre: str, 
                 emoji: str,
                 siguiente_estado: EstadoBot,
                 estado_anterior: EstadoBot,
                 mensaje_campo_anterior: str):
        super().__init__(validation_service)
        self.campo_nombre = campo_nombre
        self.emoji = emoji
        self.siguiente_estado = siguiente_estado
        self.estado_anterior = estado_anterior
        self.mensaje_campo_anterior = mensaje_campo_anterior
    
    async def handle(self, update, context):
        texto = update.message.text.strip().upper()
        
        # Manejo de comandos especiales
        if texto == "CANCELAR":
            await update.message.reply_text(
                "❌ Cierre cancelado.\n\nCuando quieras, escribe un saludo para iniciar nuevamente."
            )
            context.user_data.clear()
            return EstadoBot.SALUDO
        
        if texto == "REPETIR":
            await update.message.reply_text(
                f"🧾 Ingresa nuevamente {self.mensaje_campo_anterior}:"
            )
            return self.estado_anterior
        
        # Validación del número
        es_valido, numero = self.validation.validar_numero(texto)
        
        if not es_valido:
            await update.message.reply_text(
                "⚠️ Valor inválido. Ingresa un número, o escribe REPETIR o CANCELAR."
            )
            return None  # Permanece en el mismo estado
        
        # Guardar dato
        if "cierre" not in context.user_data:
            context.user_data["cierre"] = CierreData()
        
        setattr(context.user_data["cierre"], self.campo_nombre.lower(), numero)
        
        # Avanzar al siguiente estado
        await update.message.reply_text(
            f"{self.emoji} Ingresa {self.campo_nombre}:"
        )
        return self.siguiente_estado