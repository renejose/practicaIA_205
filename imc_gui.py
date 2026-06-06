import tkinter as tk
from tkinter import messagebox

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

# ── Lógica del algoritmo original ──────────────────────────────────────────────
def calcular_area():
    try:
        base_val = entry_base.get().strip()
        altura_val = entry_altura.get().strip()
        
        if not base_val or not altura_val:
            raise ValueError("Por favor ingrese ambos valores.")
            
        base   = float(base_val)
        altura = float(altura_val)

        if base <= 0 or altura <= 0:
            raise ValueError("Los valores deben ser mayores que cero.")

        area = (base * altura) / 2

        # Actualizar resultado
        lbl_resultado.config(
            text=f"Área del Triángulo\n{area:,.4f}",
            fg=SUCCESS_FG,
            bg=SUCCESS_BG,
        )
        frame_resultado.config(bg=SUCCESS_BG)
        canvas_triangulo.config(bg=SUCCESS_BG)
        
        # Dibujar triángulo dinámico
        dibujar_triangulo(base, altura)

    except ValueError as e:
        msg = str(e) if ("mayores" in str(e) or "ambos" in str(e)) else "Por favor ingrese valores numéricos válidos."
        messagebox.showerror("Error de entrada", msg)
        lbl_resultado.config(text="— ingrese valores —", fg=TEXT_MUTED, bg=BG_CARD)
        frame_resultado.config(bg=BG_CARD)
        canvas_triangulo.config(bg=BG_CARD)
        canvas_triangulo.delete("all")


def limpiar():
    entry_base.delete(0, tk.END)
    entry_altura.delete(0, tk.END)
    lbl_resultado.config(text="— ingrese valores —", fg=TEXT_MUTED, bg=BG_CARD)
    frame_resultado.config(bg=BG_CARD)
    canvas_triangulo.config(bg=BG_CARD)
    canvas_triangulo.delete("all")
    entry_base.focus()


# Validación para permitir solo números flotantes válidos en tiempo real
def validar_entrada(nuevo_texto):
    if nuevo_texto == "":
        return True
    if nuevo_texto.count('.') > 1:
        return False
    return all(c.isdigit() or c == '.' for c in nuevo_texto)


# Función para graficar el triángulo proporcionalmente en el lienzo
def dibujar_triangulo(base, altura):
    canvas_triangulo.delete("all")
    
    canvas_w = 200
    canvas_h = 100
    margen = 10
    
    max_w = canvas_w - 2 * margen
    max_h = canvas_h - 2 * margen
    
    # Calcular escala para mantener proporción y caber en el Canvas
    escala = min(max_w / base, max_h / altura)
    
    dibujo_w = base * escala
    dibujo_h = altura * escala
    
    x_offset = (canvas_w - dibujo_w) / 2
    y_offset = (canvas_h - dibujo_h) / 2
    
    # Coordenadas de un triángulo isósceles representativo
    x1 = x_offset + dibujo_w / 2
    y1 = y_offset
    
    x2 = x_offset
    y2 = y_offset + dibujo_h
    
    x3 = x_offset + dibujo_w
    y3 = y_offset + dibujo_h
    
    # Dibujar contorno y relleno
    canvas_triangulo.create_polygon(
        x1, y1, x2, y2, x3, y3,
        fill="#3c3474", outline=ACCENT, width=2
    )


# ── Efectos hover en botones ───────────────────────────────────────────────────
def on_enter_calc(e):  btn_calcular.config(bg=ACCENT_HOVER)
def on_leave_calc(e):  btn_calcular.config(bg=ACCENT)
def on_enter_clear(e): btn_limpiar.config(bg="#3a3a52")
def on_leave_clear(e): btn_limpiar.config(bg=BG_CARD)


# ── Ventana principal ──────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Área del Triángulo")
root.resizable(False, False)
root.configure(bg=BG_DARK)

# Centrar ventana y registrar validador de entradas
WIN_W, WIN_H = 420, 660
root.update_idletasks()
x = (root.winfo_screenwidth()  - WIN_W) // 2
y = (root.winfo_screenheight() - WIN_H) // 2
root.geometry(f"{WIN_W}x{WIN_H}+{x}+{y}")

validador = root.register(validar_entrada)

# ── Encabezado ─────────────────────────────────────────────────────────────────
frame_header = tk.Frame(root, bg=BG_DARK, pady=16)
frame_header.pack(fill="x")

tk.Label(
    frame_header, text="▲", font=("Segoe UI", 28),
    bg=BG_DARK, fg=ACCENT
).pack()

tk.Label(
    frame_header, text="Área del Triángulo",
    font=("Segoe UI", 18, "bold"),
    bg=BG_DARK, fg=TEXT_LIGHT
).pack()

tk.Label(
    frame_header, text="Fórmula:  Área = (Base × Altura) / 2",
    font=("Segoe UI", 10),
    bg=BG_DARK, fg=TEXT_MUTED
).pack(pady=(4, 0))

# ── Tarjeta de inputs ──────────────────────────────────────────────────────────
frame_card = tk.Frame(root, bg=BG_CARD, padx=30, pady=20,
                      relief="flat", bd=0)
frame_card.pack(padx=30, fill="x")

def make_input(parent, label_text):
    tk.Label(
        parent, text=label_text, font=("Segoe UI", 11),
        bg=BG_CARD, fg=TEXT_MUTED, anchor="w"
    ).pack(fill="x", pady=(0, 4))

    entry = tk.Entry(
        parent,
        font=("Segoe UI", 13),
        bg=ENTRY_BG, fg=TEXT_LIGHT,
        insertbackground=TEXT_LIGHT,
        relief="flat", bd=10,
        justify="center",
        validate="key",
        validatecommand=(validador, "%P")
    )
    entry.pack(fill="x", ipady=6, pady=(0, 14))
    return entry

entry_base   = make_input(frame_card, "Base del triángulo")
entry_altura = make_input(frame_card, "Altura del triángulo")

# ── Botones ────────────────────────────────────────────────────────────────────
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

# Lienzo para dibujar el triángulo dinámico
canvas_triangulo = tk.Canvas(
    frame_resultado, width=200, height=100,
    bg=BG_CARD, highlightthickness=0
)
canvas_triangulo.pack(pady=(12, 0))

# Flujo de teclado inteligente
entry_base.bind("<Return>", lambda e: entry_altura.focus())
entry_altura.bind("<Return>", lambda e: calcular_area())

entry_base.focus()
root.mainloop()
