from service.cinema_service import CinemaService


class CinemaController:

    def __init__(self, view):
        self.service = CinemaService()
        self.view = view

    def cadastrar(self):
        nome, cidade, estado, endereco, capacidade = self.view.obter_dados_cinema()
        try:
            cinema = self.service.cadastrar_cinema(nome, cidade, estado, endereco, capacidade)
            self.view.mostrar_mensagem(f"Cinema cadastrado com sucesso! ID: {cinema.id}")
        except ValueError as e:
            self.view.mostrar_mensagem(f"Erro: {e}")

    def listar(self):
        cinemas = self.service.listar_cinemas()
        self.view.mostrar_cinemas(cinemas)
