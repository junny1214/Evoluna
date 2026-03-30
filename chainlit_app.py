# chainlit_app.py - PRINCIPIO DEL ARCHIVO
import os
from dotenv import load_dotenv
load_dotenv()  # Carga las variables del archivo .env

# El resto del código sigue igual...
import chainlit as cl
from core.orquestador import OrquestadorEvoluna
from datetime import datetime
import os

# Diccionario para mantener las instancias por usuario
sesiones = {}

@cl.on_chat_start
async def inicio():
    """Se ejecuta cuando un usuario inicia un chat"""
    
    # Pedir nombre al usuario
    res = await cl.AskUserMessage(
        content="🌙 ¡Hola! Soy **Evoluna**, tu compañera con memoria.\n\n¿Cómo te llamas?", 
        timeout=60
    ).send()
    
    if res:
        nombre_usuario = res['output'].strip().lower()
        
        # Crear orquestador para este usuario
        if nombre_usuario not in sesiones:
            sesiones[nombre_usuario] = OrquestadorEvoluna(nombre_usuario)
            await cl.Message(
                content=f"✨ ¡Encantada de conocerte, **{nombre_usuario.capitalize()}**! Ya podemos empezar a charlar.\n\n*Recuerda: todo lo que hablemos lo guardaré en mi memoria.*"
            ).send()
        else:
            # Usuario ya existente
            orquestador = sesiones[nombre_usuario]
            total_conv = orquestador.perfil.perfil["conversaciones"]["total"]
            await cl.Message(
                content=f"🌸 ¡Bienvenido de nuevo, **{nombre_usuario.capitalize()}**! Hemos tenido {total_conv} conversaciones antes. ¿Cómo has estado?"
            ).send()
        
        # Guardar el nombre en la sesión de Chainlit
        cl.user_session.set("nombre_usuario", nombre_usuario)
        cl.user_session.set("orquestador", sesiones[nombre_usuario])

@cl.on_message
async def procesar_mensaje(mensaje: cl.Message):
    """Se ejecuta por cada mensaje del usuario"""
    
    # Obtener orquestador de la sesión
    orquestador = cl.user_session.get("orquestador")
    nombre_usuario = cl.user_session.get("nombre_usuario")
    
    if not orquestador:
        await cl.Message(content="⚠️ Hubo un error. Por favor, recarga la página.").send()
        return
    
    # Mostrar que está escribiendo
    msg = cl.Message(content="🌙 *Evoluna está pensando...*")
    await msg.send()
    
    # Procesar con Evoluna
    respuesta = orquestador.procesar_mensaje(mensaje.content)
    
    # Actualizar el mensaje con la respuesta real
    msg.content = respuesta
    await msg.update()

@cl.on_chat_end
def fin():
    """Se ejecuta cuando termina el chat"""
    nombre = cl.user_session.get("nombre_usuario")
    if nombre:
        print(f"👋 Usuario {nombre} terminó la conversación")

# Configuración de la interfaz
@cl.set_starters
async def set_starters():
    return [
        cl.Starter(
            label="🙂 Cómo estás",
            message="Hola Evoluna, ¿cómo estás hoy?",
            icon="😊"
        ),
        cl.Starter(
            label="😔 Me siento triste",
            message="Hoy me siento un poco triste",
            icon="😢"
        ),
        cl.Starter(
            label="📚 Recomiéndame un libro",
            message="¿Qué libro me recomiendas? Me gusta la ciencia ficción",
            icon="📖"
        ),
        cl.Starter(
            label="❤️ Hablar de amor",
            message="¿Qué opinas del amor y las relaciones?",
            icon="💕"
        )
    ]

# Personalizar la apariencia (opcional)
@cl.password_auth_callback
def auth_callback(username: str, password: str):
    # Sin autenticación por ahora
    return cl.User(identifier="usuario")