# U-Play 🚀

Aplicación de escritorio desarrollada para la integración social de la comunidad estudiantil de la **Universidad Politécnica del Estado de Nayarit (UPEN)**. Permite la gestión de perfiles, creación de eventos universitarios y la interacción basada en intereses académicos y personales.

## ✨ Características Principales
* **Autenticación segura:** Módulo de inicio de sesión (`login`) conectado a base de datos relacional.
* **Gestión de Eventos:** Interfaz gráfica optimizada para crear, visualizar y unirse a actividades institucionales.
* **Personalización por Intereses:** Conexión de usuarios según sus preferencias y carreras afines.
* **Diseño Minimalista:** Interfaz construida con Tkinter (`ttk`) e integración de elementos visuales representativos de la región.

## 🛠️ Tecnologías Utilizadas
* **Python** (Lógica de la aplicación y controladores)
* **Tkinter / ttk** (Interfaz gráfica de usuario)
* **MySQL / MySQL Workbench** (Gestión de base de datos relacional)
* **Git & GitHub** (Control de versiones)

## 🗄️ Estructura de la Base de Datos (`up_play_db`)
La base de datos se encuentra estructurada en tablas relacionales que soportan el sistema:
* `usuarios`: Almacena la información de los miembros de la comunidad.
* `carreras`: Catálogo de programas académicos de la institución.
* `eventos`: Registro de actividades y eventos universitarios.
* `evento_participantes`: Control de asistencia y participación en eventos.
* `intereses` / `usuario_intereses`: Gestión de afinidades de los usuarios.
* `evento_mensajes`: Sistema de comunicación interno para los eventos.

*(Los scripts SQL para la creación de cada tabla se encuentran disponibles en la carpeta del proyecto).*