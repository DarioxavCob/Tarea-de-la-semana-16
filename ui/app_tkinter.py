import tkinter as tk
from tkinter import messagebox, font
from servicios.tarea_servicio import TareaServicio

class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas Pro - Dario Cobos")
        self.root.geometry("480x580")
        self.root.configure(bg="#2c3e50")
        
        self.servicio = TareaServicio()
        
        # Fuentes
        self.fuente_titulo = font.Font(family="Helvetica", size=14, weight="bold")
        self.fuente_texto = font.Font(family="Helvetica", size=10)

        self.setup_ui()

        # --- MANEJO DE EVENTOS (Modificados para evitar conflictos) ---
        
        # 1. Enter: Sigue funcionando para añadir (solo dentro del Entry)
        self.entry_tarea.bind("<Return>", lambda event: self.btn_añadir())
        
        # 2. Control + C: Marcar como completada
        self.root.bind_all("<Control-c>", lambda event: self.btn_completar())
        self.root.bind_all("<Control-C>", lambda event: self.btn_completar())
        
        # 3. Control + D o Tecla Suprimir (Delete): Eliminar
        self.root.bind_all("<Control-d>", lambda event: self.btn_eliminar())
        self.root.bind_all("<Control-D>", lambda event: self.btn_eliminar())
        self.root.bind_all("<Delete>", lambda event: self.btn_eliminar())
        
        # 4. Escape: Cerrar aplicación
        self.root.bind_all("<Escape>", lambda event: self.root.destroy())

    def setup_ui(self):
        main_frame = tk.Frame(self.root, bg="#2c3e50")
        main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        tk.Label(main_frame, text="PANEL DE CONTROL DE TAREAS", fg="#ecf0f1", bg="#2c3e50", 
                 font=self.fuente_titulo).pack(pady=(0, 15))

        # Entrada de texto
        self.entry_tarea = tk.Entry(main_frame, font=self.fuente_texto, bd=0, highlightthickness=2)
        self.entry_tarea.config(highlightbackground="#34495e", highlightcolor="#3498db")
        self.entry_tarea.pack(pady=5, padx=10, fill="x", ipady=5)
        self.entry_tarea.focus_set()

        # Contenedor de Botones
        button_frame = tk.Frame(main_frame, bg="#2c3e50")
        button_frame.pack(pady=15)

        btn_style = {"font": ("Helvetica", 8, "bold"), "fg": "white", "bd": 0, "cursor": "hand2", "width": 18}

        # Botones con indicación de nuevo atajo
        tk.Button(button_frame, text="AÑADIR (Enter)", bg="#27ae60", 
                  command=self.btn_añadir, **btn_style).grid(row=0, column=0, padx=5, pady=5)

        tk.Button(button_frame, text="HECHO (Ctrl + C)", bg="#2980b9", 
                  command=self.btn_completar, **btn_style).grid(row=0, column=1, padx=5, pady=5)

        tk.Button(button_frame, text="BORRAR (Ctrl + D / Del)", bg="#c0392b", 
                  command=self.btn_eliminar, **btn_style).grid(row=1, column=0, columnspan=2, sticky="we", padx=5, pady=5)

        # Lista de tareas
        list_frame = tk.Frame(main_frame)
        list_frame.pack(pady=10, fill="both", expand=True)

        self.listbox_tareas = tk.Listbox(list_frame, font=self.fuente_texto, bg="#ecf0f1", 
                                         fg="#2c3e50", selectbackground="#3498db", bd=0)
        self.listbox_tareas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        self.listbox_tareas.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.listbox_tareas.yview)

        # Pie de página con instrucciones
        info = "Atajos: Ctrl+C (Completar) | Ctrl+D (Eliminar) | ESC (Salir)"
        tk.Label(self.root, text=info, fg="#bdc3c7", bg="#2c3e50", font=("Helvetica", 7)).pack(side="bottom", pady=10)

    def btn_añadir(self):
        desc = self.entry_tarea.get()
        tarea = self.servicio.agregar_tarea(desc)
        if tarea:
            self.listbox_tareas.insert(tk.END, f" • {tarea.descripcion}")
            self.entry_tarea.delete(0, tk.END)
        else:
            messagebox.showwarning("Aviso", "Escribe una descripción.")

    def btn_completar(self):
        try:
            indice = self.listbox_tareas.curselection()[0]
            self.servicio.marcar_completada(indice)
            texto = self.listbox_tareas.get(indice)
            if "✔" not in texto:
                self.listbox_tareas.delete(indice)
                self.listbox_tareas.insert(indice, f"{texto} ✔")
                self.listbox_tareas.itemconfig(indice, fg="#bdc3c7")
        except IndexError:
            pass # Silencioso para no interrumpir el flujo con teclados

    def btn_eliminar(self):
        try:
            indice = self.listbox_tareas.curselection()[0]
            self.servicio.eliminar_tarea(indice)
            self.listbox_tareas.delete(indice)
        except IndexError:
            pass