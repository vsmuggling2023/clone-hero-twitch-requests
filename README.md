# 🎵 Twitch Requests Widget for Clone Hero

¡Lleva las peticiones de canciones de tu chat de Twitch directamente a tu pantalla de juego en **Clone Hero**! 🎸

Este proyecto se conecta en tiempo real a los **Puntos de Canal** de tu Twitch y guarda las peticiones en una cola local. Incluye un widget de escritorio semi-transparente que puedes superponer al juego sin minimizarlo, además de un overlay web transparente ideal para añadir a **OBS Studio**.

---

## ✨ Características

* **📱 Modo Widget Flotante:** Un widget de escritorio súper limpio, sin bordes ni barra de título, ideal para poner en una esquina mientras juegas.
* **🖱️ Arrastrable e Interactivo:** Puedes mover el widget a donde quieras haciendo clic sostenido y arrastrando desde su barra de control.
* **🌓 Opacidad Ajustable:** Regula la transparencia del widget en tiempo real desde el 20% al 100% para que no te estorbe al jugar.
* **⚙️ Asistente de Configuración:** Al iniciar por primera vez (o si falta la configuración), el programa te guiará paso a paso para conectar tu cuenta de Twitch y configurar tus recompensas personalizadas.
* **🔍 Detección de Canal Automática:** No necesitas buscar tu ID numérico de Twitch (`broadcaster_id`), el script lo resuelve por ti en base a tu Token.
* **🌐 Web Overlay para OBS:** Sirve un archivo HTML local (`http://localhost:8000/overlay.html`) que puedes meter a OBS como *Browser Source* para que tus espectadores vean la cola con un diseño estético y transparente.

---

## 🖥️ Requisito indispensable en Clone Hero

Para que el widget se dibuje por encima del juego y no se oculte al hacer clic:
1. Abre Clone Hero y ve a las **Opciones de Video**.
2. Configura el modo de pantalla completa en **`Windowed Fullscreen`** (Pantalla Completa en Ventana / Sin bordes).

---

## 🚀 Cómo usar (Ejecutables compilados)

Si compilaste el programa a `.exe` (los archivos quedan en la carpeta `dist`):

1. Coloca **`main.exe`** y **`queue_gui.exe`** en la misma carpeta.
2. Ejecuta **`main.exe`**.
3. El programa detectará si necesitas configurarlo por primera vez y te guiará en la consola.
4. Una vez configurado, **`main.exe` abrirá automáticamente el widget flotante (`queue_gui.exe`)** y conectará el servidor.
5. Haz clic en **`Modo Widget 📱`** o presiona **`Ctrl + W`** para volverlo transparente y ocultar los bordes.
6. Haz **clic derecho** sobre el widget para abrir el menú de opciones o para cerrar el programa.

---

## 🛠️ Desarrollo (Ejecutar desde el código fuente)

Si prefieres ejecutar el código directamente con Python:

### Requisitos
* Python 3.10 o superior instalado.
* Instalar las dependencias necesarias:
  ```bash
  pip install websockets requests ttkbootstrap
  ```

### Ejecución
Solo debes iniciar el script principal:
```bash
python main.py
```
*(El script ejecutará automáticamente `queue_gui.py` en segundo plano).*

### Compilación a `.exe`
Si deseas compilar tus propios ejecutables usando PyInstaller:
```bash
# Compilar el programa principal (con consola)
pyinstaller --onefile main.py

# Compilar el widget de interfaz (sin consola / ventana limpia)
pyinstaller --onefile --noconsole queue_gui.py
```
Los ejecutables resultantes aparecerán en la carpeta `dist`.

---

## 📂 Archivo de Configuración (`config.json`)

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

---

## 🎥 Integración con OBS Studio

Para mostrar la lista de pedidos en tu transmisión de streaming:
1. Mantén `main.exe` abierto.
2. Añade una fuente de tipo **Navegador (Browser Source)** en OBS.
3. Introduce la dirección: `http://localhost:8000/overlay.html`.
4. Define el tamaño en `350` de ancho por `600` de alto.
5. ¡Listo! OBS la renderizará de forma transparente.

---

## 📄 Licencia

Este proyecto está disponible bajo la licencia MIT. Siéntete libre de clonarlo, modificarlo y compartirlo con tu comunidad.

---
*Hecho para streamers y guitarristas de Clone Hero.* 🎸
