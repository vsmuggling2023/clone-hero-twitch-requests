import json
import os
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox, PhotoImage, Checkbutton, BooleanVar, DoubleVar, Menu

QUEUE_FILE = "queue.json"
ACCEPTED_FILE = "accepted.json"

# Colores de Twitch
TWITCH_BG = "#9146FF"
TWITCH_DARK = "#772ce8"
TWITCH_DARKER = "#5c16c5"
TWITCH_WHITE = "#FFFFFF"

# Crear archivos si no existen
if not os.path.exists(QUEUE_FILE):
    with open(QUEUE_FILE, "w") as f:
        json.dump([], f)

if not os.path.exists(ACCEPTED_FILE):
    with open(ACCEPTED_FILE, "w") as f:
        json.dump([], f)


def load_json(path):
    try:
        with open(path, "r") as f:
            return json.load(f)
    except:
        return []


def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)


class QueueGUI:

    def __init__(self):
        self.app = ttk.Window(themename="darkly")
        self.app.title("Pedidos de canciones")
        self.app.geometry("600x620")
        self.app.configure(bg=TWITCH_BG)

        # ------------------------------------------
        # ESTILOS PERSONALIZADOS TWITCH
        # ------------------------------------------
        style = ttk.Style()

        # Botón redondeado estilo Twitch
        style.configure(
            "Twitch.TButton",
            background=TWITCH_DARK,
            foreground=TWITCH_WHITE,
            font=("Helvetica", 12, "bold"),
            padding=10,
            borderwidth=0,
            relief="flat"
        )

        style.map(
            "Twitch.TButton",
            background=[("active", TWITCH_DARKER)],
            foreground=[("active", TWITCH_WHITE)],
        )

        # Quita los bloques negros de fondo en los frames
        style.configure(
            "TwitchFrame.TFrame",
            background=TWITCH_BG,
            borderwidth=0
        )

        # Contenedor del encabezado (se puede ocultar en modo widget)
        self.header_container = ttk.Frame(self.app, style="TwitchFrame.TFrame")
        self.header_container.pack(fill=X)

        # ------------------------------------------
        # LOGO TWITCH (ICONO)
        # ------------------------------------------
        try:
            self.logo = PhotoImage(file="twitch_icon.png")
        except:
            import urllib.request
            urllib.request.urlretrieve(
                "https://static.twitchcdn.net/assets/favicon-32-e29e246c157142c94346.png",
                "twitch_icon.png"
            )
            self.logo = PhotoImage(file="twitch_icon.png")

        logo_label = ttk.Label(self.header_container, image=self.logo, background=TWITCH_BG)
        logo_label.pack(pady=(15, 5))

        # ------------------------------------------
        # TÍTULO
        # ------------------------------------------
        title = ttk.Label(
            self.header_container,
            text="Pedidos de Canciones",
            font=("Helvetica", 22, "bold"),
            foreground=TWITCH_WHITE,
            background=TWITCH_BG
        )
        title.pack(pady=5)

        # ------------------------------------------
        # CONTROLES DE VISIBILIDAD (SIEMPRE AL FRENTE Y OPACIDAD)
        # ------------------------------------------
        control_frame = ttk.Frame(self.header_container, style="TwitchFrame.TFrame")
        control_frame.pack(pady=5, fill=X, padx=20)

        self.topmost_var = BooleanVar(value=True)
        self.app.attributes("-topmost", True)

        def toggle_topmost():
            self.app.attributes("-topmost", self.topmost_var.get())

        chk_topmost = Checkbutton(
            control_frame,
            text="Fijar siempre al frente",
            variable=self.topmost_var,
            command=toggle_topmost,
            bg=TWITCH_BG,
            fg=TWITCH_WHITE,
            selectcolor=TWITCH_DARK,
            activebackground=TWITCH_BG,
            activeforeground=TWITCH_WHITE,
            font=("Helvetica", 10, "bold"),
            bd=0,
            highlightthickness=0
        )
        chk_topmost.pack(side=LEFT, padx=(0, 20))

        # Transparencia/Opacidad
        self.alpha_var = DoubleVar(value=0.8)
        self.app.attributes("-alpha", 0.8)

        def change_alpha(val):
            self.app.attributes("-alpha", float(val))

        alpha_label = ttk.Label(
            control_frame,
            text="Opacidad:",
            font=("Helvetica", 10, "bold"),
            foreground=TWITCH_WHITE,
            background=TWITCH_BG
        )
        alpha_label.pack(side=LEFT, padx=(10, 5))

        alpha_scale = ttk.Scale(
            control_frame,
            from_=0.2,
            to=1.0,
            variable=self.alpha_var,
            command=change_alpha,
            bootstyle="light",
            length=120
        )
        alpha_scale.pack(side=LEFT, padx=5)

        # Estilo para el botón de modo widget
        style.configure(
            "TwitchMini.TButton",
            background=TWITCH_DARK,
            foreground=TWITCH_WHITE,
            font=("Helvetica", 9, "bold"),
            padding=4,
            borderwidth=0,
            relief="flat"
        )
        style.map(
            "TwitchMini.TButton",
            background=[("active", TWITCH_DARKER)],
            foreground=[("active", TWITCH_WHITE)],
        )

        btn_widget = ttk.Button(
            control_frame,
            text="Modo Widget 📱",
            style="TwitchMini.TButton",
            command=self.toggle_widget_mode
        )
        btn_widget.pack(side=LEFT, padx=(15, 0))

        # Barra de arrastre para modo widget (invisible al principio)
        self.drag_bar = ttk.Label(
            self.app,
            text="⠿ Pedidos Twitch (Arrastrar) ⠿",
            font=("Helvetica", 9, "bold"),
            foreground=TWITCH_WHITE,
            background=TWITCH_DARKER,
            anchor=CENTER,
            cursor="fleur"
        )
        self.drag_bar.bind("<Button-1>", self.start_drag)
        self.drag_bar.bind("<B1-Motion>", self.drag_motion)

        # ------------------------------------------
        # TABLA
        # ------------------------------------------
        columns = ("Usuario", "Canción")
        self.table = ttk.Treeview(
            self.app,
            columns=columns,
            show="headings",
            height=16,
            bootstyle=INFO
        )

        self.table.heading("Usuario", text="Usuario")
        self.table.heading("Canción", text="Canción")

        self.table.pack(fill=BOTH, expand=True, padx=15, pady=10)

        # Menú contextual (clic derecho) para alternar modos o salir
        self.menu = Menu(self.app, tearoff=0)
        self.menu.add_command(label="🔄 Cambiar Modo (Ventana/Widget)", command=self.toggle_widget_mode)
        self.menu.add_separator()
        self.menu.add_command(label="❌ Salir", command=self.app.destroy)

        def show_menu(event):
            self.menu.post(event.x_root, event.y_root)

        self.app.bind("<Button-3>", show_menu)
        self.table.bind("<Button-3>", show_menu)
        self.drag_bar.bind("<Button-3>", show_menu)

        # Atajos de teclado para alternar modo widget (Ctrl+W)
        self.app.bind("<Control-w>", lambda e: self.toggle_widget_mode())
        self.app.bind("<Control-W>", lambda e: self.toggle_widget_mode())

        # ------------------------------------------
        # BOTONES ESTILO TWITCH
        # ------------------------------------------
        self.btn_frame = ttk.Frame(self.app, style="TwitchFrame.TFrame")
        self.btn_frame.pack(pady=10)

        ttk.Button(
            self.btn_frame,
            text="Aceptar",
            style="Twitch.TButton",
            width=18,
            command=self.accept_song
        ).grid(row=0, column=0, padx=10)

        ttk.Button(
            self.btn_frame,
            text="Eliminar",
            style="Twitch.TButton",
            width=18,
            command=self.delete_song
        ).grid(row=0, column=1, padx=10)

        ttk.Button(
            self.btn_frame,
            text="Aceptar (Procesar)",
            style="Twitch.TButton",
            width=40,
            command=self.accept_song
        ).grid(row=1, column=0, columnspan=2, pady=15)

        # Estado
        self.last_data = None
        self.update_table()

        self.app.mainloop()

    # ------------------------------------------
    # ACTUALIZAR TABLA
    # ------------------------------------------
    def update_table(self):
        data = load_json(QUEUE_FILE)

        if data != self.last_data:
            self.last_data = data
            self.refresh_table(data)

        self.app.after(1000, self.update_table)

    def refresh_table(self, data):
        for row in self.table.get_children():
            self.table.delete(row)
        for item in data:
            self.table.insert("", END, values=(item["user"], item["song"]))

    # ------------------------------------------
    # ACEPTAR CANCIÓN
    # ------------------------------------------
    def accept_song(self):
        sel = self.table.selection()
        if not sel:
            messagebox.showwarning("Atención", "Selecciona un pedido.")
            return

        index = self.table.index(sel[0])
        queue = load_json(QUEUE_FILE)
        accepted = load_json(ACCEPTED_FILE)

        song = queue.pop(index)
        accepted.append(song)

        save_json(QUEUE_FILE, queue)
        save_json(ACCEPTED_FILE, accepted)

        messagebox.showinfo("Aceptado", f"✔ {song['user']} → {song['song']}")

        self.refresh_table(queue)

    # ------------------------------------------
    # ELIMINAR CANCIÓN
    # ------------------------------------------
    def delete_song(self):
        sel = self.table.selection()
        if not sel:
            messagebox.showwarning("Atención", "Selecciona un pedido.")
            return

        index = self.table.index(sel[0])
        queue = load_json(QUEUE_FILE)

        song = queue.pop(index)
        save_json(QUEUE_FILE, queue)

        messagebox.showinfo("Eliminado", f"🗑 {song['user']} → {song['song']}")
        self.refresh_table(queue)

    # ------------------------------------------
    # MÉTODOS DEL WIDGET (ARRASRAR Y CAMBIAR MODO)
    # ------------------------------------------
    def start_drag(self, event):
        self.drag_x = event.x
        self.drag_y = event.y

    def drag_motion(self, event):
        deltax = event.x - self.drag_x
        deltay = event.y - self.drag_y
        x = self.app.winfo_x() + deltax
        y = self.app.winfo_y() + deltay
        self.app.geometry(f"+{x}+{y}")

    def toggle_widget_mode(self):
        if not hasattr(self, "is_widget"):
            self.is_widget = False

        self.is_widget = not self.is_widget

        if self.is_widget:
            # Ocultar paneles normales (encabezado y botones de abajo)
            self.header_container.pack_forget()
            self.btn_frame.pack_forget()

            # Quitar bordes de la ventana para que sea un widget limpio
            self.app.overrideredirect(True)

            # Mostrar la barra de arrastre y cambiar relleno de tabla
            self.drag_bar.pack(fill=X, pady=(0, 2))
            self.table.pack_forget()
            self.table.pack(fill=BOTH, expand=True, padx=5, pady=5)

            # Redimensionar al tamaño compacto del widget
            self.app.geometry("350x300")
        else:
            # Ocultar la barra de arrastre del widget
            self.drag_bar.pack_forget()

            # Devolver los bordes normales de la ventana
            self.app.overrideredirect(False)

            # Volver a colocar el encabezado, tabla y botones en su lugar
            self.header_container.pack(fill=X)
            self.table.pack_forget()
            self.table.pack(fill=BOTH, expand=True, padx=15, pady=10)
            self.btn_frame.pack(pady=10)

            # Redimensionar al tamaño normal
            self.app.geometry("600x620")


if __name__ == "__main__":
    QueueGUI()
