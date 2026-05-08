from service.filme_service import FilmeService


class FilmeController:

    def __init__(self, view):
        self.service = FilmeService()
        self.view = view

    def cadastrar(self):
        titulo, duracao, genero, diretor, elenco = self.view.obter_dados_filme()
        try:
            filme = self.service.cadastrar_filme(titulo, duracao, genero, diretor, elenco)
            self.view.mostrar_mensagem(f"Filme cadastrado com sucesso! ID: {filme.id}")
        except ValueError as e:
            self.view.mostrar_mensagem(f"Erro: {e}")

    def listar(self):
        filmes = self.service.listar_filmes()
        self.view.mostrar_filmes(filmes)

    def detalhar(self):
        filmes = self.service.listar_filmes()
        id = self.view.obter_id_filme(filmes)
        try:
            filme = self.service.buscar_filme(id)
            self.view.mostrar_detalhes_filme(filme)
        except ValueError as e:
            self.view.mostrar_mensagem(f"Erro: {e}")
