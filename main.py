from groq import Groq
import os
# Importamos colorama para asegurar que los colores funcionen en Windows
from colorama import init, Fore, Style

# Inicializa colorama
init(autoreset=True)

# Configuración del modelo y credenciales
modelo_exigido = "llama-3.3-70b-versatile"
cliente = Groq(api_key="TU_CLAVE_AQUI")

# Historial de conversación para mantener el contexto
mensajes = [{"role": "system", "content": "Eres un asistente útil y claro."}]

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

# Función simple para agregar mensajes al historial
def agregar_al_historial(rol, texto):
    mensajes.append({"role": rol, "content": texto})

# Inicio del programa
limpiar_pantalla()
print("--- Proyecto de Lenguajes de Programación (UCLA) ---")
print("(Escribe 'salir' para finalizar)\n")

while True:
    try:
        # a) El usuario ingresa un mensaje (Azul + Negrita)
        # Usamos Fore.BLUE y Style.BRIGHT de colorama
        mensaje = input(f"{Fore.BLUE}{Style.BRIGHT}Escribe tu pregunta:{Style.RESET_ALL} ")

        if mensaje.lower() in ["salir", "exit", "quit"]:
            print("\nCerrando el programa...")
            break

        # Añadir el mensaje del usuario al historial
        agregar_al_historial("user", mensaje)

        # b) y c) Conexión y envío
        print(f"Conectando con Llama 3.3...")
        
        respuesta_api = cliente.chat.completions.create(
            messages=mensajes,
            model=modelo_exigido
        )

        # d) y e) Procesamiento y Muestra
        resultado = respuesta_api.choices[0].message.content

        # Quita asteriscos de negrita en Markdown para subtítulos
        def imprimir_respuesta_limpia(texto):
            for linea in texto.splitlines():
                linea_strip = linea.strip()
                if linea_strip.startswith("**") and linea_strip.endswith("**"):
                    titulo = linea_strip[2:-2].strip()
                    print(f"{Fore.LIGHTCYAN_EX}{Style.BRIGHT}{titulo}{Style.RESET_ALL}")
                else:
                    print(f"{Fore.WHITE}{linea.replace('**', '')}")

        # Subtítulo en Azul + Negrita (sin asteriscos)
        print(f"\n{Fore.BLUE}{Style.BRIGHT}Respuesta del modelo:{Style.RESET_ALL}")
        print()
        # Respuesta procesada para eliminar los ** de énfasis
        imprimir_respuesta_limpia(resultado)
        print("-" * 30)

        # Guardar la respuesta del modelo en el historial
        agregar_al_historial("assistant", resultado)

    except Exception as e:
        print(f"\nError en la ejecución: {e}")
        break