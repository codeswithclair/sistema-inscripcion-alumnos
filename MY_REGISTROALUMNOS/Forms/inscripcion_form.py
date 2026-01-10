import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from DATABASE.conexion import conectar_bd


class InscripcionForm(tk.Toplevel):
    def __init__(self, master=None, nombre_usuario=""):
        super().__init__(master)
        self.title("Inscripción de Alumnos")
        self.geometry("800x550")
        self.config(bg="#f0f4f7")
        self.resizable(False, False)

        title_label = tk.Label(self, text="Inscripcion de Alumnos", font=("Arial", 24, "bold"), bg="#72CEBF", fg="#333")
        title_label.pack(pady=10)  # 9CC5A1




        # --- Top Info (usuario y fecha)
        top_frame = tk.Frame(self, bg="#f0f4f7")
        top_frame.pack(pady=0, anchor="ne", fill="x")

        #tk.Label(self, text=f"Nombre login: {nombre_usuario}", bg="#f0f4f7", font=("Arial", 10)).pack(anchor="nw",
                                                                                                      #padx=10)

        lbl_usuario = tk.Label(top_frame, text=f"Nombre de Login: {nombre_usuario}", bg="#f0f4f7",
                               font=("Times New Roman", 10, "italic"))
        lbl_usuario.pack(side="left", padx=10)

        lbl_fecha = tk.Label(top_frame, text=f"fecha: {datetime.now().strftime('%d/%m/%Y')}", bg="#f0f4f7", font=("Times New Roman", 10, "italic"))
        lbl_fecha.pack(side="right", padx=10)

        # --- Formulario
        form_frame = tk.Frame(self, bg="#f0f4f7")
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="No_control:", bg="#f0f4f7").grid(row=0, column=0, sticky="e")
        self.entry_control = tk.Entry(form_frame, width=20)
        self.entry_control.grid(row=0, column=1, padx=5)
        self.entry_control.bind("<FocusOut>", self.verificar_alumno)
        self.entry_control.bind("<Return>", lambda e: self.combo_inst.focus())

        tk.Label(form_frame, text="nombre:", bg="#f0f4f7").grid(row=0, column=2, sticky="e")
        self.lbl_nombre = tk.Label(form_frame, text="", bg="#f0f4f7")
        self.lbl_nombre.grid(row=0, column=3)

        tk.Label(form_frame, text="Paterno:", bg="#f0f4f7").grid(row=1, column=2, sticky="e")
        self.lbl_paterno = tk.Label(form_frame, text="", bg="#f0f4f7")
        self.lbl_paterno.grid(row=1, column=3)

        tk.Label(form_frame, text="Materno:", bg="#f0f4f7").grid(row=2, column=2, sticky="e")
        self.lbl_materno = tk.Label(form_frame, text="", bg="#f0f4f7")
        self.lbl_materno.grid(row=2, column=3)

        tk.Label(form_frame, text="Institución:", bg="#f0f4f7").grid(row=1, column=0, sticky="e")
        self.combo_inst = ttk.Combobox(form_frame, state="readonly", width=30)
        self.combo_inst.grid(row=1, column=1)
        self.combo_inst.bind("<<ComboboxSelected>>", self.cargar_carreras)
        self.combo_inst.bind("<Return>", lambda e: self.combo_carrera.focus())

        tk.Label(form_frame, text="Carrera:", bg="#f0f4f7").grid(row=2, column=0, sticky="e")
        self.combo_carrera = ttk.Combobox(form_frame, state="readonly", width=20)
        self.combo_carrera.grid(row=2, column=1)
        self.combo_carrera.bind("<Return>", lambda e: self.guardar())
        self.combo_carrera.bind("<FocusOut>", lambda e: self.filtrar_inscripciones())
        self.combo_inst.bind("<FocusOut>", lambda e: self.filtrar_inscripciones())

        # --- Botones
        btn_frame = tk.Frame(self, bg="#f0f4f7")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="guardar", bg="#a8d08d", command=self.guardar).pack(side="left", padx=10)
        tk.Button(btn_frame, text="modificar", bg="#f4b084", command=self.modificar).pack(side="left", padx=10)
        tk.Button(btn_frame, text="eliminar", bg="#ff9999", command=self.eliminar).pack(side="left", padx=10)

        tk.Button(btn_frame, text="limpiar", bg="#d9d9d9", command=self.limpiar_campos).pack(side="left", padx=10)


        # --- Tabla de inscripciones
        self.tree = ttk.Treeview(self,
                                 columns=("id", "alumno", "nombre", "paterno", "materno", "institucion", "carrera"),
                                 show="headings", height=10)
        self.tree.pack(padx=20, pady=10, fill="both", expand=True)

        for col, name in zip(("id", "alumno", "nombre", "paterno", "materno", "institucion", "carrera"),
                             ["id", "control", "nombre", "paterno", "materno", "tec", "carrera"]):
            self.tree.heading(col, text=name)
            self.tree.column(col, width=100)

        self.cargar_instituciones()
        #self.cargar_tabla()

        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_inscripcion)
        self.id_inscripcion_seleccionada = None

        # para cuando se selecciona la inscripcion, se llenan los campos de las cajas de texto


    def seleccionar_inscripcion(self, event=None):
        seleccion = self.tree.focus()
        if not seleccion:
            return

        datos = self.tree.item(seleccion)["values"]
        if datos:
            self.id_inscripcion_seleccionada = datos[0]  # id_inscripcion
            id_alumno = datos[1]
            nombre = datos[2]
            paterno = datos[3]
            materno = datos[4]
            nombre_inst = datos[5]
            nombre_carrera = datos[6]

            # llenar entrada del número de control
            self.entry_control.delete(0, tk.END)
            self.entry_control.insert(0, id_alumno)

            # llenar etiquetas del alumno
            self.lbl_nombre.config(text=nombre)
            self.lbl_paterno.config(text=paterno)
            self.lbl_materno.config(text=materno)

            # llenar combos
            self.combo_inst.set(nombre_inst)
            self.combo_carrera.set(nombre_carrera)

    def filtrar_inscripciones(self):
        id_alumno = self.entry_control.get().strip()
        carrera = self.combo_carrera.get().strip()
        inst = self.combo_inst.get().strip()

        if not carrera or not inst or id_alumno:
            return  # Solo aplica si NO hay alumno y sí hay carrera e institución

        id_inst = self.instituciones.get(inst)
        id_carrera = self.carreras.get(carrera)

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT i.id_inscripcion, a.id_alumno, a.nombre, a.paterno, a.materno,
                       inst.nombre_institucion, c.nombre
                FROM inscripcion i
                JOIN alumnos a ON a.id_alumno = i.id_alumno
                JOIN carreras c ON c.id_carrera = i.id_carrera
                JOIN instituciones inst ON inst.id_institucion = i.id_institucion
                WHERE i.id_carrera = %s AND i.id_institucion = %s
            """, (id_carrera, id_inst))
            datos = cursor.fetchall()
            conn.close()

            self.tree.delete(*self.tree.get_children())
            for fila in datos:
                self.tree.insert("", tk.END, values=fila)
        except Exception as e:
            messagebox.showerror("error", f"no se pudo filtrar: {e}")

    def verificar_alumno(self, event=None):
        id_alumno = self.entry_control.get().strip()
        if not id_alumno:
            return

        try:
            conn = conectar_bd()
            cursor = conn.cursor()

            # Obtener nombre completo del alumno
            cursor.execute("SELECT nombre, paterno, materno FROM alumnos WHERE id_alumno = %s", (id_alumno,))
            alumno = cursor.fetchone()

            if alumno:
                self.lbl_nombre.config(text=alumno[0])
                self.lbl_paterno.config(text=alumno[1])
                self.lbl_materno.config(text=alumno[2])

                # Cargar tabla filtrada por alumno
                self.cargar_tabla(id_alumno=id_alumno)

                # Obtener la inscripción si existe
                cursor.execute("""
                    SELECT i.id_inscripcion, i.id_institucion, i.id_carrera
                    FROM inscripcion i
                    WHERE i.id_alumno = %s
                    LIMIT 1
                """, (id_alumno,))
                datos = cursor.fetchone()

                if datos:
                    self.id_inscripcion_seleccionada = datos[0]
                    id_inst = datos[1]
                    id_carrera = datos[2]

                    # Establecer institución
                    nombre_inst = next((nombre for nombre, id_val in self.instituciones.items() if id_val == id_inst),
                                       None)
                    if nombre_inst:
                        self.combo_inst.set(nombre_inst)
                        self.cargar_carreras()  # Cargar carreras para esa institución

                        # Establecer carrera si pertenece a esa institución
                        nombre_carrera = next(
                            (nombre for nombre, id_val in self.carreras.items() if id_val == id_carrera), None)
                        if nombre_carrera:
                            self.combo_carrera.set(nombre_carrera)
                        else:
                            messagebox.showwarning("Advertencia",
                                                   "La carrera registrada no pertenece a esta institución.")
                else:
                    self.id_inscripcion_seleccionada = None

            else:
                self.lbl_nombre.config(text="no existe")
                self.lbl_paterno.config(text="")
                self.lbl_materno.config(text="")
                self.id_inscripcion_seleccionada = None

        except Exception as e:
            messagebox.showerror("error", f"fallo al verificar alumno: {e}")
        finally:
            if conn:
                conn.close()

    def cargar_instituciones(self):
        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT id_institucion, nombre_institucion FROM instituciones")
            datos = cursor.fetchall()
            self.instituciones = {nombre: id for id, nombre in datos}
            self.combo_inst["values"] = list(self.instituciones.keys())
            conn.close()
        except Exception as e:
            messagebox.showerror("error", f"fallo al cargar instituciones: {e}")

    def cargar_carreras(self, event=None):
        nombre_inst = self.combo_inst.get()
        id_inst = self.instituciones.get(nombre_inst)
        if not id_inst:
            return
        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT c.id_carrera, c.nombre FROM instituciones_carreras ic
                JOIN carreras c ON c.id_carrera = ic.id_carrera
                WHERE ic.id_institucion = %s
            """, (id_inst,))
            datos = cursor.fetchall()
            self.carreras = {nombre: id for id, nombre in datos}
            self.combo_carrera["values"] = list(self.carreras.keys())
            conn.close()
        except Exception as e:
            messagebox.showerror("error", f"fallo al cargar carreras: {e}")
            self.cargar_tabla()

    def generar_id_inscripcion(self):
        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT id_inscripcion FROM inscripcion ORDER BY id_inscripcion DESC LIMIT 1")
            last = cursor.fetchone()
            conn.close()

            if last:
                num = int(last[0][3:]) + 1
            else:
                num = 1

            return f"INS{str(num).zfill(3)}"
        except Exception as e:
            messagebox.showerror("error", f"no se pudo generar id: {e}")
            return None

    def guardar(self):
        id_insc = self.generar_id_inscripcion()
        id_alumno = self.entry_control.get().strip()
        id_inst = self.instituciones.get(self.combo_inst.get())
        id_carrera = self.carreras.get(self.combo_carrera.get())

        if not id_insc or not id_alumno or not id_inst:
            messagebox.showwarning("advertencia", "Faltan campos!")
            return
        if id_carrera is None:
            messagebox.showwarning("Advertencia", "Selecciona una carrera válida del listado.")
            return

        #if not id_carrera:
            #messagebox.showwarning("advertencia", "Esa institucion no ofrece esa carrera, escoger de las opciones!")
            #return

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            # validar que la carrera pertenece a la institución
            cursor.execute("""
                SELECT * FROM instituciones_carreras 
                WHERE id_institucion = %s AND id_carrera = %s
            """, (id_inst, id_carrera))
            relacion = cursor.fetchone()

            if not relacion:
                messagebox.showwarning("Error", "Esa carrera no pertenece a esa institución. escoge una válida.")
                conn.close()
                return

            # VALIDAR DUPLICADO SOLO POR id_alumno
            cursor.execute("SELECT * FROM inscripcion WHERE id_alumno = %s", (id_alumno,))
            ya_existe = cursor.fetchone()
            if ya_existe:
                messagebox.showwarning("Advertencia", "este alumno ya está inscrito en una institución/carrera")
                conn.close()
                return

            # GUARDAR
            cursor.execute("""
                INSERT INTO inscripcion (id_inscripcion, id_alumno, id_carrera, id_institucion, fecha_inscripcion)
                VALUES (%s, %s, %s, %s, CURDATE())
            """, (id_insc, id_alumno, id_carrera, id_inst))
            conn.commit()
            conn.close()

            messagebox.showinfo("ok", f"inscripción guardada con id {id_insc}")
            self.cargar_tabla()
        except Exception as e:
            messagebox.showerror("error", f"no se pudo guardar: {e}")

    def modificar(self):

        if not self.id_inscripcion_seleccionada:
            messagebox.showwarning("Selección:", "Selecciona una inscripción para modificar")
            return

        id_alumno = self.entry_control.get().strip()
        id_inst = self.instituciones.get(self.combo_inst.get())
        id_carrera = self.carreras.get(self.combo_carrera.get())
        id_insc = self.entry_control.get().strip()

        if not id_alumno or not id_inst:
            messagebox.showwarning("advertencia", "Faltan campos obligatorios")
            return
        #if not id_carrera:
            #messagebox.showwarning("advertencia", "Esa carrera no pertenece a esa institución. escoge una válida.")

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            # verificar que la carrera pertenezca a la institución
            cursor.execute("""
                SELECT * FROM instituciones_carreras 
                WHERE id_institucion = %s AND id_carrera = %s
            """, (id_inst, id_carrera))
            resultado = cursor.fetchone()

            if not resultado:
                messagebox.showwarning("Error", "Esa carrera no existe en esa institución. Escoger de las opciones!")
                conn.close()
                return

            cursor.execute("""
                UPDATE inscripcion
                SET id_institucion = %s, id_carrera = %s
                WHERE id_inscripcion = %s
            """, (id_inst, id_carrera, self.id_inscripcion_seleccionada))
            conn.commit()
            conn.close()

            messagebox.showinfo("OK!", "Inscripcion actualizada correctamente")
            self.cargar_tabla()
            self.id_inscripcion_seleccionada = None
            self.entry_control.delete(0, tk.END)
            self.combo_inst.set("")
            self.combo_carrera.set("")

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar{e}")




    def eliminar(self):
        if not self.id_inscripcion_seleccionada:
            messagebox.showwarning("selección", "selecciona una inscripción para eliminar")
            return

        confirm = messagebox.askyesno("confirmar", "¿estás seguro de eliminar esta inscripción?")
        if not confirm:
            return

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM inscripcion WHERE id_inscripcion = %s", (self.id_inscripcion_seleccionada,))
            conn.commit()
            conn.close()

            messagebox.showinfo("ok", "inscripción eliminada")
            self.cargar_tabla()
            self.id_inscripcion_seleccionada = None
            self.entry_control.delete(0, tk.END)
            self.combo_inst.set("")
            self.combo_carrera.set("")
        except Exception as e:
            messagebox.showerror("error", f"no se pudo eliminar: {e}")

    def cargar_tabla(self, id_alumno=None):
        for row in self.tree.get_children():
            self.tree.delete(row)

        try:
            conn = conectar_bd()
            cursor = conn.cursor()
            query = """
                SELECT i.id_inscripcion, a.id_alumno, a.nombre, a.paterno, a.materno,
                       inst.nombre_institucion, c.nombre
                FROM inscripcion i
                JOIN alumnos a ON a.id_alumno = i.id_alumno
                JOIN carreras c ON c.id_carrera = i.id_carrera
                JOIN instituciones inst ON inst.id_institucion = i.id_institucion
            """
            valores = []

            if id_alumno:
                query += " WHERE a.id_alumno = %s"
                valores.append(id_alumno)
            elif self.combo_inst.get() and self.combo_carrera.get():
                id_inst = self.instituciones.get(self.combo_inst.get())
                id_carrera = self.carreras.get(self.combo_carrera.get())
                query += " WHERE i.id_institucion = %s AND i.id_carrera = %s"
                valores.extend([id_inst, id_carrera])
            else:
                return  # No mostrar nada si no hay filtro

            cursor.execute(query, tuple(valores))
            rows = cursor.fetchall()
            for row in rows:
                self.tree.insert("", "end", values=row)
            conn.close()
        except Exception as e:
            messagebox.showerror("error", f"no se pudo cargar la tabla: {e}")

    #def limpiar_campos(self):
        #self.entry_control.delete(0, tk.END)
        #self.lbl_nombre.config(text="")
        #self.lbl_paterno.config(text="")
        #self.lbl_materno.config(text="")
        #self.combo_inst.set("")
        #self.combo_carrera.set("")
        #self.id_inscripcion_seleccionada = None
        #self.cargar_tabla()

    def limpiar_campos(self):
        self.entry_control.delete(0, tk.END)
        self.combo_inst.set("")
        self.combo_carrera.set("")
        self.lbl_nombre.config(text="")
        self.lbl_paterno.config(text="")
        self.lbl_materno.config(text="")
        self.id_inscripcion_seleccionada = None

        # Limpiar tabla
        for row in self.tree.get_children():
            self.tree.delete(row)

