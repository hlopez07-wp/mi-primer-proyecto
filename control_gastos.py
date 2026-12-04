
import tkinter as tk
from tkinter import messagebox
import json
import os

# COLORES DEL SISTEMA
FONDO = "#101827"
TARJETA = "#1E293B"
BLANCO = "#FFFFFF"
VERDE = "#22C55E"
ROJO = "#EF4444"
AZUL = "#38BDF8"
GRIS = "#94A3B8"

# ARCHIVO DE DATOS
RUTA = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "movimientos.json"
)

# CARGAR DATOS
def cargar_datos():
    try:
        with open(RUTA, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

movimientos = cargar_datos()

def guardar_datos():
    with open(RUTA, "w", encoding="utf-8") as archivo:
        json.dump(movimientos, archivo, indent=4)

# VENTANA PRINCIPAL
ventana = tk.Tk()
ventana.title("Control de Gastos")
ventana.geometry("850x720")
ventana.configure(bg=FONDO)
ventana.resizable(False, False)

# ENCABEZADO
encabezado = tk.Frame(ventana, bg=FONDO)
encabezado.pack(fill="x", padx=30, pady=20)

tk.Label(
    encabezado,
    text="CONTROL DE GASTOS",
    font=("Arial", 24, "bold"),
    fg=BLANCO,
    bg=FONDO
).pack(anchor="w")

tk.Label(
    encabezado,
    text="Administra tu dinero de forma inteligente",
    font=("Arial", 11),
    fg=GRIS,
    bg=FONDO
).pack(anchor="w", pady=5)

# TARJETAS FINANCIERAS
panel = tk.Frame(ventana, bg=FONDO)
panel.pack(fill="x", padx=30, pady=10)

def crear_tarjeta(texto, color, columna):
    tarjeta = tk.Frame(
        panel,
        bg=TARJETA,
        width=245,
        height=105
    )
    tarjeta.grid(row=0, column=columna, padx=7, sticky="nsew")
    tarjeta.pack_propagate(False)

    tk.Label(
        tarjeta,
        text=texto,
        font=("Arial", 11),
        fg=GRIS,
        bg=TARJETA
    ).pack(anchor="w", padx=15, pady=(15, 5))

    valor = tk.Label(
        tarjeta,
        text="$0.00",
        font=("Arial", 20, "bold"),
        fg=color,
        bg=TARJETA
    )
    valor.pack(anchor="w", padx=15)

    return valor

panel.grid_columnconfigure(0, weight=1)
panel.grid_columnconfigure(1, weight=1)
panel.grid_columnconfigure(2, weight=1)

ingresos_label = crear_tarjeta("TOTAL INGRESOS", VERDE, 0)
gastos_label = crear_tarjeta("TOTAL GASTOS", ROJO, 1)
saldo_label = crear_tarjeta("SALDO DISPONIBLE", AZUL, 2)

# FORMULARIO
formulario = tk.Frame(ventana, bg=TARJETA)
formulario.pack(fill="x", padx=37, pady=20)

tk.Label(
    formulario,
    text="NUEVO MOVIMIENTO",
    font=("Arial", 13, "bold"),
    fg=BLANCO,
    bg=TARJETA
).pack(anchor="w", padx=20, pady=15)

tk.Label(
    formulario,
    text="Descripción",
    fg=GRIS,
    bg=TARJETA,
    font=("Arial", 10)
).pack(anchor="w", padx=20)

descripcion = tk.Entry(
    formulario,
    font=("Arial", 12),
    bg="#334155",
    fg=BLANCO,
    insertbackground=BLANCO,
    relief="flat"
)
descripcion.pack(fill="x", padx=20, pady=7, ipady=8)

tk.Label(
    formulario,
    text="Cantidad en dólares ($)",
    fg=GRIS,
    bg=TARJETA,
    font=("Arial", 10)
).pack(anchor="w", padx=20, pady=(5, 0))

cantidad = tk.Entry(
    formulario,
    font=("Arial", 12),
    bg="#334155",
    fg=BLANCO,
    insertbackground=BLANCO,
    relief="flat"
)
cantidad.pack(fill="x", padx=20, pady=7, ipady=8)

# ACTUALIZAR INFORMACION
def actualizar_pantalla():

    ingresos = sum(
        m["cantidad"] for m in movimientos
        if m["tipo"] == "Ingreso"
    )

    gastos = sum(
        m["cantidad"] for m in movimientos
        if m["tipo"] == "Gasto"
    )

    saldo = ingresos - gastos

    ingresos_label.config(text=f"${ingresos:.2f}")
    gastos_label.config(text=f"${gastos:.2f}")
    saldo_label.config(text=f"${saldo:.2f}")

    historial.delete(0, tk.END)

    for m in movimientos:
        historial.insert(
            tk.END,
            f'  {m["tipo"]}  |  {m["descripcion"]}  |  ${m["cantidad"]:.2f}'
        )

        indice = historial.size() - 1

        if m["tipo"] == "Ingreso":
            historial.itemconfig(indice, fg=VERDE)
        else:
            historial.itemconfig(indice, fg="#F87171")

# REGISTRAR MOVIMIENTO
def registrar(tipo):

    try:
        valor = float(cantidad.get())

        if valor <= 0:
            raise ValueError

        nombre = descripcion.get().strip()

        if not nombre:
            messagebox.showwarning(
                "Aviso",
                "Escribe una descripcion"
            )
            return

        movimientos.append({
            "tipo": tipo,
            "descripcion": nombre,
            "cantidad": valor
        })

        guardar_datos()
        actualizar_pantalla()

        descripcion.delete(0, tk.END)
        cantidad.delete(0, tk.END)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingresa una cantidad valida"
        )

# BOTONES
botones = tk.Frame(formulario, bg=TARJETA)
botones.pack(pady=15)

tk.Button(
    botones,
    text="+ REGISTRAR INGRESO",
    bg=VERDE,
    fg="#052E16",
    font=("Arial", 10, "bold"),
    relief="flat",
    width=23,
    command=lambda: registrar("Ingreso")
).grid(row=0, column=0, padx=8, ipady=8)

tk.Button(
    botones,
    text="- REGISTRAR GASTO",
    bg=ROJO,
    fg=BLANCO,
    font=("Arial", 10, "bold"),
    relief="flat",
    width=23,
    command=lambda: registrar("Gasto")
).grid(row=0, column=1, padx=8, ipady=8)

# HISTORIAL
seccion = tk.Frame(ventana, bg=FONDO)
seccion.pack(fill="both", expand=True, padx=37, pady=5)

tk.Label(
    seccion,
    text="HISTORIAL DE MOVIMIENTOS",
    font=("Arial", 13, "bold"),
    fg=BLANCO,
    bg=FONDO
).pack(anchor="w", pady=8)

contenedor = tk.Frame(seccion, bg=TARJETA)
contenedor.pack(fill="both", expand=True)

historial = tk.Listbox(
    contenedor,
    font=("Arial", 11),
    bg=TARJETA,
    fg=BLANCO,
    selectbackground="#475569",
    relief="flat",
    height=7
)
historial.pack(
    side="left",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

barra = tk.Scrollbar(contenedor, command=historial.yview)
barra.pack(side="right", fill="y")

historial.config(yscrollcommand=barra.set)

# ELIMINAR MOVIMIENTO
def eliminar_movimiento():

    seleccion = historial.curselection()

    if not seleccion:
        messagebox.showwarning(
            "Aviso",
            "Selecciona un movimiento"
        )
        return

    confirmar = messagebox.askyesno(
        "Confirmar",
        "¿Deseas eliminar este movimiento?"
    )

    if confirmar:
        movimientos.pop(seleccion[0])
        guardar_datos()
        actualizar_pantalla()

        messagebox.showinfo(
            "Correcto",
            "Movimiento eliminado"
        )

tk.Button(
    seccion,
    text="ELIMINAR MOVIMIENTO SELECCIONADO",
    bg="#334155",
    fg=BLANCO,
    font=("Arial", 9, "bold"),
    relief="flat",
    command=eliminar_movimiento
).pack(anchor="e", pady=10, ipady=7, ipadx=10)

# INICIAR APLICACION
actualizar_pantalla()
ventana.mainloop()

