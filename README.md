# 🎵 Twitch Requests Widget for Clone Hero

Bring song requests from your Twitch chat directly onto your gameplay screen in **Clone Hero**! 🎸

This project connects in real-time to your Twitch channel's **Channel Points** and logs song requests into a local queue. It features a transparent, borderless desktop widget that overlays on top of Clone Hero without needing to minimize the game, as well as a clean web overlay suitable for **OBS Studio**.

---

## ✨ Features

* **📱 Borderless Widget Mode:** A clean, minimal desktop window with no borders or title bar—perfect for placement in a corner while playing.
* **🖱️ Draggable Overlay:** Drag and reposition the widget anywhere on your screen using the control handle at the top.
* **🌓 Adjustable Opacity:** Regulate the widget's transparency in real-time from 20% to 100% so it never gets in your way.
* **⚙️ Interactive Setup Wizard:** On first launch, the program guides you step-by-step through setting up your Twitch credentials and configuring your custom channel point rewards.
* **🔍 Automatic Channel Detection:** No need to manually find your numerical Twitch ID (`broadcaster_id`)—the script automatically resolves it using your token.
* **🌐 Web Overlay for OBS:** Hosts a local web server (`http://localhost:8000/overlay.html`) that you can add to OBS as a *Browser Source* for a clean, transparent list on stream.

---

## 🖥️ Clone Hero Settings (Important!)

For the widget to overlay properly on top of Clone Hero without disappearing:
1. Open Clone Hero and go to **Video Settings**.
2. Set your fullscreen mode to **`Windowed Fullscreen`** (Borderless).
   * *If using exclusive fullscreen, Windows will force the game window over the widget.*

---

## 🚀 How to Use (Compiled Executables)

If you are using the compiled `.exe` files (located in the `dist` directory):

1. Put **`main.exe`** and **`queue_gui.exe`** in the same folder.
2. Run **`main.exe`**.
3. If it's your first time, the console setup wizard will launch to help you configure Twitch.
4. Once configured, **`main.exe` will automatically launch the widget (`queue_gui.exe`)** and start the local server.
5. Click **`Modo Widget 📱`** or press **`Ctrl + W`** to toggle the transparent borderless mode.
6. **Right-click** anywhere on the widget to open the context menu to adjust settings or exit.

---

## 🛠️ Development (Running from Source)

If you prefer to run the project using Python:

### Requirements
* Python 3.10 or higher.
* Install dependencies:
  ```bash
  pip install websockets requests ttkbootstrap
  ```

### Running the App
Start the main script:
```bash
python main.py
```
*(The script will automatically spawn `queue_gui.py` in the background).*

### Compiling to `.exe`
To compile your own executable files using PyInstaller:
```bash
# Compile the main server/listener (with console window)
pyinstaller --onefile main.py

# Compile the GUI widget (without console window)
pyinstaller --onefile --noconsole queue_gui.py
```
Compiled files will be saved in the `dist` directory.

---

## 📂 Configuration file (`config.json`)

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

---

## 🎥 OBS Studio Integration

To display the requests queue on stream:
1. Keep `main.exe` open.
2. In OBS, add a **Browser** source.
3. Enter the URL: `http://localhost:8000/overlay.html`.
4. Set the dimensions to width `350` and height `600`.
5. It will render transparently and update automatically in real-time.

---

## 📄 License

This project is licensed under the MIT License. Feel free to clone, modify, and share it with your community.

---
*Built for streamers and Clone Hero players.* 🎸
