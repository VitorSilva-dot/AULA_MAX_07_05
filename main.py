from db.database import init_db
from view.app_view import AppView
from controller.cinema_controller import CinemaController
from controller.filme_controller import FilmeController
from controller.sessao_controller import SessaoController


def main():
    init_db()

    view = AppView()
    cinema_ctrl = CinemaController(view)
    filme_ctrl = FilmeController(view)
    sessao_ctrl = SessaoController(view)

    opcoes = {
        "1": cinema_ctrl.cadastrar,
        "2": cinema_ctrl.listar,
        "3": filme_ctrl.cadastrar,
        "4": filme_ctrl.listar,
        "5": filme_ctrl.detalhar,
        "6": sessao_ctrl.cadastrar,
        "7": sessao_ctrl.listar,
        "8": sessao_ctrl.registrar_publico,
        "9": sessao_ctrl.consultar_publico,
        "10": sessao_ctrl.filmes_em_cartaz,
    }

    while True:
        view.mostrar_menu()
        opcao = input("Opção: ").strip()

        if opcao == "0":
            view.mostrar_mensagem("Encerrando o sistema. Até logo!")
            break

        acao = opcoes.get(opcao)
        if acao:
            acao()
        else:
            view.mostrar_mensagem("Opção inválida.")


if __name__ == "__main__":
    main()
