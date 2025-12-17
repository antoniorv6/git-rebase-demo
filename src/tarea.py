class Tarea:
    def __init__(self, titulo, descripcion):
        self.titulo = titulo
        self.descripcion = descripcion
        self.completada = False

# TODO: remove this
print('Debug: testing constructor')
t = Tarea('test', 'test')
