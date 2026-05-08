class AppView:

    def mostrar_menu(self):
        print("\n========= Sistema de Rede de Cinemas =========")
        print("1. Cadastrar Cinema")
        print("2. Listar Cinemas")
        print("3. Cadastrar Filme")
        print("4. Listar Filmes")
        print("5. Consultar Detalhes do Filme")
        print("6. Cadastrar Sessão")
        print("7. Listar Sessões")
        print("8. Registrar Público da Sessão")
        print("9. Consultar Total de Público")
        print("10. Filmes em Cartaz por Cinema")
        print("0. Sair")
        print("==============================================")

    def mostrar_mensagem(self, mensagem):
        print(mensagem)

    # --- Cinema ---

    def obter_dados_cinema(self):
        print("\n-- Cadastrar Cinema --")
        nome = input("Nome: ").strip()
        cidade = input("Cidade: ").strip()
        estado = input("Estado (UF): ").strip()
        endereco = input("Endereço: ").strip()
        capacidade = int(input("Capacidade: ").strip())
        return nome, cidade, estado, endereco, capacidade

    def mostrar_cinemas(self, cinemas):
        print("\n=== Cinemas ===")
        if not cinemas:
            print("Nenhum cinema cadastrado.")
        for c in cinemas:
            print(c)
        print("===============")

    def obter_id_cinema(self, cinemas):
        self.mostrar_cinemas(cinemas)
        return int(input("ID do cinema: ").strip())

    # --- Filme ---

    def obter_dados_filme(self):
        print("\n-- Cadastrar Filme --")
        titulo = input("Título: ").strip()
        duracao = int(input("Duração (minutos): ").strip())
        genero = input("Gênero: ").strip()
        diretor = input("Diretor: ").strip()
        elenco = input("Elenco (nomes separados por vírgula): ").strip()
        return titulo, duracao, genero, diretor, elenco

    def mostrar_filmes(self, filmes):
        print("\n=== Filmes ===")
        if not filmes:
            print("Nenhum filme cadastrado.")
        for f in filmes:
            print(f)
        print("==============")

    def mostrar_detalhes_filme(self, filme):
        print(f"\nTítulo   : {filme.titulo}")
        print(f"Gênero   : {filme.genero}")
        print(f"Duração  : {filme.duracao_minutos} min")
        print(f"Diretor  : {filme.diretor}")
        print(f"Elenco   : {filme.elenco}")

    def obter_id_filme(self, filmes):
        self.mostrar_filmes(filmes)
        return int(input("ID do filme: ").strip())

    def mostrar_filmes_em_cartaz(self, filmes):
        print("\n=== Filmes em Cartaz ===")
        if not filmes:
            print("Nenhum filme em cartaz.")
        for f in filmes:
            print(f)
        print("========================")

    # --- Sessão ---

    def obter_dados_sessao(self, cinemas, filmes):
        print("\n-- Cadastrar Sessão --")
        cinema_id = self.obter_id_cinema(cinemas)
        filme_id = self.obter_id_filme(filmes)
        data_hora = input("Data e hora (AAAA-MM-DD HH:MM): ").strip()
        sala = input("Sala: ").strip()
        return cinema_id, filme_id, data_hora, sala

    def mostrar_sessoes(self, sessoes):
        print("\n=== Sessões ===")
        if not sessoes:
            print("Nenhuma sessão cadastrada.")
        for s in sessoes:
            print(s)
        print("===============")

    def obter_id_sessao(self, sessoes):
        self.mostrar_sessoes(sessoes)
        return int(input("ID da sessão: ").strip())

    # --- Público ---

    def obter_dados_registro_publico(self, sessoes):
        print("\n-- Registrar Público da Sessão --")
        sessao_id = self.obter_id_sessao(sessoes)
        data = input("Data do registro (AAAA-MM-DD): ").strip()
        publico = int(input("Número de espectadores: ").strip())
        return sessao_id, data, publico

    def obter_tipo_consulta_publico(self):
        print("\n-- Consultar Total de Público --")
        print("1. Por sessão")
        print("2. Por filme")
        print("3. Por cinema")
        return input("Escolha: ").strip()

    def mostrar_total_publico(self, total, contexto):
        print(f"\nTotal de público ({contexto}): {total} espectadores")
