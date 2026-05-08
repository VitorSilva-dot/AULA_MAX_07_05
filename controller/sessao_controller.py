from service.sessao_service import SessaoService
from service.cinema_service import CinemaService
from service.filme_service import FilmeService


class SessaoController:

    def __init__(self, view):
        self.service = SessaoService()
        self.cinema_service = CinemaService()
        self.filme_service = FilmeService()
        self.view = view

    def cadastrar(self):
        cinemas = self.cinema_service.listar_cinemas()
        filmes = self.filme_service.listar_filmes()
        cinema_id, filme_id, data_hora, sala = self.view.obter_dados_sessao(cinemas, filmes)
        try:
            sessao = self.service.cadastrar_sessao(cinema_id, filme_id, data_hora, sala)
            self.view.mostrar_mensagem(f"Sessão cadastrada com sucesso! ID: {sessao.id}")
        except ValueError as e:
            self.view.mostrar_mensagem(f"Erro: {e}")

    def listar(self):
        sessoes = self.service.listar_sessoes()
        self.view.mostrar_sessoes(sessoes)

    def registrar_publico(self):
        sessoes = self.service.listar_sessoes()
        sessao_id, data, publico = self.view.obter_dados_registro_publico(sessoes)
        try:
            registro = self.service.registrar_publico(sessao_id, data, publico)
            self.view.mostrar_mensagem(f"Público registrado com sucesso! ID do registro: {registro.id}")
        except ValueError as e:
            self.view.mostrar_mensagem(f"Erro: {e}")

    def consultar_publico(self):
        opcao = self.view.obter_tipo_consulta_publico()
        try:
            if opcao == "1":
                sessoes = self.service.listar_sessoes()
                sessao_id = self.view.obter_id_sessao(sessoes)
                total = self.service.total_por_sessao(sessao_id)
                self.view.mostrar_total_publico(total, f"sessão {sessao_id}")
            elif opcao == "2":
                filmes = self.filme_service.listar_filmes()
                filme_id = self.view.obter_id_filme(filmes)
                total = self.service.total_por_filme(filme_id)
                self.view.mostrar_total_publico(total, f"filme {filme_id}")
            elif opcao == "3":
                cinemas = self.cinema_service.listar_cinemas()
                cinema_id = self.view.obter_id_cinema(cinemas)
                total = self.service.total_por_cinema(cinema_id)
                self.view.mostrar_total_publico(total, f"cinema {cinema_id}")
            else:
                self.view.mostrar_mensagem("Opção inválida.")
        except ValueError as e:
            self.view.mostrar_mensagem(f"Erro: {e}")

    def filmes_em_cartaz(self):
        cinemas = self.cinema_service.listar_cinemas()
        cinema_id = self.view.obter_id_cinema(cinemas)
        try:
            sessoes = self.service.listar_por_cinema(cinema_id)
            filmes_ids = {s.filme_id for s in sessoes}
            filmes = [self.filme_service.buscar_filme(fid) for fid in filmes_ids]
            self.view.mostrar_filmes_em_cartaz(filmes)
        except ValueError as e:
            self.view.mostrar_mensagem(f"Erro: {e}")
