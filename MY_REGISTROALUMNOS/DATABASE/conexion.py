import mysql.connector

def conectar_bd():
    try:
        print("Conectando...")
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="maroon",
            database="my_registroalumnos"
        )
        if conn.is_connected():
            print("¡Conectado a la BD")
            return conn
    except mysql.connector.Error as e:
        print(f"Error de conexión: {e}")
        return None

