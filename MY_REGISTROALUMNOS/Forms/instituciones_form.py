import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

def conectar_bd():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="maroon",
        database="my_registroalumnos"
    )

def cargar_estados():
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("SELECT id_estado, nombre FROM estados ORDER BY nombre")
    estados = cursor.fetchall()
    conn.close()
    estado_map.clear()
    for id_estado, nombre in estados:
        estado_map[nombre] = id_estado
    combo_estado['values'] = list(estado_map.keys())
    combo_estado.set("")

def on_estado_select(event):
    estado = combo_estado.get()
    if not estado: return
    id_estado = estado_map[estado]
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("SELECT id_ciudad, nombre_ciudad FROM ciudades WHERE id_estado = %s ORDER BY nombre_ciudad", (id_estado,))
    ciudades = cursor.fetchall()
    conn.close()
    ciudad_map.clear()
    for id_ciudad, nombre in ciudades:
        ciudad_map[nombre] = id_ciudad
    combo_ciudad['values'] = list(ciudad_map.keys())
    combo_ciudad.set("")
    combo_ciudad['state'] = "readonly"
    combo_colonia.set("")
    combo_calle.set("")
    combo_colonia['values'] = []
    combo_calle['values'] = []

def on_ciudad_select(event):
    ciudad = combo_ciudad.get()
    if not ciudad: return
    id_ciudad = ciudad_map[ciudad]
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("SELECT id_colonia, nombre FROM colonias WHERE id_ciudad = %s ORDER BY nombre", (id_ciudad,))
    colonias = cursor.fetchall()
    conn.close()
    colonia_map.clear()
    for id_colonia, nombre in colonias:
        colonia_map[nombre] = id_colonia
    combo_colonia['values'] = list(colonia_map.keys())
    combo_colonia.set("")
    combo_colonia['state'] = "readonly"
    combo_calle.set("")
    combo_calle['values'] = []

def on_colonia_select(event):
    colonia = combo_colonia.get()
    if not colonia: return
    id_colonia = colonia_map[colonia]
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("SELECT id_calle, nombre FROM calles WHERE id_colonia = %s ORDER BY nombre", (id_colonia,))
    calles = cursor.fetchall()
    conn.close()
    calle_map.clear()
    for id_calle, nombre in calles:
        calle_map[nombre] = id_calle
    combo_calle['values'] = list(calle_map.keys())
    combo_calle.set("")
    combo_calle['state'] = "readonly"

def guardar():
    id_institucion = entry_id.get().strip()
    nombre = entry_nombre.get().strip()
    calle = combo_calle.get()

    if not id_institucion.isdigit():
        messagebox.showerror("Error", "ID debe ser numérico")
        return
    if not nombre or not calle:
        messagebox.showerror("Error", "Nombre e ID Calle son obligatorios")
        return
    id_calle = calle_map.get(calle)
    try:
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM instituciones WHERE id_institucion = %s", (id_institucion,))
        if cursor.fetchone():
            messagebox.showwarning("Advertencia", "Ya existe una institución con ese ID")
            return
        cursor.execute("""
            INSERT INTO instituciones (id_institucion, id_calle, nombre_institucion)
            VALUES (%s, %s, %s)
        """, (id_institucion, id_calle, nombre))
        conn.commit()
        messagebox.showinfo("Éxito", "Institución guardada correctamente")
        cargar_tabla()
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        conn.close()

def cargar_tabla():
    for row in tree.get_children():
        tree.delete(row)
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT i.id_institucion, i.nombre_institucion, ca.nombre, co.nombre, ci.nombre_ciudad, es.nombre
        FROM instituciones i
        JOIN calles ca ON i.id_calle = ca.id_calle
        JOIN colonias co ON ca.id_colonia = co.id_colonia
        JOIN ciudades ci ON co.id_ciudad = ci.id_ciudad
        JOIN estados es ON ci.id_estado = es.id_estado
    """)
    for row in cursor.fetchall():
        tree.insert('', tk.END, values=row)
    conn.close()


estado_map = {}
ciudad_map = {}
colonia_map = {}
calle_map = {}

root = tk.Tk()
root.title("Mantenimiento a Instituciones")

tk.Label(root, text="ID Institución:").grid(row=0, column=0)
entry_id = tk.Entry(root)
entry_id.grid(row=0, column=1)

tk.Label(root, text="Nombre:").grid(row=1, column=0)
entry_nombre = tk.Entry(root)
entry_nombre.grid(row=1, column=1)

tk.Label(root, text="Estado:").grid(row=2, column=0)
combo_estado = ttk.Combobox(root, state="readonly")
combo_estado.grid(row=2, column=1)
combo_estado.bind("<<ComboboxSelected>>", on_estado_select)

tk.Label(root, text="Ciudad:").grid(row=3, column=0)
combo_ciudad = ttk.Combobox(root, state="disabled")
combo_ciudad.grid(row=3, column=1)
combo_ciudad.bind("<<ComboboxSelected>>", on_ciudad_select)

tk.Label(root, text="Colonia:").grid(row=4, column=0)
combo_colonia = ttk.Combobox(root, state="disabled")
combo_colonia.grid(row=4, column=1)
combo_colonia.bind("<<ComboboxSelected>>", on_colonia_select)

tk.Label(root, text="Calle:").grid(row=5, column=0)
combo_calle = ttk.Combobox(root, state="disabled")
combo_calle.grid(row=5, column=1)

tk.Button(root, text="Guardar", command=guardar).grid(row=6, column=0, columnspan=2, pady=10)


columns = ("ID", "Nombre", "Calle", "Colonia", "Ciudad", "Estado")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)
tree.grid(row=7, column=0, columnspan=2, pady=10)


cargar_estados()
cargar_tabla()

root.mainloop()
