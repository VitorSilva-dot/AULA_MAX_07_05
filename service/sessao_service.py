from model.sessao import Sessao
from model.registro_publico import RegistroPublico
from repository.sessao_repository import SessaoRepository
from repository.cinema_repository import CinemaRepository
from repository.filme_repository import FilmeRepository
from repository.registro_publico_repository import RegistroPublicoRepository


class SessaoService:

    def __init__(self):
        self.repository = SessaoRepository()
        self.cinema_repository = CinemaRepository()
        self.filme_repository = FilmeRepository()
        self.registro_repository = RegistroPublicoRepository()

    def cadastrar_sessao(self, cinema_id, filme_id, data_hora, sala):
        cinema = self.cinema_repository.buscar_por_id(cinema_id)
        if not cinema:
            raise ValueError("Cinema não encontrado.")

        filme = self.filme_repository.buscar_por_id(filme_id)
        if not filme:
            raise ValueError("Filme não encontrado.")

        if self.repository.existe_conflito(cinema_id, sala, data_hora, filme.duracao_minutos):
            raise ValueError("Conflito de horário: já existe uma sessão nessa sala no mesmo período.")

        sessao = Sessao(cinema_id, filme_id, data_hora, sala)
        self.repository.salvar(sessao)
        return sessao

    def listar_sessoes(self):
        return self.repository.listar()

    def listar_por_cinema(self, cinema_id):
        return self.repository.listar_por_cinema(cinema_id)

    def buscar_sessao(self, id):
        sessao = self.repository.buscar_por_id(id)
        if not sessao:
            raise ValueError(f"Sessão com id {id} não encontrada.")
        return sessao

    def registrar_publico(self, sessao_id, data, publico):
        sessao = self.repository.buscar_por_id(sessao_id)
        if not sessao:
            raise ValueError("Sessão não encontrada.")

        cinema = self.cinema_repository.buscar_por_id(sessao.cinema_id)
        if publico > cinema.capacidade:
            raise ValueError(f"Público ({publico}) excede a capacidade do cinema ({cinema.capacidade}).")

        registro = RegistroPublico(sessao_id, data, publico)
        self.registro_repository.salvar(registro)
        return registro

    def total_por_sessao(self, sessao_id):
        return self.registro_repository.total_por_sessao(sessao_id)

    def total_por_filme(self, filme_id):
        return self.registro_repository.total_por_filme(filme_id)

    def total_por_cinema(self, cinema_id):
        return self.registro_repository.total_por_cinema(cinema_id)
