# 🎵 Twitch Requests Widget for Clone Hero

Language: [English](#english-version) | [Español](#versión-en-español)

---

## English Version

Bring song requests from your Twitch chat directly onto your gameplay screen in **Clone Hero**! 🎸

This project connects in real-time to your Twitch channel's **Channel Points** and logs song requests into a local queue. It features a transparent, borderless desktop widget that overlays on top of Clone Hero without needing to minimize the game, as well as a clean web overlay suitable for **OBS Studio**.

### ✨ Features

* **📱 Borderless Widget Mode:** A clean, minimal desktop window with no borders or title bar—perfect for placement in a corner while playing.
* **🖱️ Draggable Overlay:** Drag and reposition the widget anywhere on your screen using the control handle at the top.
* **🌓 Adjustable Opacity:** Regulate the widget's transparency in real-time from 20% to 100% so it never gets in your way.
* **⚙️ Interactive Setup Wizard:** On first launch, the program guides you step-by-step through setting up your Twitch credentials and configuring your custom channel point rewards.
* **🔍 Automatic Channel Detection:** No need to manually find your numerical Twitch ID (`broadcaster_id`)—the script automatically resolves it using your token.
* **🌐 Web Overlay for OBS:** Hosts a local web server (`http://localhost:8000/overlay.html`) that you can add to OBS as a *Browser Source* for a clean, transparent list on stream.

### 🖥️ Clone Hero Settings (Important!)

For the widget to overlay properly on top of Clone Hero without disappearing:
1. Open Clone Hero and go to **Video Settings**.
2. Set your fullscreen mode to **`Windowed Fullscreen`** (Borderless).
   * *If using exclusive fullscreen, Windows will force the game window over the widget.*

### 🚀 How to Use (Compiled Executables)

If you are using the compiled `.exe` files (located in the `dist` directory):

1. Put **`main.exe`** and **`queue_gui.exe`** in the same folder.
2. Run **`main.exe`**.
3. If it's your first time, the console setup wizard will launch to help you configure Twitch.
4. Once configured, **`main.exe` will automatically launch the widget (`queue_gui.exe`)** and start the local server.
5. Click **`Modo Widget 📱`** or press **`Ctrl + W`** to toggle the transparent borderless mode.
6. **Right-click** anywhere on the widget to open the context menu to adjust settings or exit.

### 🛠️ Development (Running from Source)

#### Requirements
* Python 3.10 or higher.
* Install dependencies:
  ```bash
  pip install websockets requests ttkbootstrap
  ```

#### Running the App
Start the main script:
```bash
python main.py
```
*(The script will automatically spawn `queue_gui.py` in the background).*

#### Compiling to `.exe`
To compile your own executable files using PyInstaller:
```bash
# Compile the main server/listener (with console window)
pyinstaller --onefile main.py

# Compile the GUI widget (without console window)
pyinstaller --onefile --noconsole queue_gui.py
```
Compiled files will be saved in the `dist` directory.

### 📂 Configuration file (`config.json`)

Your credentials are saved locally in a `config.json` file in the executable's directory with the following structure:

```json
{
    "client_id": "your_client_id_here",
    "token": "your_access_token_here",
    "broadcaster_id": "your_twitch_channel_id",
    "valid_rewards": [
        "Pide una canción",
        "Pide tu canción >15 minutos"
    ]
}
```

### 🎥 OBS Studio Integration

To display the requests queue on stream:
1. Keep `main.exe` open.
2. In OBS, add a **Browser** source.
3. Enter the URL: `http://localhost:8000/overlay.html`.
4. Set the dimensions to width `350` and height `600`.
5. It will render transparently and update automatically in real-time.

---

## Versión en Español

¡Lleva las peticiones de canciones de tu chat de Twitch directamente a tu pantalla de juego en **Clone Hero**! 🎸

Este proyecto se conecta en tiempo real a los **Puntos de Canal** de tu Twitch y guarda las peticiones en una cola local. Incluye un widget de escritorio semi-transparente que puedes superponer al juego sin minimizarlo, además de un overlay web transparente ideal para añadir a **OBS Studio**.

### ✨ Características

* **📱 Modo Widget Flotante:** Un widget de escritorio súper limpio, sin bordes ni barra de título, ideal para poner en una esquina mientras juegas.
* **🖱️ Arrastrable e Interactivo:** Puedes mover el widget a donde quieras haciendo clic sostenido y arrastrando desde su barra de control.
* **🌓 Opacidad Ajustable:** Regula la transparencia del widget en tiempo real desde el 20% al 100% para que no te estorbe al jugar.
* **⚙️ Asistente de Configuración:** Al iniciar por primera vez (o si falta la configuración), el programa te guiará paso a paso para conectar tu cuenta de Twitch y configurar tus recompensas personalizadas.
* **🔍 Detección de Canal Automática:** No necesitas buscar tu ID numérico de Twitch (`broadcaster_id`), el script lo resuelve por ti en base a tu Token.
* **🌐 Web Overlay para OBS:** Sirve un archivo HTML local (`http://localhost:8000/overlay.html`) que puedes meter a OBS como *Browser Source* para que tus espectadores vean la cola con un diseño estético y transparente.

### 🖥️ Requisito indispensable en Clone Hero

Para que el widget se dibuje por encima del juego y no se oculte al hacer clic:
1. Abre Clone Hero y ve a las **Opciones de Video**.
2. Configura el modo de pantalla completa en **`Windowed Fullscreen`** (Pantalla Completa en Ventana / Sin bordes).

### 🚀 Cómo usar (Ejecutables compilados)

Si estás usando los archivos `.exe` compilados (en la carpeta `dist`):

1. Coloca **`main.exe`** y **`queue_gui.exe`** en la misma carpeta.
2. Ejecuta **`main.exe`**.
3. Si es tu primera vez, el asistente por consola se iniciará automáticamente para ayudarte a conectar Twitch.
4. Al finalizar, **`main.exe` abrirá automáticamente el widget flotante (`queue_gui.exe`)** y el servidor local.
5. Haz clic en **`Modo Widget 📱`** o presiona **`Ctrl + W`** para volverlo transparente y ocultar los bordes.
6. Haz **clic derecho** sobre el widget para abrir el menú de opciones o para cerrar el programa.

### 🛠️ Desarrollo (Ejecutar desde el código fuente)

#### Requisitos
* Python 3.10 o superior instalado.
* Instalar las dependencias necesarias:
  ```bash
  pip install websockets requests ttkbootstrap
  ```

#### Ejecución
Inicia el script principal:
```bash
python main.py
```
*(El script ejecutará automáticamente `queue_gui.py` en segundo plano).*

#### Compilación a `.exe`
Si deseas compilar tus propios ejecutables usando PyInstaller:
```bash
# Compilar el programa principal (con consola de Windows)
pyinstaller --onefile main.py

# Compilar el widget de interfaz (sin consola / ventana limpia)
pyinstaller --onefile --noconsole queue_gui.py
```
Los ejecutables resultantes aparecerán en la carpeta `dist`.

### 📂 Archivo de Configuración (`config.json`)

Los datos se guardan de forma local en un archivo `config.json` en la raíz del ejecutable con la siguiente estructura:

```json
{
    "client_id": "tu_client_id_aqui",
    "token": "tu_access_token_aqui",
    "broadcaster_id": "tu_id_de_canal_twitch",
    "valid_rewards": [
        "Pide una canción",
        "Pide tu canción >15 minutos"
    ]
}
```

### 🎥 Integración con OBS Studio

Para mostrar la lista de pedidos en tu transmisión de streaming:
1. Mantén `main.exe` abierto.
2. Añade una fuente de tipo **Navegador (Browser Source)** en OBS.
3. Introduce la dirección: `http://localhost:8000/overlay.html`.
4. Configura el tamaño en `350` de ancho por `600` de alto.
5. ¡Listo! OBS la renderizará de forma transparente.

---
*Hecho para streamers y guitarristas de Clone Hero.* 🎸
