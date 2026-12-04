import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from conexion import conectar_bd

class VentanaPrincipal:
    def __init__(self, root, usuario_actual):
        self.root = root
        self.usuario_actual = usuario_actual  # Tupla: (id_usuario, nombre, apellido)
        self.root.title("U-PLAY - Comunidad Estudiantil")
        self.root.geometry("800x550")
        self.root.minsize(700, 500)
        
        # Estilos
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # --- ENCABEZADO ---
        header_frame = ttk.Frame(root, padding=15)
        header_frame.pack(fill="x")
        
        lbl_bienvenida = ttk.Label(header_frame, text=f"¡Hola, {self.usuario_actual[1]} {self.usuario_actual[2]}!", font=("Arial", 14, "bold"))
        lbl_bienvenida.pack(side="left")
        
        btn_salir = ttk.Button(header_frame, text="Cerrar Sesión", command=self.cerrar_sesion)
        btn_salir.pack(side="right")
        
        # --- SECCIÓN DE EVENTOS (FEED) ---
        body_frame = ttk.Frame(root, padding=15)
        body_frame.pack(fill="both", expand=True)
        
        lbl_feed = ttk.Label(body_frame, text="Eventos y Retas Disponibles en la Universidad", font=("Arial", 12, "bold"))
        lbl_feed.pack(anchor="w", pady=(0, 10))
        
        # Tabla / Treeview para listar los eventos
        columns = ("id", "titulo", "organizador", "ubicacion", "fecha", "cupo")
        self.tree_eventos = ttk.Treeview(body_frame, columns=columns, show="headings", height=12)
        
        # Configurar columnas
        self.tree_eventos.heading("id", text="ID")
        self.tree_eventos.heading("titulo", text="Título / Actividad")
        self.tree_eventos.heading("organizador", text="Organizador")
        self.tree_eventos.heading("ubicacion", text="Ubicación")
        self.tree_eventos.heading("fecha", text="Fecha y Hora")
        self.tree_eventos.heading("cupo", text="Cupo Máx.")
        
        self.tree_eventos.column("id", width=40, anchor="center")
        self.tree_eventos.column("titulo", width=200)
        self.tree_eventos.column("organizador", width=130)
        self.tree_eventos.column("ubicacion", width=150)
        self.tree_eventos.column("fecha", width=130)
        self.tree_eventos.column("cupo", width=80, anchor="center")
        
        self.tree_eventos.pack(side="left", fill="both", expand=True)
        
        # Scrollbar para la tabla
        scrollbar = ttk.Scrollbar(body_frame, orient="vertical", command=self.tree_eventos.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree_eventos.configure(yscrollcommand=scrollbar.set)
        
        # --- PANEL INFERIOR (BOTONES DE ACCIÓN) ---
        footer_frame = ttk.Frame(root, padding=15)
        footer_frame.pack(fill="x")
        
        btn_actualizar = ttk.Button(footer_frame, text="Actualizar Lista", command=self.cargar_eventos)
        btn_actualizar.pack(side="left", padx=5)
        
        btn_unirse = ttk.Button(footer_frame, text="Unirse al Evento Seleccionado", command=self.unirse_evento)
        btn_unirse.pack(side="left", padx=5)
        
        btn_crear = ttk.Button(footer_frame, text="+ Crear Nuevo Evento", command=self.abrir_crear_evento)
        btn_crear.pack(side="right", padx=5)
        
        # Cargar datos iniciales en la tabla
        self.cargar_eventos()

    def cargar_eventos(self):
        """Consulta los eventos activos en MySQL y los muestra en la tabla"""
        for item in self.tree_eventos.get_children():
            self.tree_eventos.delete(item)
            
        conexion = conectar_bd()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = """
                    SELECT e.id_evento, e.titulo, CONCAT(u.nombre, ' ', u.apellido) AS org, 
                           e.ubicacion, e.fecha_hora, e.cupo_maximo
                    FROM eventos e
                    JOIN usuarios u ON e.id_organizador = u.id_usuario
                    WHERE e.estado = 'Activo'
                    ORDER BY e.fecha_hora ASC
                """
                cursor.execute(query)
                resultados = cursor.fetchall()
                
                for row in resultados:
                    self.tree_eventos.insert("", "end", values=row)
                    
                cursor.close()
                conexion.close()
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"No se pudieron cargar los eventos: {e}")

    def unirse_evento(self):
        """Permite al usuario unirse al evento seleccionado"""
        selected_item = self.tree_eventos.selection()
        if not selected_item:
            messagebox.showwarning("Selección", "Por favor selecciona un evento de la lista para unirte.")
            return
            
        item_data = self.tree_eventos.item(selected_item)
        id_evento = item_data['values'][0]
        id_usuario = self.usuario_actual[0]
        
        conexion = conectar_bd()
        if conexion:
            try:
                cursor = conexion.cursor()
                # Insertar en la tabla puente de participantes
                query = "INSERT INTO evento_participantes (id_evento, id_usuario, estado_participacion) VALUES (%s, %s, 'Confirmado')"
                cursor.execute(query, (id_evento, id_usuario))
                conexion.commit()
                
                messagebox.showinfo("¡Éxito!", "¡Te has unido al evento correctamente!")
                cursor.close()
                conexion.close()
            except mysql.connector.Error as e:
                if e.errno == 1062:  # Error de llave duplicada (ya inscrito)
                    messagebox.showwarning("Aviso", "Ya estás inscrito en este evento.")
                else:
                    messagebox.showerror("Error", f"No te pudiste unir al evento:\n{e}")

    def abrir_crear_evento(self):
        """Abre la ventana para registrar un nuevo evento"""
        from crear_evento import VentanaCrearEvento
        
        # Creamos una ventana secundaria (Toplevel)
        ventana_crear = tk.Toplevel(self.root)
        
        # Instanciamos la clase pasando la ventana, el usuario actual y la función para recargar la tabla
        VentanaCrearEvento(ventana_crear, self.usuario_actual, self.cargar_eventos)

    def cerrar_sesion(self):
        self.root.destroy()

if __name__ == "__main__":
    # Datos de prueba simulando que inició sesión el usuario con ID 1
    root = tk.Tk()
    usuario_ejemplo = (1, "Hugo", "López")
    app = VentanaPrincipal(root, usuario_ejemplo)
    root.mainloop()
    