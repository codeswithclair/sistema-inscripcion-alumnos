import tkinter as tk
from tkinter import ttk, messagebox
from DATABASE.conexion import conectar_bd

class CarrerasForm(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Gestion de Carreras")
        self.geometry("650x450")
        self.resizable(False, False)
        self.config(bg="#9CC5A1") ##f0f4f7


        self.update_idletasks()
        width, height = 650, 450
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")


        input_frame = tk.Frame(self, bg="#9CC5A1")
        input_frame.pack(pady=10, padx=20, fill="x")

        # id carrera
        tk.Label(input_frame, text="ID_Carrera:", bg="#9CC5A1").grid(row=0, column=0, sticky="e")
        self.entry_id = tk.Entry(input_frame, width=10, fg="gray")
        self.entry_id.insert(0, "Máx 6 dígitos)")
        self.entry_id.grid(row=0, column=1, padx=5, pady=5)
        self.entry_id.bind("<FocusIn>", self.clear_placeholder)
        self.entry_id.bind("<FocusOut>", self.buscar_carrera)
        self.entry_id.bind("<KeyRelease>", self.validar_id)
        self.entry_id.bind("<Return>", lambda e: self.entry_nombre.focus())

        # nombre
        label_carreras = tk.Label(self, text="Carreras", font=("Arial", 24, "bold"), bg="#f0f4f7", fg="#333")
        tk.Label(input_frame, text="Nombre de Carrera:", bg="#9CC5A1").grid(row=1, column=0, sticky="e")
        self.entry_nombre = tk.Entry(input_frame, width=30, fg="gray")
        self.entry_nombre.insert(0, "Máx 40 caracteres")
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)
        self.entry_nombre.bind("<FocusIn>", self.clear_placeholder)
        self.entry_nombre.bind("<KeyRelease>", self.validar_nombre)
        self.entry_nombre.bind("<Return>", lambda e: self.btn_guardar.focus())

# 49A078 JUNGLE GREEN
# 04471C pakistan green


        # botones
        btn_frame = tk.Frame(self, bg="#9CC5A1")
        btn_frame.pack(pady=10)
        self.btn_guardar = tk.Button(btn_frame, text="Guardar", command=self.guardar_carrera, state="disabled",bg="white", fg="#4A7856")  # Verde con texto blanco
                             #font=("Arial", 9, "bold"),                                                         # #4CAF50
                             #activebackground="#1A1F16",
                             #activeforeground="white")
        self.btn_guardar.grid(row=0, column=0, padx=5)
        self.btn_actualizar = tk.Button(btn_frame, text="Actualizar", command=self.actualizar_carrera, state="disabled")
        self.btn_actualizar.grid(row=0, column=1, padx=5)
        self.btn_eliminar = tk.Button(btn_frame, text="Eliminar", command=self.eliminar_carrera, state="disabled")
        self.btn_eliminar.grid(row=0, column=2, padx=5)

        # tabla con scroll
        table_frame = tk.Frame(self, bg="#f0f4f7")
        table_frame.pack(pady=10, padx=20, fill="both", expand=True)
        scroll_y = ttk.Scrollbar(table_frame, orient="vertical")
        scroll_y.pack(side="right", fill="y")
        scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        scroll_x.pack(side="bottom", fill="x")

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Nombre"), show="headings",
                                 yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        self.tree.heading("ID", text="ID Carrera")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.column("ID", width=100, anchor="center")
        self.tree.column("Nombre", width=250, anchor="w")
        self.tree.pack(fill="both", expand=True)
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)
        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_carrera)

        self.cargar_datos()

    def clear_placeholder(self, event):
        if event.widget.get() in ["Máx 6 dígitos)", " Máx 40 caracteres"]:
            event.widget.delete(0, tk.END)
            event.widget.config(fg="black")

    def validar_id(self, event=None):
        id_carrera = self.entry_id.get().strip()
        if not id_carrera.isdigit() or len(id_carrera) > 6:
            self.entry_id.delete(6, tk.END)

    def validar_nombre(self, event=None):
        nombre = self.entry_nombre.get().strip()
        if len(nombre) > 100:
            self.entry_nombre.delete(100, tk.END)

    def buscar_carrera(self, event=None):
        """Busca si el ID existe en la BD y autocompleta los datos"""
        id_carrera = self.entry_id.get().strip()
        if not id_carrera:
            self.limpiar_campos()
            return

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT nombre FROM Carreras WHERE id_carrera = %s", (id_carrera,))
            carrera = cursor.fetchone()
            conn.close()

            if carrera:
                self.entry_nombre.delete(0, tk.END)
                self.entry_nombre.insert(0, carrera[0])
                self.btn_guardar.config(state="disabled")
                self.btn_actualizar.config(state="normal")

                # Verificar si se puede eliminar
                if self.verificar_relaciones(id_carrera):
                    self.btn_eliminar.config(state="disabled")
                else:
                    self.btn_eliminar.config(state="normal")

            else:
                self.entry_nombre.delete(0, tk.END)
                self.btn_guardar.config(state="normal")
                self.btn_actualizar.config(state="disabled")
                self.btn_eliminar.config(state="disabled")

        except Exception as e:
            messagebox.showerror("Error", f"ERROR: {e}")

    def guardar_carrera(self):
        id_carrera = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()

        if not id_carrera or not nombre:
            messagebox.showwarning("Advertencia", "No puedes dejar campos vacíos")
            return

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Carreras WHERE id_carrera = %s", (id_carrera,))
            if cursor.fetchone():
                messagebox.showwarning("Advertencia", "Ya existe esa carrera!")
                return

            cursor.execute("INSERT INTO Carreras (id_carrera, nombre) VALUES (%s, %s)", (id_carrera, nombre))
            conn.commit()
            conn.close()
            messagebox.showinfo("Éxito", "Carrera guardada!")
            self.cargar_datos()
            self.limpiar_campos()
        except Exception as e:
            messagebox.showerror("Error", f"Tipo de dato equivocado!")

    def actualizar_carrera(self):
        id_carrera = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()

        if not id_carrera or not nombre:
            messagebox.showwarning("Advertencia", "No puedes dejar campos vacios!!!")
            return

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("UPDATE Carreras SET nombre = %s WHERE id_carrera = %s", (nombre, id_carrera))
            conn.commit()
            conn.close()
            messagebox.showinfo("Éxito", "Carrera actualizada!")
            self.cargar_datos()
            self.limpiar_campos()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar: {e}")

    def verificar_relaciones(self, id_carrera):
        try:
            conn = conectar_bd()
            cursor = conn.cursor()

            # revisar si existe en inscripcion
            cursor.execute("SELECT COUNT(*) FROM Inscripcion WHERE id_carrera = %s", (id_carrera,))
            inscripcion = cursor.fetchone()[0]

            # revisar si existe en institucion_carrera
            cursor.execute("SELECT COUNT(*) FROM instituciones_carreras WHERE id_carrera = %s", (id_carrera,))
            institucion_carrera = cursor.fetchone()[0]

            conn.close()

            return inscripcion > 0 or institucion_carrera > 0

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo verificar relaciones: {e}")
            return True  # por seguridad no permitir borrar si hay error

    def eliminar_carrera(self):
        """Elimina una carrera si no tiene dependencias en otras tablas"""
        id_carrera = self.entry_id.get().strip()

        if not id_carrera:
            messagebox.showwarning("Advertencia", "Debes ingresar un ID válido!")
            return

        if self.verificar_relaciones(id_carrera):
            messagebox.showwarning("Advertencia",
                                   "No se puede eliminar la carrera porque tiene registros en otras tablas!")
            return

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Carreras WHERE id_carrera = %s", (id_carrera,))
            conn.commit()
            conn.close()

            messagebox.showinfo("Éxito", "Carrera eliminada correctamente!")
            self.cargar_datos()
            self.limpiar_campos()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo eliminar: {e}")

    def seleccionar_carrera(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0], "values")
            self.entry_id.delete(0, tk.END)
            self.entry_id.insert(0, values[0])
            self.entry_nombre.delete(0, tk.END)
            self.entry_nombre.insert(0, values[1])
            self.btn_guardar.config(state="disabled")
            self.btn_actualizar.config(state="normal")
            self.btn_eliminar.config(state="normal")

    def limpiar_campos(self):
        self.entry_id.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.btn_guardar.config(state="disabled")
        self.btn_actualizar.config(state="disabled")
        self.btn_eliminar.config(state="disabled")

    def cargar_datos(self):
        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT id_carrera, nombre FROM Carreras")
            carreras = cursor.fetchall()
            conn.close()

            for row in self.tree.get_children():
                self.tree.delete(row)

            for carrera in carreras:
                self.tree.insert("", tk.END, values=carrera)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar los datos: {e}")

            #si existe un error en la base de datos, manda un msj