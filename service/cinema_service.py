from model.cinema import Cinema
from repository.cinema_repository import CinemaRepository


class CinemaService:

    def __init__(self):
        self.repository = CinemaRepository()

    def cadastrar_cinema(self, nome, cidade, estado, endereco, capacidade):
        if capacidade <= 0:
            raise ValueError("Capacidade deve ser maior que zero.")
        cinema = Cinema(nome, cidade, estado, endereco, capacidade)
        self.repository.salvar(cinema)
        return cinema

    def listar_cinemas(self):
        return self.repository.listar()

    def buscar_cinema(self, id):
        cinema = self.repository.buscar_por_id(id)
        if not cinema:
            raise ValueError(f"Cinema com id {id} não encontrado.")
        return cinema
