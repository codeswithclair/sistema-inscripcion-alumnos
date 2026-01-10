import tkinter as tk
from tkinter import messagebox
from DATABASE.conexion import conectar_bd
from Forms.admin_form import AdminForm
from Forms.perfil_alumno import PerfilAlumnoForm
from tkinter import PhotoImage
from PIL import ImageTk, Image
import time
import tkinter.font as tkFont


class LoginForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login")
        self.geometry("400x600")
        self.resizable(False, True)
        self.config(bg="#f0f4f7") #f0f4f7



        #self.eval('tk::PlaceWindow . center')
        self.update_idletasks()
        width, height = 350, 450
        x = (self.winfo_screenwidth() // 4) - (width // 3)
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        imagen_original=Image.open("Images/TECNM LOGO.png")
        imagen_re= imagen_original.resize((100,100))
        self.logo=ImageTk.PhotoImage(imagen_re)
        logo_label=tk.Label(self, image=self.logo, bg="#f0f4f7")
        logo_label.pack(pady=5)

        #FUENTE
        font_babydoll = tkFont.Font(family="Fonts/Baby Doll.ttf", size=13, name="Baby Doll")

        self.reloj_label = tk.Label(self, font=font_babydoll, bg="#f0f4f7", fg="#777")
        self.reloj_label.pack(pady=5)
        self.actualizar_reloj()




 # 333
        title_label = tk.Label(self, text="LOGIN", font=("Arial", 24, "bold"), bg="#f0f4f7", fg="#333")
        title_label.pack(pady=20)


        user_label = tk.Label(self, text="Usuario/ID Alumno", bg="#f0f4f7", font=("Arial", 12))
        user_label.pack(anchor="w", padx=50)
        self.entry_user = tk.Entry(self, font=("Arial", 12))
        self.entry_user.pack(pady=5, padx=50, fill="x")
        self.entry_user.focus_set()


        pass_label = tk.Label(self, text="Contraseña", bg="#f0f4f7", font=("Arial", 12))
        pass_label.pack(anchor="w", padx=50)
        self.entry_pass = tk.Entry(self, font=("Arial", 12), show="*")
        self.entry_pass.pack(pady=5, padx=50, fill="x")
        
         

        # Botón
        login_button = tk.Button(self, text="Login", bg="#72CEBF", fg="white", font=("Arial", 14),
                                 command=self.login_sesion)
        login_button.pack(pady=20)

        # 4a90e2


        self.entry_user.bind("<Return>", lambda event: self.entry_pass.focus_set())
        self.entry_pass.bind("<Return>", lambda event: self.login_sesion())

    def actualizar_reloj(self):
        hora_actual = time.strftime("%H:%M:%S")
        self.reloj_label.config(text=f"{hora_actual}")
        self.after(1000, self.actualizar_reloj)

    def login_sesion(self):
        """metodo login"""
        usuario = self.entry_user.get().strip()
        contrasena = self.entry_pass.get().strip()


        if not usuario or not contrasena:
            messagebox.showwarning("Error", "Todos los campos son obligatorios!")
            self.reset_form()
            return


        if len(usuario) > 15:
            messagebox.showwarning("Error", "El ID no puede exceder 15 caracteres!")
            self.reset_form()
            return
        if len(contrasena) > 18:
            messagebox.showwarning("Error", "La contraseña no puede exceder 18 caracteres!")
            self.reset_form()
            return

        try:
            conn = conectar_bd()
            cursor = conn.cursor()


            cursor.execute(
                "SELECT id_usuario, nombre, paterno, materno FROM Usuarios WHERE usuario = %s AND contrasena = %s """,
                (usuario, contrasena)
            )
            user_result = cursor.fetchone()

            if user_result:
                nombre_completo = f"{user_result[1]} {user_result[2]} {user_result[3]}"
                messagebox.showinfo("Éxito", f"Bienvenido, {nombre_completo}!")
                #messagebox.showinfo("Éxito", f"Bienvenido, Usuario Técnico: {usuario}!")
                self.destroy()
                app = AdminForm(nombre_usuario=nombre_completo)
                app.mainloop()
                return


            cursor.execute(
                "SELECT id_alumno FROM Alumnos WHERE id_alumno = %s AND contrasena = %s",
                (usuario, contrasena)
            )
            alumno_result = cursor.fetchone()

            if alumno_result:
                messagebox.showinfo("Éxito", f"Bienvenido/a, Alumno: {usuario}!")
                self.destroy()
                app = PerfilAlumnoForm(usuario)
                app.mainloop()
                return


            messagebox.showerror("Error", "Usuario o contraseña incorrectos!")
            self.reset_form()

        except Exception as e:
            messagebox.showerror("Error", f"Error durante la autenticación: {e}")
            self.reset_form()
        #CIERRA LA CONEXION A LA BASE DE DATOS
        finally:
            if conn:
                conn.close()

    def reset_form(self):
        """metodo reset """
        self.entry_user.delete(0, tk.END)  
        self.entry_pass.delete(0, tk.END)
        self.entry_user.focus_set()
