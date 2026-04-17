# Manual de Usuario

## 1. Introducción

Este programa es una aplicación de chat en consola que se conecta al modelo de lenguaje `llama-3.3-70b-versatile` usando la API de Groq. Permite enviar preguntas desde la terminal y recibir respuestas con formato de color.

## 2. Requisitos previos

Antes de usar el programa, necesitas:

- Python 3.10 o superior instalado.
- Conexión a Internet.
- Una clave de API válida de Groq.
- Las librerías de Python necesarias:
  - `groq`
  - `colorama`

## 3. Instalación de dependencias

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
pip install groq
pip install colorama
```

Si usas Windows y tienes varias versiones de Python, puedes usar:

```bash
py -m pip install groq
py -m pip install colorama
```

## 4. Configuración de la API Key

1. Abre el archivo `main.py` en un editor de texto.
2. Busca la línea:

```python
cliente = Groq(api_key="TU_CLAVE_AQUI")
```

3. Reemplaza `TU_CLAVE_AQUI` con tu clave real de Groq, por ejemplo:

```python
cliente = Groq(api_key="gsk_abc123def456...")
```

4. Guarda el archivo.

> Importante: mantén tu clave de API en privado y no la compartas públicamente.

## 5. Ejecución del programa

Desde la terminal, sitúate en la carpeta del proyecto y ejecuta:

```bash
py main.py
```

El programa mostrará en pantalla el mensaje inicial y te pedirá que escribas tu pregunta.

## 6. Uso básico

1. Cuando aparezca el mensaje:

   `Escribe tu pregunta:`

   escribe tu pregunta o comando.

2. Presiona Enter.

3. El programa enviará tu mensaje al modelo y mostrará la respuesta.

4. Repite el proceso con nuevas preguntas.

5. Para salir del programa, escribe cualquiera de estas opciones:

   - `salir`
   - `exit`
   - `quit`

## 7. Qué hace el programa internamente

El programa realiza estos pasos:

1. Limpia la pantalla y prepara la consola para mostrar el chat.
2. Inicializa un historial de conversación con un mensaje del sistema que define el comportamiento del asistente.
3. Pide una pregunta al usuario.
4. Agrega el mensaje del usuario al historial.
5. Envía el historial completo al modelo de Groq.
6. Recibe la respuesta del modelo.
7. Formatea la respuesta:
   - si una línea está entre `**`, la muestra como subtítulo con color.
   - el resto del texto se imprime en blanco.
8. Guarda la respuesta del asistente en el historial.

## 8. Ejemplo de interacción

```text
--- Proyecto de Lenguajes de Programación (UCLA) ---
(Escribe 'salir' para finalizar)

Escribe tu pregunta: ¿Qué es Python?

Respuesta del modelo:
Python es un lenguaje de programación de alto nivel...
------------------------------
```

Luego puedes escribir otra pregunta para continuar la conversación.

## 9. Problemas comunes y soluciones

- Si el programa no inicia:
  - Asegúrate de estar en la carpeta correcta.
  - Comprueba que Python está instalado.
  - Verifica que `py main.py` sea el comando correcto para tu instalación.

- Si aparece un error relacionado con `groq`:
  - Asegúrate de haber instalado `groq`.
  - Revisa que la clave de API sea válida y esté bien escrita.

- Si el texto no se muestra con colores en Windows:
  - Asegúrate de tener `colorama` instalado.
  - Vuelve a instalar la librería con `pip install colorama`.

## 10. Consejos adicionales

- Si quieres mejorar el programa, puedes:
  - agregar registro de conversaciones en un archivo.
  - usar variables de entorno para la clave de API.
  - implementar validación de entrada más robusta.

- Para ejecutar en sistemas que no son Windows, el comando `py main.py` puede reemplazarse por `python main.py`.
