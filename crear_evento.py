import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from conexion import conectar_bd

class VentanaCrearEvento:
    def __init__(self, root, usuario_actual, callback_recargar):
        self.root = root
        self.usuario_actual = usuario_actual
        self.callback_recargar = callback_recargar

        self.root.title("U-PLAY - Crear Nuevo Evento")
        self.root.geometry("420x480")
        self.root.resizable(False, False)

        self.construir_interfaz()

    def construir_interfaz(self):
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Registrar Evento", font=("Segoe UI", 14, "bold")).pack(pady=(0, 15))

        # Título del evento
        ttk.Label(frame, text="Nombre del evento:").pack(anchor=tk.W)
        self.entry_titulo = ttk.Entry(frame, width=40)
        self.entry_titulo.pack(pady=(2, 10), fill=tk.X)

        # Categoría / Descripción
        ttk.Label(frame, text="Categoría / Actividad:").pack(anchor=tk.W)
        self.combo_categoria = ttk.Combobox(
            frame, 
            values=["Fútbol", "Básquetbol", "Voleibol", "Cultural", "Otro"], 
            state="readonly"
        )
        self.combo_categoria.pack(pady=(2, 10), fill=tk.X)

        # Fecha
        ttk.Label(frame, text="Fecha (AAAA-MM-DD):").pack(anchor=tk.W)
        self.entry_fecha = ttk.Entry(frame, width=40)
        self.entry_fecha.pack(pady=(2, 10), fill=tk.X)

        # Insertar la fecha actual (hoy) por defecto
        fecha_hoy = date.today().strftime("%Y-%m-%d")
        self.entry_fecha.insert(0, fecha_hoy)

        # Lugar / Ubicación
        ttk.Label(frame, text="Lugar / Cancha:").pack(anchor=tk.W)
        self.entry_lugar = ttk.Entry(frame, width=40)
        self.entry_lugar.pack(pady=(2, 15), fill=tk.X)

        # Botón Guardar
        btn_guardar = ttk.Button(frame, text="Guardar Evento", command=self.guardar_evento)
        btn_guardar.pack(pady=10, fill=tk.X)

    def guardar_evento(self):
        titulo = self.entry_titulo.get().strip()
        categoria = self.combo_categoria.get()
        fecha_str = self.entry_fecha.get().strip()
        lugar = self.entry_lugar.get().strip()

        if not titulo or not categoria or not fecha_str or not lugar:
            messagebox.showwarning("Campos incompletos", "Por favor llena todos los campos.", parent=self.root)
            return

        # Validar que la fecha sea mayor o igual a la actual
        try:
            fecha_evento = date.fromisoformat(fecha_str)
            if fecha_evento < date.today():
                messagebox.showerror("Fecha inválida", "No puedes registrar eventos en fechas pasadas. Selecciona hoy o una fecha futura.", parent=self.root)
                return
        except ValueError:
            messagebox.showerror("Formato incorrecto", "La fecha debe tener el formato AAAA-MM-DD.", parent=self.root)
            return

        # Inserción en MySQL con las columnas reales de tu tabla
        try:
            conexion = conectar_bd()
            if conexion:
                cursor = conexion.cursor()
                
                sql = """INSERT INTO eventos (id_organizador, titulo, descripcion, ubicacion, fecha_hora, cupo_maximo, estado) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                
                fecha_hora_completa = f"{fecha_str} 10:00:00"
                valores = (1, titulo, categoria, lugar, fecha_hora_completa, 10, 'Activo')
                
                cursor.execute(sql, valores)
                conexion.commit()
                cursor.close()
                conexion.close()

                messagebox.showinfo("¡Éxito!", "¡Evento creado correctamente en la base de datos!", parent=self.root)
                
                if self.callback_recargar:
                    self.callback_recargar()
                self.root.destroy()
            else:
                messagebox.showerror("Error", "No se pudo establecer conexión con la base de datos.", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", f"Ocurrió un error al guardar:\n{e}", parent=self.root)
            