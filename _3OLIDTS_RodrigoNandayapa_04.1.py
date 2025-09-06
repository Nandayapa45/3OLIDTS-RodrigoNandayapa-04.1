## 3OLIDTS-RodrigoNandayapa-04.1
## Formulario de registro con almacenamiento en TXT (sin validacion)
import tkinter as tk
from tkinter import messagebox

# =========================
# Definicion de funciones
# =========================
def limpiar_campos():
    """Limpia todos los campos del formulario"""
    entry_nombre.delete(0, tk.END)
    entry_apellidos.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    entry_estatura.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    var_genero.set(0)

def guardar_valores():
    """Obtiene los valores del formulario y los guarda en un archivo TXT"""
    nombres = entry_nombre.get().strip()
    apellidos = entry_apellidos.get().strip()
    edad = entry_edad.get().strip()
    estatura = entry_estatura.get().strip()
    telefono = entry_telefono.get().strip()

    # Determinar genero
    genero = "No especificado"
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"

    # Crear cadena de datos
    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anios\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}\n"
    )

    # Guardar en archivo
    try:
        with open("302024Datos.txt", "a") as archivo:
            archivo.write(datos + "\n")
        messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)
        limpiar_campos()
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo guardar la informacion.\n{e}")

# =========================
# Creacion de Ventana
# =========================
ventana = tk.Tk()
ventana.geometry("420x400")
ventana.title("Formulario de Registro v0.02")

# Variable para los Radiobuttons
var_genero = tk.IntVar(value=0)

# =========================
# Etiquetas y Entradas
# =========================
labels = ["Nombres:", "Apellidos:", "Telefono:", "Edad:", "Estatura:"]
entries = []

for i, texto in enumerate(labels):
    tk.Label(ventana, text=texto, anchor="w").grid(row=i, column=0, padx=10, pady=5, sticky="w")
    entry = tk.Entry(ventana, width=30)
    entry.grid(row=i, column=1, padx=10, pady=5)
    entries.append(entry)

# Asignacion de variables
entry_nombre = entries[0]
entry_apellidos = entries[1]
entry_telefono = entries[2]
entry_edad = entries[3]
entry_estatura = entries[4]

# Genero
tk.Label(ventana, text="Genero:", anchor="w").grid(row=5, column=0, padx=10, pady=5, sticky="w")
tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1).grid(row=5, column=1, sticky="w")
tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2).grid(row=6, column=1, sticky="w")

# =========================
# Botones
# =========================
frame_botones = tk.Frame(ventana)
frame_botones.grid(row=7, column=0, columnspan=2, pady=20)

btn_borrar = tk.Button(frame_botones, text="Borrar valores", width=15, command=limpiar_campos)
btn_guardar = tk.Button(frame_botones, text="Guardar", width=15, command=guardar_valores)

btn_borrar.grid(row=0, column=0, padx=10)
btn_guardar.grid(row=0, column=1, padx=10)

# =========================
# Ejecucion
# =========================
ventana.mainloop()
