import tkinter as tk
from tkinter import messagebox
import mysql.connector

class GeneroForm(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Gestión de Géneros")
        self.geometry("400x300")
        self.resizable(False, False)
        self.config(bg="#f0f4f7")
        self.focus_set()
        self.grab_set()

        def conectar_bd():
            return mysql.connector.connect(
                host="localhost",
                user="root",
                password="maroon",
                database="my_registroalumnos"
            )

        def validar_id(event=None):
            id_genero = entry_id.get()
            if not id_genero.isdigit() or len(id_genero) > 2:
                messagebox.showerror("Error", "ID debe ser numérico y de máximo 2 dígitos")
                return
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM genero WHERE id_genero = %s", (id_genero,))
            row = cursor.fetchone()
            conn.close()
            if row:
                entry_nombre.delete(0, tk.END)
                entry_nombre.insert(0, row[1])

        def buscar():
            id_genero = entry_id.get()
            if not id_genero.isdigit() or len(id_genero) > 2:
                messagebox.showerror("Error", "ID debe ser numérico y de máximo 2 dígitos")
                return
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM genero WHERE id_genero = %s", (id_genero,))
            row = cursor.fetchone()
            conn.close()
            if row:
                entry_nombre.delete(0, tk.END)
                entry_nombre.insert(0, row[1])
            else:
                messagebox.showinfo("Info", "No se encontró el registro")

        def guardar():
            id_genero = entry_id.get()
            nombre = entry_nombre.get()
            if not id_genero.isdigit() or len(id_genero) > 2:
                messagebox.showerror("Error", "ID debe ser numérico y de máximo 2 dígitos")
                return
            if len(nombre) > 20 or not nombre.strip():
                messagebox.showerror("Error", "Nombre no debe exceder 20 caracteres y no puede estar vacío")
                return
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM genero WHERE id_genero = %s", (id_genero,))
            row = cursor.fetchone()
            if row:
                cursor.execute("UPDATE genero SET nombre = %s WHERE id_genero = %s", (nombre, id_genero))
            else:
                cursor.execute("INSERT INTO genero (id_genero, nombre) VALUES (%s, %s)", (id_genero, nombre))
            conn.commit()
            conn.close()
            messagebox.showinfo("Éxito", "Datos guardados correctamente")
            mostrar_todos()

        def eliminar():
            id_genero = entry_id.get()
            if not id_genero.isdigit():
                messagebox.showerror("Error", "ID debe ser numérico")
                return
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM alumnos WHERE id_genero = %s", (id_genero,))
            if cursor.fetchone()[0] > 0:
                messagebox.showerror("Error", "No se puede eliminar, tiene registros asociados")
                return
            cursor.execute("DELETE FROM genero WHERE id_genero = %s", (id_genero,))
            conn.commit()
            conn.close()
            messagebox.showinfo("Éxito", "Registro eliminado")
            mostrar_todos()

        def mostrar_todos():
            conn = conectar_bd()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM genero")
            rows = cursor.fetchall()
            conn.close()
            listbox.delete(0, tk.END)
            for row in rows:
                listbox.insert(tk.END, row)

        def cargar_desde_lista(event):
            seleccionado = listbox.curselection()
            if seleccionado:
                data = listbox.get(seleccionado)
                entry_id.delete(0, tk.END)
                entry_id.insert(0, data[0])
                entry_nombre.delete(0, tk.END)
                entry_nombre.insert(0, data[1])

        # Interfaz
        tk.Label(self, text="ID Género:").grid(row=0, column=0)
        entry_id = tk.Entry(self)
        entry_id.grid(row=0, column=1)
        entry_id.bind("<FocusOut>", validar_id)
        entry_id.focus_set()

        tk.Label(self, text="Nombre:").grid(row=1, column=0)
        entry_nombre = tk.Entry(self)
        entry_nombre.grid(row=1, column=1)

        tk.Button(self, text="Buscar", command=buscar).grid(row=2, column=0)
        tk.Button(self, text="Guardar", command=guardar).grid(row=2, column=1)
        tk.Button(self, text="Eliminar", command=eliminar).grid(row=2, column=2)

        listbox = tk.Listbox(self, width=50)
        listbox.grid(row=3, column=0, columnspan=3)
        listbox.bind("<<ListboxSelect>>", cargar_desde_lista)

        mostrar_todos()
