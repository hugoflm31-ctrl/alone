from conexion import conectar_bd

def probar_consulta():
    conexion = conectar_bd()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM carreras")
        resultados = cursor.fetchall()
        
        print("¡Conexión exitosa! Carreras registradas en la BD:")
        for carrera in resultados:
            print(f"- [{carrera[2]}] {carrera[1]}")
            
        cursor.close()
        conexion.close()
    else:
        print("No se pudo establecer la conexión.")

if __name__ == "__main__":
    probar_consulta()
    