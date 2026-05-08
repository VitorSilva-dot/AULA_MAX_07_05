class Filme:
    def __init__(self, titulo: str, duracao_minutos: int, genero: str, diretor: str, elenco: str, id: int = None):
        self.id = id
        self.titulo = titulo
        self.duracao_minutos = duracao_minutos
        self.genero = genero
        self.diretor = diretor
        self.elenco = elenco

    def __str__(self):
        return f"[{self.id}] {self.titulo} ({self.genero}, {self.duracao_minutos}min) – Dir: {self.diretor}"
