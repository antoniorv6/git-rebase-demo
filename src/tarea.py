class Tarea:
    def __init__(self, titulo, descripcion):
        self.titulo = titulo
        self.descripcion = descripcion
        self.completada = False
    
    def marcar_completada(self):
        """Marca la tarea como completada."""
        self.completada = True
    
    def mostrar_info(self):
        """Retorna una representación en string de la tarea."""
        estado = "✓" if self.completada else "✗"
        return f"{estado} {self.titulo}: {self.descripcion}"

# TODO: remove this
print('Debug: testing constructor')
t = Tarea('test', 'test')
