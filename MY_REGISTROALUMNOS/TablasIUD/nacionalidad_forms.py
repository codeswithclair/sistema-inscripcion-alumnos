import tkinter as tk
import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox
from DATABASE.conexion import conectar_bd

# Clase Nacionalidad con CRUD completo
class Nacionalidad:
    def __init__(self, master=None):
        self.base = tk.Toplevel(master)
        self.texBoxId = None
        self.texBoxNacionalidad = None
        self.tree = None

    def formulario(self):
        try:
            self.base = Tk()
            self.base.geometry("600x400")
            self.base.title("Gestión de Nacionalidades")


            # Frame principal
            groupBox = LabelFrame(self.base, text="Datos Nacionalidad", padx=5, pady=5)
            groupBox.grid(row=0, column=0, padx=10, pady=10)

            # Campo ID
            Label(groupBox, text="ID:", font=("Arial", 12)).grid(row=0, column=0)
            self.texBoxId = Entry(groupBox)
            self.texBoxId.grid(row=0, column=1)

            # Campo Nacionalidad
            Label(groupBox, text="Nacionalidad:", font=("Arial", 12)).grid(row=1, column=0)
            self.texBoxNacionalidad = Entry(groupBox)
            self.texBoxNacionalidad.grid(row=1, column=1)

            # Botones CRUD
            Button(groupBox, text="Guardar", width=10, command=self.guardarRegistros).grid(row=2, column=0)
            Button(groupBox, text="Modificar", width=10, command=self.modificarRegistros).grid(row=2, column=1)
            Button(groupBox, text="Eliminar", width=10, command=self.eliminarRegistros).grid(row=2, column=2)

            # Tabla (TreeView)
            self.tree = ttk.Treeview(self.base, columns=("ID", "Nacionalidad"), show="headings", height=5)
            self.tree.column("#1", anchor="center")
            self.tree.heading("#1", text="ID")
            self.tree.column("#2", anchor="center")
            self.tree.heading("#2", text="Nacionalidad")
            self.tree.grid(row=3, column=0, padx=10, pady=10, columnspan=3)

            self.mostrarDatos()  # Cargar datos al abrir
            self.base.mainloop()

        except Exception as error:
            print(f"Error al mostrar la interfaz: {error}")

    # FUNCIONES CRUD
    def guardarRegistros(self):
        id_nacionalidad = self.texBoxId.get()
        nombre = self.texBoxNacionalidad.get()

        if not id_nacionalidad or not nombre:
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        conn = conectar_bd()
        if conn:
            try:
                cursor = conn.cursor()
                sql = "INSERT INTO nacionalidad (id_nacionalidad, nombre) VALUES (%s, %s)"
                cursor.execute(sql, (id_nacionalidad, nombre))
                conn.commit()
                messagebox.showinfo("Éxito", "Registro guardado correctamente.")
                self.mostrarDatos()  # Actualiza la tabla
                self.texBoxId.delete(0, END)
                self.texBoxNacionalidad.delete(0, END)
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"No se pudo insertar el registro: {e}")
            finally:
                cursor.close()
                conn.close()

    def modificarRegistros(self):
        id_nacionalidad = self.texBoxId.get()
        nombre = self.texBoxNacionalidad.get()

        if not id_nacionalidad or not nombre:
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        conn = conectar_bd()
        if conn:
            try:
                cursor = conn.cursor()
                sql = "UPDATE nacionalidad SET nombre = %s WHERE id_nacionalidad = %s"
                cursor.execute(sql, (nombre, id_nacionalidad))
                conn.commit()
                if cursor.rowcount > 0:
                    messagebox.showinfo("Éxito", "Registro actualizado correctamente.")
                    self.mostrarDatos()  # Refresca la tabla
                else:
                    messagebox.showwarning("Aviso", "No se encontró un registro con ese ID.")
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"No se pudo modificar el registro: {e}")
            finally:
                cursor.close()
                conn.close()

    def eliminarRegistros(self):
        id_nacionalidad = self.texBoxId.get()

        if not id_nacionalidad:
            messagebox.showerror("Error", "El ID es obligatorio para eliminar.")
            return

        conn = conectar_bd()
        if conn:
            try:
                cursor = conn.cursor()
                sql = "DELETE FROM nacionalidad WHERE id_nacionalidad = %s"
                cursor.execute(sql, (id_nacionalidad,))
                conn.commit()
                if cursor.rowcount > 0:
                    messagebox.showinfo("Éxito", "Registro eliminado correctamente.")
                    self.mostrarDatos()  # Refresca la tabla
                    self.texBoxId.delete(0, END)
                    self.texBoxNacionalidad.delete(0, END)
                else:
                    messagebox.showwarning("Aviso", "No se encontró un registro con ese ID.")
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"No se pudo eliminar el registro: {e}")
            finally:
                cursor.close()
                conn.close()

    def mostrarDatos(self):
        """Carga los datos en el TreeView."""
        conn = conectar_bd()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT id_nacionalidad, nombre FROM nacionalidad")
                rows = cursor.fetchall()

                # Limpiar tabla antes de insertar nuevos datos
                for item in self.tree.get_children():
                    self.tree.delete(item)

                # Insertar nuevos datos
                for row in rows:
                    self.tree.insert("", "end", values=row)

            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"No se pudo recuperar los datos: {e}")
            finally:
                cursor.close()
                conn.close()


# Crear e iniciar la interfaz
app = Nacionalidad()
app.formulario()


