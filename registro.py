import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from conexion import conectar_bd
from tkinter import messagebox

class VentanaRegistro:
    def __init__(self, root):
        self.root = root
        self.root.title("U-PLAY - Registro de Nuevo Alumno")
        self.root.geometry("420x580")
        self.root.resizable(False, False)
        
        # Estilos con ttk
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Título
        lbl_titulo = ttk.Label(root, text="Únete a U-PLAY", font=("Arial", 16, "bold"))
        lbl_titulo.pack(pady=15)
        
        # Frame contenedor del formulario
        form_frame = ttk.Frame(root, padding=20)
        form_frame.pack(fill="both", expand=True)
        
        # Campos del formulario
        # 1. Matrícula
        ttk.Label(form_frame, text="Matrícula:").pack(anchor="w", pady=(5, 0))
        self.txt_matricula = ttk.Entry(form_frame, width=40)
        self.txt_matricula.pack(pady=(0, 10))
        
        # 2. Nombre
        ttk.Label(form_frame, text="Nombre(s):").pack(anchor="w", pady=(5, 0))
        self.txt_nombre = ttk.Entry(form_frame, width=40)
        self.txt_nombre.pack(pady=(0, 10))
        
        # 3. Apellido
        ttk.Label(form_frame, text="Apellido(s):").pack(anchor="w", pady=(5, 0))
        self.txt_apellido = ttk.Entry(form_frame, width=40)
        self.txt_apellido.pack(pady=(0, 10))
        
        # 4. Correo
        ttk.Label(form_frame, text="Correo Electrónico:").pack(anchor="w", pady=(5, 0))
        self.txt_correo = ttk.Entry(form_frame, width=40)
        self.txt_correo.pack(pady=(0, 10))
        
        # 5. Contraseña
        ttk.Label(form_frame, text="Contraseña:").pack(anchor="w", pady=(5, 0))
        self.txt_password = ttk.Entry(form_frame, width=40, show="*")
        self.txt_password.pack(pady=(0, 10))
        
        # 6. Carrera (Combobox dinámico desde MySQL)
        ttk.Label(form_frame, text="Carrera:").pack(anchor="w", pady=(5, 0))
        self.combo_carrera = ttk.Combobox(form_frame, width=38, state="readonly")
        self.combo_carrera.pack(pady=(0, 10))
        self.cargar_carreras()
        
        # 7. Cuatrimestre
        ttk.Label(form_frame, text="Cuatrimestre:").pack(anchor="w", pady=(5, 0))
        self.spin_cuatri = ttk.Spinbox(form_frame, from_=1, to=10, width=38, state="readonly")
        self.spin_cuatri.set(1)
        self.spin_cuatri.pack(pady=(0, 15))
        
        # Botón de Registro
        btn_registrar = ttk.Button(form_frame, text="Registrarse", command=self.registrar_usuario)
        btn_registrar.pack(fill="x", pady=10)

    def cargar_carreras(self):
        """Carga las carreras desde la base de datos al Combobox"""
        conexion = conectar_bd()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute("SELECT id_carrera, nombre_carrera FROM carreras")
                self.carreras_data = cursor.fetchall()
                # Guardamos una lista de strings para mostrar en el combobox ("Nombre (Siglas)")
                nombres_carreras = [f"{c[1]}" for c in self.carreras_data]
                self.combo_carrera['values'] = nombres_carreras
                if nombres_carreras:
                    self.combo_carrera.current(0)
                cursor.close()
                conexion.close()
            except mysql.connector.Error as e:
                messagebox.showerror("Error de BD", f"No se pudieron cargar las carreras: {e}")

    def registrar_usuario(self):
        """Valida y guarda el usuario en la base de datos"""
        matricula = self.txt_matricula.get().strip()
        nombre = self.txt_nombre.get().strip()
        apellido = self.txt_apellido.get().strip()
        correo = self.txt_correo.get().strip()
        password = self.txt_password.get().strip()
        cuatrimestre = self.spin_cuatri.get()
        
        # Validación rápida de campos vacíos
        if not matricula or not nombre or not apellido or not correo or not password:
            messagebox.showwarning("Campos vacíos", "Por favor completa todos los campos obligatorios.")
            return
            
        # Obtener el ID de la carrera seleccionada
        seleccion_index = self.combo_carrera.current()
        if seleccion_index == -1:
            messagebox.showwarning("Carrera", "Selecciona una carrera válida.")
            return
        id_carrera = self.carreras_data[seleccion_index][0]
        
        # Inserción en MySQL
        conexion = conectar_bd()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = """
                    INSERT INTO usuarios (matricula, nombre, apellido, correo, password_hash, id_carrera, cuatrimestre)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """
                # Nota: En un proyecto final real, recuerda aplicar hash a la contraseña (ej. bcrypt). 
                # Por ahora guardamos el texto plano para pruebas.
                valores = (matricula, nombre, apellido, correo, password, id_carrera, cuatrimestre)
                
                cursor.execute(query, valores)
                conexion.commit()
                
                messagebox.showinfo("¡Éxito!", "¡Cuenta registrada correctamente en U-PLAY!")
                self.root.destroy() # Cierra la ventana de registro
                
                cursor.close()
                conexion.close()
            except mysql.connector.Error as e:
                messagebox.showerror("Error de Registro", f"No se pudo completar el registro:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaRegistro(root)
    root.mainloop()
    