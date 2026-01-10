import tkinter as tk
from tkinter import ttk, messagebox
from DATABASE.conexion import conectar_bd
from TablasIUD.carreras_form import CarrerasForm
from Forms.inscripcion_form import InscripcionForm
from TablasIUD.generos_forms import GeneroForm




class AdminForm(tk.Tk):
    def __init__(self, nombre_usuario=""):
        super().__init__()
        self.nombre_usuario = nombre_usuario
        self.title("Panel de Administrador")
        self.geometry("700x500")
        self.resizable(False, False)
        self.config(bg="#f0f4f7")


        #self.eval('tk::PlaceWindow . center')
        self.update_idletasks()
        width, height = 800, 450
        x = (self.winfo_screenwidth() // 4) - (width // 4) # 3, 3
        x = (self.winfo_screenwidth() // 4) - (width // 6) # 2, 3
        y = (self.winfo_screenheight() // 2) - (height // 2) # 2, 2
        self.geometry(f"{width}x{height}+{x}+{y}")

        # crear menu
        self.menu_bar = tk.Menu(self, bg="#f0f4f7", fg="#000000", bd=2, relief="solid")

        # menu catalogos
        self.catalogos_menu = tk.Menu(self.menu_bar, tearoff=0, bg="#f0f4f7", fg="black", activebackground="#e94e77",
                                      activeforeground="white")

        # carreras
        self.catalogos_menu.add_command(label="Carreras", command=self.abrir_carreras)
        self.catalogos_menu.add_command(label="Nacionalidades", command=self.abrir_nacionalidades)
        self.catalogos_menu.add_command(label="Generos", command=self.abrir_generos)



        #  menu
        self.menu_bar.add_cascade(label="Catálogos", menu=self.catalogos_menu)
        self.menu_bar.add_command(label="Inscripción", command=self.abrir_inscripcion)
        self.menu_bar.add_command(label="Alumnos", command=self.abrir_inscripcion)
        self.menu_bar.add_command(label="Instituciones", command=self.abrir_inscripcion)

        # ven menu
        self.config(menu=self.menu_bar)

        


        title_label = tk.Label(self, text="Panel de Administrador", font=("Arial", 24, "bold"), bg="#72CEBF", fg="#333")
        title_label.pack(pady=10) #9CC5A1


        table_frame = tk.Frame(self, bg="#9CC5A1")

        table_frame.pack(pady=10, padx=20, fill="both", expand=True)


        scroll_y = tk.Scrollbar(table_frame, orient="vertical")
        scroll_y.pack(side="right", fill="y")

        scroll_x = tk.Scrollbar(table_frame, orient="horizontal")
        scroll_x.pack(side="bottom", fill="x")

        # tabla de alumnos
        self.tree = ttk.Treeview(table_frame, columns=("ID", "Nombre", "Correo", "Edad"),
                                 show="headings", yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

        self.tree.heading("ID", text="ID Alumno")
        self.tree.heading("Nombre", text="Nombre Completo")
        self.tree.heading("Correo", text="Correo Electrónico")
        self.tree.heading("Edad", text="Edad")

        self.tree.column("ID", width=100, anchor="center")
        self.tree.column("Nombre", width=200, anchor="w")
        self.tree.column("Correo", width=200, anchor="w")
        self.tree.column("Edad", width=50, anchor="center")

        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)

        self.tree.pack(fill="both", expand=True)

        # boton close
        btn_logout = tk.Button(self, text="Cerrar Sesión", bg="#e94e77", fg="white", font=("Arial", 14),
                               command=self.logout)
        btn_logout.pack(pady=10)

        #llamar el metodo
        self.cargar_datos_alumnos()

    def cargar_datos_alumnos(self):
        """carga los datos de los alumnos en la tabla"""
        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT id_alumno, nombre, email, edad FROM Alumnos")
            alumnos = cursor.fetchall()

            # limpia
            for row in self.tree.get_children():
                self.tree.delete(row)

            # insertar en la tabla
            for alumno in alumnos:
                self.tree.insert("", tk.END, values=alumno)

        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar los datos: {e}")
        finally:
            if conn:
                conn.close()

    def abrir_carreras(self):
        """abrir carreras form"""
        carreras_window = CarrerasForm(self)
        carreras_window.grab_set()  # bloquea la otra ven cuando esta abierta

    def abrir_nacionalidades(self):
        from TablasIUD.nacionalidad_forms import NacionalidadForm
        nacionalidad_window = Nacionalidad(self)
        nacionalidad_window.formulario()
        nacionalidad_window.grab_set()

    def abrir_generos(self):
        genero_window = GeneroForm(self)
        genero_window.grab_set()

    def abrir_inscripcion(self):
        inscripcion_window = InscripcionForm(self, nombre_usuario=self.nombre_usuario)#self.nombre_usuario)
        inscripcion_window.grab_set()

    def abrir_alumnos(self):
        alumnos_window = InscripcionForm(self, self.nombre_usuario)
        inscripcion_window.grab_set()

    def logout(self):
        """cierra sesión"""
        from Forms.login_form import LoginForm
        messagebox.showinfo("Cerrar Sesión", "Has cerrado sesion!!!")
        self.destroy()
        app= LoginForm()
        app.mainloop()

