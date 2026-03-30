# main.py
from core.orquestador import OrquestadorEvoluna
import sys
import os

def limpiar_pantalla():
    """Limpia la pantalla según el sistema operativo"""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    limpiar_pantalla()
    print("=" * 60)
    print("🌙 EVOLUNA - Tu compañero que evoluciona contigo")
    print("=" * 60)
    print("\n📝 ¿Cómo quieres llamarte?")
    nombre_usuario = input("Tu nombre: ").strip() or "usuario"
    
    # Crear ID de usuario basado en el nombre
    usuario_id = nombre_usuario.lower().replace(" ", "_")
    
    print(f"\n🎯 Hola {nombre_usuario}! Iniciando Evoluna...")
    print("-" * 50)
    print("Escribe 'salir' para terminar")
    print("Escribe 'perfil' para ver tu perfil")
    print("-" * 50)
    
    # Crear orquestador para este usuario
    try:
        orquestador = OrquestadorEvoluna(usuario_id)
    except Exception as e:
        print(f"❌ Error al iniciar: {e}")
        print("¿Tienes Ollama ejecutándose? Abre otra terminal y ejecuta 'ollama serve'")
        return
    
    while True:
        try:
            # Obtener mensaje del usuario
            mensaje = input(f"\n👤 {nombre_usuario}: ")
            
            if mensaje.lower() == 'salir':
                print(f"\n🌙 Evoluna: Hasta pronto {nombre_usuario}! Recordaré todo lo que hablamos.")
                break
            
            if mensaje.lower() == 'perfil':
                print("\n📊 Tu perfil actual:")
                print(orquestador.perfil.obtener_resumen())
                continue
            
            if not mensaje.strip():
                continue
            
            # Procesar y obtener respuesta
            print("\n🌙 Evoluna está pensando...")
            respuesta = orquestador.procesar_mensaje(mensaje)
            
            # Mostrar respuesta
            print(f"\n🌙 Evoluna: {respuesta}")
            
        except KeyboardInterrupt:
            print(f"\n\n🌙 Evoluna: Hasta pronto {nombre_usuario}!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            print("Intenta de nuevo...")

if __name__ == "__main__":
    main()