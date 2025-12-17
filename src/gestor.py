from tarea import Tarea

class GestorTareas:
    """Gestor para administrar múltiples tareas."""
    
    def __init__(self):
        self.tareas = []
    
    def agregar_tarea(self, tarea):
        """Agrega una tarea a la lista."""
        if isinstance(tarea, Tarea):
            self.tareas.append(tarea)
    
    def listar_tareas(self):
        """Retorna la lista de todas las tareas."""
        return self.tareas
    
    def buscar_por_titulo(self, titulo):
        for tarea in self.tareas:
            if tarea.titulo == titulo:
                return tarea
        return None
