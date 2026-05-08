from model.filme import Filme
from repository.filme_repository import FilmeRepository


class FilmeService:

    def __init__(self):
        self.repository = FilmeRepository()

    def cadastrar_filme(self, titulo, duracao_minutos, genero, diretor, elenco):
        if duracao_minutos <= 0:
            raise ValueError("Duração deve ser maior que zero.")
        filme = Filme(titulo, duracao_minutos, genero, diretor, elenco)
        self.repository.salvar(filme)
        return filme

    def listar_filmes(self):
        return self.repository.listar()

    def buscar_filme(self, id):
        filme = self.repository.buscar_por_id(id)
        if not filme:
            raise ValueError(f"Filme com id {id} não encontrado.")
        return filme
