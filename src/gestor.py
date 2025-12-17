from tarea import Tarea

class GestorTareas:
    def __init__(self):
        self.tareas = []
    
    def agregar_tarea(self, tarea):
        if isinstance(tarea, Tarea):
            self.tareas.append(tarea)
