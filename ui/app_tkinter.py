import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio

class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas - Dario Cobos")
        self.servicio = TareaServicio()

        # Configuración de Interfaz
        self.setup_ui()

        # --- MANEJO DE EVENTOS (.bind) ---
        # Enter para añadir
        self.entry_tarea.bind("<Return>", lambda event: self.btn_añadir())
        # Doble clic para completar
        self.listbox_tareas.bind("<Double-1>", lambda event: self.btn_completar())

    def setup_ui(self):
        # Campo de entrada
        self.entry_tarea = tk.Entry(self.root, width=40)
        self.entry_tarea.pack(pady=10, padx=10)

        # Botones
        tk.Button(self.root, text="Añadir Tarea", command=self.btn_añadir).pack()
        tk.Button(self.root, text="Marcar Completada", command=self.btn_completar).pack(pady=5)
        tk.Button(self.root, text="Eliminar", command=self.btn_eliminar).pack()

        # Lista visual
        self.listbox_tareas = tk.Listbox(self.root, width=50, height=10)
        self.listbox_tareas.pack(pady=10, padx=10)

    def btn_añadir(self):
        desc = self.entry_tarea.get()
        tarea = self.servicio.agregar_tarea(desc)
        if tarea:
            self.listbox_tareas.insert(tk.END, tarea.descripcion)
            self.entry_tarea.delete(0, tk.END)

    def btn_completar(self):
        try:
            indice = self.listbox_tareas.curselection()[0]
            self.servicio.marcar_completada(indice)
            # Feedback Visual
            texto_actual = self.listbox_tareas.get(indice)
            if "[Hecho]" not in texto_actual:
                self.listbox_tareas.delete(indice)
                self.listbox_tareas.insert(indice, f"{texto_actual} [Hecho]")
                self.listbox_tareas.itemconfig(indice, fg="gray")
        except IndexError:
            messagebox.showwarning("Aviso", "Selecciona una tarea")

    def btn_eliminar(self):
        try:
            indice = self.listbox_tareas.curselection()[0]
            self.servicio.eliminar_tarea(indice)
            self.listbox_tareas.delete(indice)
        except IndexError:
            messagebox.showwarning("Aviso", "Selecciona una tarea para borrar")