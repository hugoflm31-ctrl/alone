import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from conexion import conectar_bd

class VentanaLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("U-PLAY - Iniciar Sesión")
        self.root.geometry("380x360")
        self.root.resizable(False, False)
        
        # Estilos con ttk
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Título principal
        lbl_titulo = ttk.Label(root, text="U-PLAY", font=("Arial", 18, "bold"))
        lbl_titulo.pack(pady=(20, 5))
        
        lbl_sub = ttk.Label(root, text="Conecta con tu comunidad universitaria", font=("Arial", 10))
        lbl_sub.pack(pady=(0, 15))
        
        # Frame contenedor del formulario
        form_frame = ttk.Frame(root, padding=20)
        form_frame.pack(fill="both", expand=True)
        
        # Campo de Correo
        ttk.Label(form_frame, text="Correo Electrónico:").pack(anchor="w", pady=(5, 0))
        self.txt_correo = ttk.Entry(form_frame, width=35)
        self.txt_correo.pack(pady=(0, 15))
        
        # Campo de Contraseña
        ttk.Label(form_frame, text="Contraseña:").pack(anchor="w", pady=(5, 0))
        self.txt_password = ttk.Entry(form_frame, width=35, show="*")
        self.txt_password.pack(pady=(0, 20))
        
        # Botón de Ingresar
        btn_login = ttk.Button(form_frame, text="Iniciar Sesión", command=self.validar_login)
        btn_login.pack(fill="x", pady=5)
        
        # Botón informativo de registro
        btn_info_reg = ttk.Button(form_frame, text="¿No tienes cuenta? Regístrate", command=self.aviso_registro)
        btn_info_reg.pack(fill="x", pady=5)

    def validar_login(self):
        """Valida las credenciales del usuario contra la base de datos"""
        correo = self.txt_correo.get().strip()
        password = self.txt_password.get().strip()
        
        if not correo or not password:
            messagebox.showwarning("Campos vacíos", "Por favor ingresa tu correo y contraseña.")
            return
            
        conexion = conectar_bd()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = "SELECT id_usuario, nombre, apellido, password_hash FROM usuarios WHERE correo = %s"
                cursor.execute(query, (correo,))
                usuario = cursor.fetchone()
                
                cursor.close()
                conexion.close()
                
                if usuario:
                    # usuario[3] es la contraseña guardada en la base de datos
                    if usuario[3] == password:
                        messagebox.showinfo("¡Bienvenido!", f"¡Hola, {usuario[1]} {usuario[2]}! Has iniciado sesión con éxito.")
                        self.root.destroy()
                        # AQUÍ LUEGO ABRIREMOS LA VENTANA PRINCIPAL (FEED DE EVENTOS)
                    else:
                        messagebox.showerror("Error", "Contraseña incorrecta. Inténtalo de nuevo.")
                else:
                    messagebox.showerror("Error", "No existe una cuenta registrada con este correo.")
                    
            except mysql.connector.Error as e:
                messagebox.showerror("Error de BD", f"Ocurrió un error al consultar la base de datos:\n{e}")

    def aviso_registro(self):
        messagebox.showinfo("Registro", "Puedes ejecutar tu archivo 'registro.py' para dar de alta una nueva cuenta de alumno.")

if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaLogin(root)
    root.mainloop()
    