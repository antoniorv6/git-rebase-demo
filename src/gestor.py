from tarea import Tarea

class GestorTareas:
    def __init__(self):
        self.tareas = []
    
    def agregar_tarea(self, tarea):
        if isinstance(tarea, Tarea):
            self.tareas.append(tarea)
    
    def listar_tareas(self):
        return self.tareas
