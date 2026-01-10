# System-Inscription-students
Database system for student registration and enrollment management using MySQL and PYTHON.

## 📝 Overview
This project is a **desktop application** designed to manage the **registration and enrollment of students** in educational institutions. It integrates a **MySQL relational database** with a **Python Tkinter graphical interface**, allowing users to perform CRUD operations while maintaining data integrity.

The database was designed using **entity–relationship modeling**, following normalization principles and real-world academic workflows.

---

## 🛠️ Technologies Used
- Python  
- Tkinter (GUI)  
- MySQL  
- SQL  
- YAML  

---

## 🗂️ Database Design
The database is composed of multiple related entities that model an academic enrollment system.

### 📊 Main Entities
- **Alumnos** – Student personal and academic information  
- **Inscripcion** – Enrollment records linking students, institutions, and careers  
- **Instituciones** – Educational institutions  
- **Carreras** – Academic programs  
- **Instituciones_has_Carreras** – Relationship between institutions and careers  
- **Usuarios** – System users (login/authentication)

### 📍 Location Structure
- **Estados**
- **Ciudades**
- **Colonias**
- **Calles**

### 📚 Reference Tables
- **Genero**
- **Estado_civil**
- **Nacionalidad**
- **Preparatorias**

All tables are connected using **primary keys and foreign keys**, ensuring referential integrity.

## 🗺️ Database Diagram

![Database Diagram](Images/database-diagram.png)

-- 

## 📂 Project Structure

```text
📁 MY_REGISTRO_ALUMNOS
│
├── 📁 database
│   └── conexion.py
│
├── 📁 forms
│   ├── __init__.py
│   ├── admin_form.py
│   ├── alumnos_form.py
│   ├── inscripcion_form.py
│   ├── instituciones_form.py
│   ├── login_form.py
│   └── perfil_alumno.py
│
├── 📁 tablas_iud
│   ├── carreras_form.py
│   ├── generos_form.py
│   └── nacionalidad_form.py
│
├── 📁 images
│   └── logo.png
│
├── __init__.py
└── main.py
```
## ⚙️ Key Features
- Student registration and enrollment
- Login system with admin access
- Automatic enrollment ID generation
- Database validation before insertion
- CRUD operations for students, careers, institutions, gender, and nationality
- Modular and organized GUI structure

---

## 🎯 Purpose
This project was created for an **academic course**, focusing on:
- Relational database design  
- GUI–database integration  
- Real-world academic workflows  
- Clean and modular Python architecture  

---

## ▶️ How to Run
1. Create the MySQL database and tables  
2. Update database credentials in `DATABASE/conexion.py`  
3. Install required dependencies  
4. Run the application:
   ```bash
   python mainapp.py

## 👩‍💻 Author
Persia Clarisse Burciaga Acevedo
