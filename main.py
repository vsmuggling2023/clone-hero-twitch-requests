import asyncio
import websockets
import json
import requests
import os
from http.server import SimpleHTTPRequestHandler, HTTPServer
import threading
import subprocess
import sys
import io
import webbrowser

# Forzar UTF-8 en la consola de Windows para admitir emojis sin caídas
if sys.platform.startswith("win"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

def get_base_dir():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    else:
        return os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------
# CARGAR CONFIGURACIÓN DESDE ARCHIVO EXTERNO
# ---------------------------------------------------------

CONFIG_FILE = "config.json"

# Valores globales que se cargarán de config.json
CLIENT_ID = ""
BROADCASTER_ID = ""
TOKEN = ""
VALID_REWARDS = [
    "Pide una canción",
    "Pide tu canción >15 minutos"
]

def setup_wizard():
    base_dir = get_base_dir()
    config_path = os.path.join(base_dir, CONFIG_FILE)
    
    print("\n" + "="*60)
    print("           CONFIGURACIÓN INICIAL DE TWITCH REQUESTS")
    print("="*60)
    
    ans = input("¿Tienes tu token, client_id, broadcaster_id? (s/n): ").strip().lower()
    
    if ans == 's' or ans == 'si' or ans == 'sí':
        print("\n¿Deseas ingresar los datos por esta consola (1) o creaste el archivo config.json manualmente (2)?")
        opc = input("Selecciona una opción (1 o 2): ").strip()
        if opc == '2':
            print(f"\n[INFO] Por favor, abre el archivo '{CONFIG_FILE}', escribe tus datos y guárdalo.")
            input("Presiona ENTER una vez que hayas guardado el archivo para continuar...")
            return True
    else:
        print("\n[INFO] Redirigiendo a https://twitchtokengenerator.com/ ...")
        print("[AVISO] En la consola debes buscar el permiso 'channel:read:redemptions' y oprimir 'Generate Token'.")
        webbrowser.open("https://twitchtokengenerator.com/")
        input("\nPresiona ENTER cuando hayas obtenido tu Access Token y Client ID...")

    # Preguntar por los datos por consola para rellenar el json
    print("\n--- Ingresa tus datos de Twitch ---")
    client_id = input("Client ID: ").strip()
    token = input("Access Token: ").strip()
    broadcaster_id = input("Broadcaster ID (opcional, presiona Enter para usar el tuyo real): ").strip()
    
    rewards_input = input("Nombre de la(s) recompensa(s) de puntos de canal (ej: Pide una canción, Pedir Rolón) [Presiona Enter para usar por defecto]: ").strip()
    
    if rewards_input:
        valid_rewards = [r.strip() for r in rewards_input.split(",") if r.strip()]
    else:
        valid_rewards = [
            "Pide una canción",
            "Pide tu canción >15 minutos"
        ]

    if not broadcaster_id:
        broadcaster_id = ""  # Dejar vacío para que se detecte automáticamente según el Token al arrancar
        
    config_data = {
        "client_id": client_id,
        "token": token,
        "broadcaster_id": broadcaster_id,
        "valid_rewards": valid_rewards
    }
    
    try:
        with open(config_path, "w") as f:
            json.dump(config_data, f, indent=4)
        print(f"\n[OK] Configuración guardada en '{CONFIG_FILE}'.\n")
        return True
    except Exception as e:
        print(f"\n[ERROR] No se pudo guardar la configuración: {e}\n")
        return False

def load_config():
    global CLIENT_ID, BROADCASTER_ID, TOKEN, VALID_REWARDS
    
    base_dir = get_base_dir()
    config_path = os.path.join(base_dir, CONFIG_FILE)
    
    if not os.path.exists(config_path):
        if not setup_wizard():
            return False
        
    try:
        with open(config_path, "r") as f:
            config_data = json.load(f)
            CLIENT_ID = config_data.get("client_id", "").strip()
            TOKEN = config_data.get("token", "").strip()
            BROADCASTER_ID = config_data.get("broadcaster_id", "").strip()
            if "valid_rewards" in config_data:
                VALID_REWARDS = config_data["valid_rewards"]
            
            if not CLIENT_ID or not TOKEN:
                print("\n[AVISO] Los datos de configuración están incompletos en config.json.")
                if not setup_wizard():
                    return False
                return load_config()
                
            return True
    except Exception as e:
        print(f"❌ Error al leer el archivo de configuración: {e}")
        return False

queue_file = "queue.json"

if not os.path.exists(queue_file):
    with open(queue_file, "w") as f:
        json.dump([], f)


# ---------------------------------------------------------
# FUNCIÓN: agregar canción a la cola
# ---------------------------------------------------------

def add_to_queue(user, song):
    try:
        with open(queue_file, "r") as f:
            current = json.load(f)
    except:
        current = []

    current.append({"user": user, "song": song})

    with open(queue_file, "w") as f:
        json.dump(current, f, indent=4)

    print(f"🎵 Cola actualizada: {user} → {song}")


# ---------------------------------------------------------
# FUNCIÓN: obtener ID del canal automáticamente
# ---------------------------------------------------------

def get_broadcaster_id():
    global BROADCASTER_ID
    url = "https://api.twitch.tv/helix/users"
    headers = {
        "Client-ID": CLIENT_ID,
        "Authorization": f"Bearer {TOKEN}"
    }
    try:
        r = requests.get(url, headers=headers)
        if r.status_code == 200:
            data = r.json()
            if "data" in data and len(data["data"]) > 0:
                display_name = data["data"][0]["display_name"]
                if not BROADCASTER_ID:
                    BROADCASTER_ID = data["data"][0]["id"]
                print(f"👋 Autenticado en Twitch como: {display_name} (ID: {BROADCASTER_ID})")
                return True
        print(f"❌ Error al validar token o ID del canal. Respuesta API ({r.status_code}): {r.text}")
    except Exception as e:
        print(f"❌ Error de conexión al validar token: {e}")
    return False


# ---------------------------------------------------------
# SUSCRIPCIÓN EVENTSUB
# ---------------------------------------------------------

def subscribe_to_events(session_id):
    url = "https://api.twitch.tv/helix/eventsub/subscriptions"

    headers = {
        "Client-ID": CLIENT_ID,
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    body = {
        "type": "channel.channel_points_custom_reward_redemption.add",
        "version": "1",
        "condition": {"broadcaster_user_id": BROADCASTER_ID},
        "transport": {"method": "websocket", "session_id": session_id}
    }

    r = requests.post(url, headers=headers, json=body)
    print(f"➡ Respuesta EventSub: {r.status_code} → {r.text}")


# ---------------------------------------------------------
# EVENTSUB LISTENER
# ---------------------------------------------------------

async def listen():
    url = "wss://eventsub.wss.twitch.tv/ws"
    async with websockets.connect(url) as ws:
        print("💜 Conectado a Twitch EventSub...")

        while True:
            msg = await ws.recv()
            data = json.loads(msg)

            msg_type = data.get("metadata", {}).get("message_type", "")

            if msg_type == "session_welcome":
                session_id = data["payload"]["session"]["id"]
                print(f"📡 Sesión iniciada: {session_id}")
                subscribe_to_events(session_id)

            elif msg_type == "session_keepalive":
                print("💜 Keepalive...")

            elif msg_type == "notification":
                event = data["payload"]["event"]
                print("DEBUG EVENT =", event)

                reward_name = event["reward"]["title"].strip()
                user = event["user_name"]
                song_req = event["user_input"]

                if reward_name in [r.strip() for r in VALID_REWARDS]:
                    print(f"📥 Redención: {user} → '{song_req}' ({reward_name})")
                    add_to_queue(user, song_req)

# ---------------------------------------------------------
# SERVIDOR LOCAL PARA OVERLAY
# ---------------------------------------------------------

def start_server():
    PORT = 8000

    # Forzar al servidor a usar la carpeta donde está este archivo
    os.chdir(get_base_dir())

    class CORS(SimpleHTTPRequestHandler):
        def end_headers(self):
            self.send_header("Access-Control-Allow-Origin", "*")
            return super().end_headers()

    print("🌐 Servidor web listo → http://localhost:8000/overlay.html")
    print("📂 Sirviendo desde:", os.getcwd())
    print("📄 Archivos:", os.listdir())

    httpd = HTTPServer(("localhost", PORT), CORS)
    httpd.serve_forever()


# ---------------------------------------------------------
# INICIAR TODO JUNTO
# ---------------------------------------------------------

if __name__ == "__main__":
    # Cargar la configuración externa
    if not load_config():
        print("[ERROR] Error al inicializar la configuración. Saliendo...")
        sys.exit(1)

    # Iniciar la interfaz (queue_gui.exe / queue_gui.py) automáticamente
    try:
        if getattr(sys, 'frozen', False):
            # Ejecución como .exe compilado
            base_dir = os.path.dirname(sys.executable)
            gui_executable = os.path.join(base_dir, "queue_gui.exe")
            if os.path.exists(gui_executable):
                subprocess.Popen([gui_executable])
                print("[INFO] Interfaz de pedidos (queue_gui.exe) iniciada automáticamente.")
            else:
                print(f"[WARNING] No se encontró {gui_executable} en la carpeta.")
        else:
            # Ejecución desde código fuente .py
            base_dir = get_base_dir()
            gui_script = os.path.join(base_dir, "queue_gui.py")
            subprocess.Popen([sys.executable, gui_script])
            print("[INFO] Interfaz de pedidos (queue_gui.py) iniciada automáticamente.")
    except Exception as e:
        print(f"[ERROR] Error al iniciar la interfaz de pedidos: {e}")

    # Validar token de Twitch y obtener ID del canal automáticamente
    if not get_broadcaster_id():
        print("[ERROR] El sistema no puede continuar sin un Token válido de Twitch.")
        sys.exit(1)

    threading.Thread(target=start_server, daemon=True).start()
    print("[OK] Iniciando sistema completo...")
    asyncio.run(listen())
