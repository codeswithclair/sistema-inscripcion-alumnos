import tkinter as tk
from tkinter import messagebox
from DATABASE.conexion import conectar_bd

class PerfilAlumnoForm(tk.Tk):
    def __init__(self, alumno_id):
        super().__init__()
        self.alumno_id = alumno_id  # Almacena el ID del alumno actual
        self.title("Perfil del Alumno")
        self.geometry("500x400")
        self.resizable(False, False)
        self.config(bg="#f0f4f7")

        self.eval('tk::PlaceWindow . center')

        # titulo del form
        title_label = tk.Label(self, text=f"Bienvenido, Alumno: {self.alumno_id}",
                               font=("Arial", 24, "bold"), bg="#f0f4f7", fg="#333")
        title_label.pack(pady=20)

        # etiqueta para mostrar la información del alumno
        self.info_label = tk.Label(self, text="", bg="#f0f4f7", font=("Arial", 12))
        self.info_label.pack(pady=20)

        # boton para cerrar sesion
        btn_logout = tk.Button(self, text="Cerrar Sesión", bg="#e94e77", fg="white", font=("Arial", 14),
                               command=self.logout)
        btn_logout.pack(pady=20)

        # dar la informacion del alumno al iniciar sesion
        self.cargar_informacion_alumno()

    def cargar_informacion_alumno(self):
        """consulta  para la informacion del alumno """
        try:
            conn = conectar_bd()  # conectar a la BD
            cursor = conn.cursor()

            # consulta SQL para obtener los datos  del alumno
            cursor.execute(
                """
                SELECT nombre, paterno, materno, email, telefono, CURP, edad 
                FROM Alumnos 
                WHERE id_alumno = %s
                """,
                (self.alumno_id,)
            )
            alumno = cursor.fetchone()  # obtener el registro del alumno

            if alumno:
                nombre, paterno, materno, email, telefono, curp, edad = alumno
                # Poner la información en una tabla
                info = (
                    f"Nombre Completo: {nombre} {paterno} {materno}\n"
                    f"Correo Electrónico: {email}\n"
                    f"Teléfono: {telefono}\n"
                    f"CURP: {curp}\n"
                    f"Edad: {edad} años"
                )
                self.info_label.config(text=info)
            else:
                self.info_label.config(text="No se encontró información del alumno.")

        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar la información del alumno: {e}")
        finally:
            if conn:
                conn.close()

    def logout(self):
        """Cierra la sesión del alumno y regresa al formulario de login."""
        messagebox.showinfo("Cerrar Sesión", "Has cerrado sesión correctamente.")
        from Forms.login_form import LoginForm
        self.destroy()
        app = LoginForm()  # ABRE EL FORMULARIO DE LOGIN
        app.mainloop()
