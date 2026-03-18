import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox

# Nombre de este archivo, para no incluirlo como app
THIS_FILE = os.path.basename(__file__)

# Directorio donde están las apps (.py)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Proceso actual de la app lanzada
current_process = None


def listar_programas_py():
    """
    Devuelve una lista de archivos .py en BASE_DIR
    excluyendo este mismo menú.
    """
    archivos = []
    for nombre in os.listdir(BASE_DIR):
        if not nombre.lower().endswith(".py"):
            continue
        if nombre == THIS_FILE:
            continue
        archivos.append(nombre)
    return sorted(archivos)


def nombre_para_boton(nombre_archivo):
    """
    Convierte 'campana_gauss.py' -> 'Campana gauss'
    Mantiene el nombre original pero:
      - quita .py
      - reemplaza '_' por espacio
      - primera letra en mayúscula
    """
    base = os.path.splitext(nombre_archivo)[0]
    base = base.replace("_", " ")
    if not base:
        return nombre_archivo
    return base[0].upper() + base[1:]


def lanzar_programa(archivo_py):
    global current_process

    # Si ya hay un programa corriendo, lo intentamos cerrar
    if current_process is not None and current_process.poll() is None:
        try:
            current_process.terminate()
        except Exception:
            pass

    ruta = os.path.join(BASE_DIR, archivo_py)

    if not os.path.exists(ruta):
        messagebox.showerror("Error", f"No se encontró el archivo:\n{ruta}")
        return

    # Lanzar el nuevo programa con el mismo intérprete de Python
    try:
        current_process = subprocess.Popen([sys.executable, ruta], cwd=BASE_DIR)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo ejecutar:\n{ruta}\n\nDetalle: {e}")
        current_process = None


def salir(root):
    global current_process
    # Cerrar programa activo (si lo hay)
    if current_process is not None and current_process.poll() is None:
        try:
            current_process.terminate()
        except Exception:
            pass
    root.destroy()


def crear_menu():
    root = tk.Tk()
    root.title("Menú principal de aplicaciones")

    frame = tk.Frame(root, padx=20, pady=20)
    frame.pack(fill="both", expand=True)

    tk.Label(
        frame,
        text="Selecciona una aplicación:",
        font=("Segoe UI", 12, "bold")
    ).pack(pady=(0, 10))

    programas = listar_programas_py()
    if not programas:
        tk.Label(
            frame,
            text="No se encontraron archivos .py en esta carpeta.",
            fg="red"
        ).pack(pady=10)
    else:
        for archivo in programas:
            nombre = nombre_para_boton(archivo)
            btn = tk.Button(
                frame,
                text=nombre,
                font=("Segoe UI", 11),
                width=30,
                command=lambda a=archivo: lanzar_programa(a)
            )
            btn.pack(pady=5)

    btn_salir = tk.Button(
        frame,
        text="Salir",
        font=("Segoe UI", 11, "bold"),
        bg="#d9534f",
        fg="white",
        width=15,
        command=lambda: salir(root)
    )
    btn_salir.pack(pady=(20, 0))

    root.protocol("WM_DELETE_WINDOW", lambda: salir(root))
    root.mainloop()


if __name__ == "__main__":
    crear_menu()