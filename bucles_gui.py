import tkinter as tk
from tkinter import messagebox

# ── Paleta de colores ──────────────────────────────────────────────────────────
BG_DARK      = "#1a1a2e"
BG_CARD      = "#25253e"
ACCENT       = "#e94560"
ACCENT_HOVER = "#c73a52"
TEXT_LIGHT   = "#eaeaf0"
TEXT_MUTED   = "#8888aa"
ENTRY_BG     = "#30304a"
SUCCESS_BG   = "#1e3a2a"
SUCCESS_FG   = "#5ddb6e"
ERROR_BG     = "#3a1e1e"
ERROR_FG     = "#ff6b6b"
WARNING_FG   = "#ffcc57"
LOCK_COLOR   = "#e94560"

# ── Datos del sistema (simulación del algoritmo original) ──────────────────────
USUARIO_CORRECTO = "Jose"
PASSWORD_CORRECTO = "r3n3jos3"
MAX_INTENTOS = 3

intentos_restantes = MAX_INTENTOS


# ── Lógica del algoritmo ──────────────────────────────────────────────────────
def intentar_login():
    global intentos_restantes

    user = entry_usuario.get().strip()
    passw = entry_password.get().strip()

    if not user or not passw:
        messagebox.showwarning("Campos vacíos", "Por favor ingrese usuario y clave.")
        return

    if user == USUARIO_CORRECTO and passw == PASSWORD_CORRECTO:
        # ── Login exitoso ──
        intentos_restantes = MAX_INTENTOS
        lbl_estado.config(
            text="✓  Bienvenido al sistema",
            fg=SUCCESS_FG, bg=SUCCESS_BG
        )
        frame_estado.config(bg=SUCCESS_BG)
        lbl_intentos.config(text="")
        actualizar_indicadores(exito=True)
        btn_login.config(state="disabled")
        entry_usuario.config(state="disabled")
        entry_password.config(state="disabled")

    else:
        # ── Login fallido ──
        intentos_restantes -= 1
        actualizar_indicadores(exito=False)

        if intentos_restantes <= 0:
            lbl_estado.config(
                text="✗  Acceso bloqueado",
                fg=ERROR_FG, bg=ERROR_BG
            )
            frame_estado.config(bg=ERROR_BG)
            lbl_intentos.config(
                text="Ha superado el número máximo de intentos",
                fg=ERROR_FG
            )
            btn_login.config(state="disabled")
            entry_usuario.config(state="disabled")
            entry_password.config(state="disabled")
        else:
            lbl_estado.config(
                text="✗  Credenciales incorrectas",
                fg=ERROR_FG, bg=BG_CARD
            )
            frame_estado.config(bg=BG_CARD)
            lbl_intentos.config(
                text=f"Intentos restantes: {intentos_restantes}",
                fg=WARNING_FG
            )

    entry_password.delete(0, tk.END)


def reiniciar():
    global intentos_restantes
    intentos_restantes = MAX_INTENTOS

    entry_usuario.config(state="normal")
    entry_password.config(state="normal")
    btn_login.config(state="normal")

    entry_usuario.delete(0, tk.END)
    entry_password.delete(0, tk.END)

    lbl_estado.config(text="— esperando credenciales —", fg=TEXT_MUTED, bg=BG_CARD)
    frame_estado.config(bg=BG_CARD)
    lbl_intentos.config(text=f"Intentos disponibles: {MAX_INTENTOS}", fg=TEXT_MUTED)

    actualizar_indicadores(reset=True)
    entry_usuario.focus()


def actualizar_indicadores(exito=False, reset=False):
    """Actualiza los círculos indicadores de intentos."""
    for i, dot in enumerate(dots):
        if reset:
            dot.config(fg=TEXT_MUTED, text="●")
        elif exito:
            for d in dots:
                d.config(fg=SUCCESS_FG, text="●")
            return
        else:
            usado = MAX_INTENTOS - intentos_restantes
            if i < usado:
                dot.config(fg=ERROR_FG, text="●")
            else:
                dot.config(fg=TEXT_MUTED, text="●")


def toggle_password():
    """Mostrar / ocultar la clave."""
    if entry_password.cget("show") == "•":
        entry_password.config(show="")
        btn_toggle.config(text="🙈")
    else:
        entry_password.config(show="•")
        btn_toggle.config(text="👁")


# ── Efectos hover ─────────────────────────────────────────────────────────────
def on_enter_login(e):  btn_login.config(bg=ACCENT_HOVER)
def on_leave_login(e):  btn_login.config(bg=ACCENT)
def on_enter_reset(e):  btn_reiniciar.config(bg="#35354e")
def on_leave_reset(e):  btn_reiniciar.config(bg=BG_CARD)


# ── Ventana principal ─────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Sistema de Login — Intentos de Clave")
root.resizable(False, False)
root.configure(bg=BG_DARK)

WIN_W, WIN_H = 440, 620
root.update_idletasks()
x = (root.winfo_screenwidth()  - WIN_W) // 2
y = (root.winfo_screenheight() - WIN_H) // 2
root.geometry(f"{WIN_W}x{WIN_H}+{x}+{y}")

# ── Encabezado ────────────────────────────────────────────────────────────────
frame_header = tk.Frame(root, bg=BG_DARK, pady=18)
frame_header.pack(fill="x")

tk.Label(
    frame_header, text="🔒", font=("Segoe UI", 32),
    bg=BG_DARK, fg=LOCK_COLOR
).pack()

tk.Label(
    frame_header, text="Inicio de Sesión",
    font=("Segoe UI", 20, "bold"),
    bg=BG_DARK, fg=TEXT_LIGHT
).pack()

tk.Label(
    frame_header, text=f"Máximo {MAX_INTENTOS} intentos permitidos",
    font=("Segoe UI", 10),
    bg=BG_DARK, fg=TEXT_MUTED
).pack(pady=(4, 0))

# ── Indicadores de intentos (dots) ────────────────────────────────────────────
frame_dots = tk.Frame(root, bg=BG_DARK, pady=4)
frame_dots.pack()

dots = []
for i in range(MAX_INTENTOS):
    dot = tk.Label(
        frame_dots, text="●", font=("Segoe UI", 16),
        bg=BG_DARK, fg=TEXT_MUTED
    )
    dot.pack(side="left", padx=6)
    dots.append(dot)

# ── Tarjeta de inputs ────────────────────────────────────────────────────────
frame_card = tk.Frame(root, bg=BG_CARD, padx=30, pady=22, relief="flat", bd=0)
frame_card.pack(padx=30, pady=(10, 0), fill="x")

# Usuario
tk.Label(
    frame_card, text="Usuario", font=("Segoe UI", 11),
    bg=BG_CARD, fg=TEXT_MUTED, anchor="w"
).pack(fill="x", pady=(0, 4))

entry_usuario = tk.Entry(
    frame_card,
    font=("Segoe UI", 13),
    bg=ENTRY_BG, fg=TEXT_LIGHT,
    insertbackground=TEXT_LIGHT,
    relief="flat", bd=10,
    justify="center"
)
entry_usuario.pack(fill="x", ipady=6, pady=(0, 14))

# Clave
tk.Label(
    frame_card, text="Clave", font=("Segoe UI", 11),
    bg=BG_CARD, fg=TEXT_MUTED, anchor="w"
).pack(fill="x", pady=(0, 4))

frame_pass = tk.Frame(frame_card, bg=ENTRY_BG, relief="flat", bd=0)
frame_pass.pack(fill="x", pady=(0, 14))

entry_password = tk.Entry(
    frame_pass,
    font=("Segoe UI", 13),
    bg=ENTRY_BG, fg=TEXT_LIGHT,
    insertbackground=TEXT_LIGHT,
    relief="flat", bd=10,
    justify="center",
    show="•"
)
entry_password.pack(side="left", fill="x", expand=True, ipady=6)

btn_toggle = tk.Button(
    frame_pass, text="👁", font=("Segoe UI", 12),
    bg=ENTRY_BG, fg=TEXT_MUTED,
    activebackground=ENTRY_BG, activeforeground=TEXT_LIGHT,
    relief="flat", bd=0, cursor="hand2",
    command=toggle_password
)
btn_toggle.pack(side="right", padx=(0, 8))

# ── Botones ───────────────────────────────────────────────────────────────────
frame_buttons = tk.Frame(frame_card, bg=BG_CARD)
frame_buttons.pack(fill="x", pady=(6, 0))

btn_login = tk.Button(
    frame_buttons, text="Ingresar",
    font=("Segoe UI", 12, "bold"),
    bg=ACCENT, fg="white",
    activebackground=ACCENT_HOVER, activeforeground="white",
    relief="flat", bd=0, cursor="hand2",
    command=intentar_login
)
btn_login.pack(side="left", expand=True, fill="x", ipady=10, padx=(0, 6))
btn_login.bind("<Enter>", on_enter_login)
btn_login.bind("<Leave>", on_leave_login)

btn_reiniciar = tk.Button(
    frame_buttons, text="Reiniciar",
    font=("Segoe UI", 12),
    bg=BG_CARD, fg=TEXT_MUTED,
    activebackground="#35354e", activeforeground=TEXT_LIGHT,
    relief="flat", bd=0, cursor="hand2",
    command=reiniciar
)
btn_reiniciar.pack(side="left", expand=True, fill="x", ipady=10, padx=(6, 0))
btn_reiniciar.bind("<Enter>", on_enter_reset)
btn_reiniciar.bind("<Leave>", on_leave_reset)

# ── Panel de estado ───────────────────────────────────────────────────────────
frame_estado = tk.Frame(root, bg=BG_CARD, padx=30, pady=20)
frame_estado.pack(padx=30, pady=(16, 10), fill="x")

tk.Label(
    frame_estado, text="ESTADO",
    font=("Segoe UI", 9, "bold"), bg=BG_CARD, fg=TEXT_MUTED,
    anchor="center"
).pack(pady=(0, 6))

lbl_estado = tk.Label(
    frame_estado,
    text="— esperando credenciales —",
    font=("Segoe UI", 16, "bold"),
    bg=BG_CARD, fg=TEXT_MUTED,
    justify="center"
)
lbl_estado.pack(fill="x")

lbl_intentos = tk.Label(
    frame_estado,
    text=f"Intentos disponibles: {MAX_INTENTOS}",
    font=("Segoe UI", 10),
    bg=BG_CARD, fg=TEXT_MUTED,
    justify="center"
)
lbl_intentos.pack(fill="x", pady=(6, 0))

# ── Atajos de teclado ─────────────────────────────────────────────────────────
root.bind("<Return>", lambda e: intentar_login())

entry_usuario.focus()
root.mainloop()

def funcionPrueba():
    print("este archivo .py esta siendo alterado")
