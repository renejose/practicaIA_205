import tkinter as tk
from tkinter import messagebox
import math

# ── Paleta de colores ──────────────────────────────────────────────────────────
BG_DARK      = "#1e1e2e"
BG_CARD      = "#2a2a3e"
ACCENT       = "#7c6af7"
ACCENT_HOVER = "#6a58e0"
TEXT_LIGHT   = "#e0e0f0"
TEXT_MUTED   = "#9090b0"
ENTRY_BG     = "#32324a"
SUCCESS_BG   = "#2d3b2d"
SUCCESS_FG   = "#7dda7d"
ERROR_FG     = "#ff6b6b"

# Estado de la aplicación
figura_actual = "triangulo"

# ── Lógica del algoritmo ───────────────────────────────────────────────────────
def calcular_area():
    try:
        if figura_actual == "triangulo":
            base   = float(entry_base.get())
            altura = float(entry_altura.get())

            if base <= 0 or altura <= 0:
                raise ValueError("Los valores deben ser mayores que cero.")

            area = (base * altura) / 2
            titulo_res = "Área del Triángulo"
        else:
            radio = float(entry_radio.get())

            if radio <= 0:
                raise ValueError("Los valores deben ser mayores que cero.")

            area = math.pi * (radio ** 2)
            titulo_res = "Área del Círculo"

        # Actualizar resultado
        lbl_resultado.config(
            text=f"{titulo_res}\n{area:,.4f}",
            fg=SUCCESS_FG,
            bg=SUCCESS_BG,
        )
        frame_resultado.config(bg=SUCCESS_BG)

    except ValueError as e:
        msg = str(e) if "mayores" in str(e) else "Por favor ingrese valores numéricos válidos."
        messagebox.showerror("Error de entrada", msg)
        lbl_resultado.config(text="— ingrese valores —", fg=TEXT_MUTED, bg=BG_CARD)
        frame_resultado.config(bg=BG_CARD)


def limpiar():
    if figura_actual == "triangulo":
        entry_base.delete(0, tk.END)
        entry_altura.delete(0, tk.END)
        entry_base.focus()
    else:
        entry_radio.delete(0, tk.END)
        entry_radio.focus()
    lbl_resultado.config(text="— ingrese valores —", fg=TEXT_MUTED, bg=BG_CARD)
    frame_resultado.config(bg=BG_CARD)


def seleccionar_figura(figura):
    global figura_actual
    figura_actual = figura

    # Limpiar resultado
    lbl_resultado.config(text="— ingrese valores —", fg=TEXT_MUTED, bg=BG_CARD)
    frame_resultado.config(bg=BG_CARD)

    if figura == "triangulo":
        # Pestañas visuales
        btn_tab_triangulo.config(bg=ACCENT, fg="white")
        btn_tab_circulo.config(bg=BG_DARK, fg=TEXT_MUTED)

        # Alternar campos
        frame_inputs_circulo.pack_forget()
        frame_inputs_triangulo.pack(fill="x", before=frame_buttons)

        # Actualizar Encabezado
        lbl_icon.config(text="▲", fg=ACCENT)
        lbl_titulo.config(text="Área del Triángulo")
        lbl_formula.config(text="Fórmula:  Área = (Base × Altura) / 2")
        root.title("Área del Triángulo")

        entry_base.focus()
    else:
        # Pestañas visuales
        btn_tab_triangulo.config(bg=BG_DARK, fg=TEXT_MUTED)
        btn_tab_circulo.config(bg=ACCENT, fg="white")

        # Alternar campos
        frame_inputs_triangulo.pack_forget()
        frame_inputs_circulo.pack(fill="x", before=frame_buttons)

        # Actualizar Encabezado
        lbl_icon.config(text="●", fg=ACCENT)
        lbl_titulo.config(text="Área del Círculo")
        lbl_formula.config(text="Fórmula:  Área = π × Radio²")
        root.title("Área del Círculo")

        entry_radio.focus()


# ── Efectos hover ──────────────────────────────────────────────────────────────
def on_enter_calc(e):  btn_calcular.config(bg=ACCENT_HOVER)
def on_leave_calc(e):  btn_calcular.config(bg=ACCENT)
def on_enter_clear(e): btn_limpiar.config(bg="#3a3a52")
def on_leave_clear(e): btn_limpiar.config(bg=BG_CARD)

def on_enter_tab_t(e):
    if figura_actual != "triangulo":
        btn_tab_triangulo.config(bg="#2a2a3e", fg=TEXT_LIGHT)

def on_leave_tab_t(e):
    if figura_actual != "triangulo":
        btn_tab_triangulo.config(bg=BG_DARK, fg=TEXT_MUTED)

def on_enter_tab_c(e):
    if figura_actual != "circulo":
        btn_tab_circulo.config(bg="#2a2a3e", fg=TEXT_LIGHT)

def on_leave_tab_c(e):
    if figura_actual != "circulo":
        btn_tab_circulo.config(bg=BG_DARK, fg=TEXT_MUTED)


# ── Ventana principal ──────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Área del Triángulo")
root.resizable(False, False)
root.configure(bg=BG_DARK)

# Centrar ventana
WIN_W, WIN_H = 420, 580
root.update_idletasks()
x = (root.winfo_screenwidth()  - WIN_W) // 2
y = (root.winfo_screenheight() - WIN_H) // 2
root.geometry(f"{WIN_W}x{WIN_H}+{x}+{y}")

# ── Encabezado ─────────────────────────────────────────────────────────────────
frame_header = tk.Frame(root, bg=BG_DARK, pady=16)
frame_header.pack(fill="x")

lbl_icon = tk.Label(
    frame_header, text="▲", font=("Segoe UI", 28),
    bg=BG_DARK, fg=ACCENT
)
lbl_icon.pack()

lbl_titulo = tk.Label(
    frame_header, text="Área del Triángulo",
    font=("Segoe UI", 18, "bold"),
    bg=BG_DARK, fg=TEXT_LIGHT
)
lbl_titulo.pack()

lbl_formula = tk.Label(
    frame_header, text="Fórmula:  Área = (Base × Altura) / 2",
    font=("Segoe UI", 10),
    bg=BG_DARK, fg=TEXT_MUTED
)
lbl_formula.pack(pady=(4, 0))

# ── Selector de Pestañas (Tab Switcher) ─────────────────────────────────────────
frame_tabs = tk.Frame(root, bg=BG_DARK)
frame_tabs.pack(fill="x", padx=30, pady=(0, 16))

btn_tab_triangulo = tk.Button(
    frame_tabs, text="▲ Triángulo",
    font=("Segoe UI", 11, "bold"),
    bg=ACCENT, fg="white",
    activebackground=ACCENT_HOVER, activeforeground="white",
    relief="flat", bd=0, cursor="hand2",
    command=lambda: seleccionar_figura("triangulo")
)
btn_tab_triangulo.pack(side="left", expand=True, fill="x", ipady=8, padx=(0, 4))
btn_tab_triangulo.bind("<Enter>", on_enter_tab_t)
btn_tab_triangulo.bind("<Leave>", on_leave_tab_t)

btn_tab_circulo = tk.Button(
    frame_tabs, text="● Círculo",
    font=("Segoe UI", 11, "bold"),
    bg=BG_DARK, fg=TEXT_MUTED,
    activebackground="#3a3a52", activeforeground=TEXT_LIGHT,
    relief="flat", bd=0, cursor="hand2",
    command=lambda: seleccionar_figura("circulo")
)
btn_tab_circulo.pack(side="left", expand=True, fill="x", ipady=8, padx=(4, 0))
btn_tab_circulo.bind("<Enter>", on_enter_tab_c)
btn_tab_circulo.bind("<Leave>", on_leave_tab_c)

# ── Tarjeta de inputs ──────────────────────────────────────────────────────────
frame_card = tk.Frame(root, bg=BG_CARD, padx=30, pady=20,
                      relief="flat", bd=0)
frame_card.pack(padx=30, fill="x")

def make_input(parent, label_text):
    container = tk.Frame(parent, bg=BG_CARD)
    container.pack(fill="x")
    
    tk.Label(
        container, text=label_text, font=("Segoe UI", 11),
        bg=BG_CARD, fg=TEXT_MUTED, anchor="w"
    ).pack(fill="x", pady=(0, 4))

    entry = tk.Entry(
        container,
        font=("Segoe UI", 13),
        bg=ENTRY_BG, fg=TEXT_LIGHT,
        insertbackground=TEXT_LIGHT,
        relief="flat", bd=10,
        justify="center"
    )
    entry.pack(fill="x", ipady=6, pady=(0, 14))
    return entry

# Contenedores para inputs específicos
frame_inputs_triangulo = tk.Frame(frame_card, bg=BG_CARD)
frame_inputs_triangulo.pack(fill="x")

frame_inputs_circulo = tk.Frame(frame_card, bg=BG_CARD)

entry_base   = make_input(frame_inputs_triangulo, "Base del triángulo")
entry_altura = make_input(frame_inputs_triangulo, "Altura del triángulo")

entry_radio  = make_input(frame_inputs_circulo, "Radio del círculo")

# ── Botones de acción ──────────────────────────────────────────────────────────
frame_buttons = tk.Frame(frame_card, bg=BG_CARD)
frame_buttons.pack(fill="x", pady=(4, 0))

btn_calcular = tk.Button(
    frame_buttons, text="Calcular",
    font=("Segoe UI", 12, "bold"),
    bg=ACCENT, fg="white",
    activebackground=ACCENT_HOVER, activeforeground="white",
    relief="flat", bd=0, cursor="hand2",
    command=calcular_area
)
btn_calcular.pack(side="left", expand=True, fill="x", ipady=10, padx=(0, 6))
btn_calcular.bind("<Enter>", on_enter_calc)
btn_calcular.bind("<Leave>", on_leave_calc)

btn_limpiar = tk.Button(
    frame_buttons, text="Limpiar",
    font=("Segoe UI", 12),
    bg=BG_CARD, fg=TEXT_MUTED,
    activebackground="#3a3a52", activeforeground=TEXT_LIGHT,
    relief="flat", bd=0, cursor="hand2",
    command=limpiar
)
btn_limpiar.pack(side="left", expand=True, fill="x", ipady=10, padx=(6, 0))
btn_limpiar.bind("<Enter>", on_enter_clear)
btn_limpiar.bind("<Leave>", on_leave_clear)

# ── Panel de resultado ─────────────────────────────────────────────────────────
frame_resultado = tk.Frame(root, bg=BG_CARD, padx=30, pady=24)
frame_resultado.pack(padx=30, pady=(16, 20), fill="x")

tk.Label(
    frame_resultado, text="RESULTADO",
    font=("Segoe UI", 9, "bold"), bg=BG_CARD, fg=TEXT_MUTED,
    anchor="center"
).pack(pady=(0, 6))

lbl_resultado = tk.Label(
    frame_resultado,
    text="— ingrese valores —",
    font=("Segoe UI", 22, "bold"),
    bg=BG_CARD, fg=TEXT_MUTED,
    justify="center"
)
lbl_resultado.pack(fill="x")

# Permitir calcular con Enter
root.bind("<Return>", lambda e: calcular_area())

entry_base.focus()
root.mainloop()
