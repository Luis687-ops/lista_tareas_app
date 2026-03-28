import tkinter as tk
from tkinter import ttk

class AppTkinter:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Lista de Tareas")

        # Entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        # Evento ENTER
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # Botones
        frame_btn = tk.Frame(root)
        frame_btn.pack()

        tk.Button(frame_btn, text="Añadir Tarea", command=self.agregar_tarea).grid(row=0, column=0, padx=5)
        tk.Button(frame_btn, text="Marcar Completada", command=self.marcar_completada).grid(row=0, column=1, padx=5)
        tk.Button(frame_btn, text="Eliminar", command=self.eliminar_tarea).grid(row=0, column=2, padx=5)

        # Lista
        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=10)

        # Evento doble clic
        self.lista.bind("<Double-1>", self.marcar_completada_evento)

    def agregar_tarea(self):
        texto = self.entry.get()
        if texto:
            tarea = self.servicio.agregar_tarea(texto)
            self.lista.insert(tk.END, f"{tarea.id}. {tarea.descripcion}")
            self.entry.delete(0, tk.END)

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def obtener_id_seleccionado(self):
        seleccion = self.lista.curselection()
        if not seleccion:
            return None
        texto = self.lista.get(seleccion[0])
        return int(texto.split(".")[0])

    def marcar_completada(self):
        id_tarea = self.obtener_id_seleccionado()
        if id_tarea:
            self.servicio.completar_tarea(id_tarea)
            self.actualizar_lista()

    def marcar_completada_evento(self, event):
        self.marcar_completada()

    def eliminar_tarea(self):
        id_tarea = self.obtener_id_seleccionado()
        if id_tarea:
            self.servicio.eliminar_tarea(id_tarea)
            self.actualizar_lista()

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for tarea in self.servicio.obtener_tareas():
            texto = f"{tarea.id}. {tarea.descripcion}"
            if tarea.completada:
                texto += " [Hecho]"
            self.lista.insert(tk.END, texto)