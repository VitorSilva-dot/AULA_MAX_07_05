# Sistema de Gestão – Rede de Cinemas

Sistema de informação para gerenciamento de uma rede de cinemas, desenvolvido como atividade prática da disciplina de Engenharia de Software.

## Tecnologias

- Python 3.x
- SQLite (via módulo `sqlite3`)
- Arquitetura MVC + Service + Repository

## Estrutura do Projeto

```
rede-cinemas/
├── docs/ # Documentação e diagramas UML
│   ├── 1-requisitos.md
│   ├── 2-casos-de-uso.puml
│   ├── 3-diagrama-classes.puml
│   ├── 4-diagramas-atividade.puml
│   └── 5-diagramas-sequencia.puml
├── db/
│   └── database.py # Conexao e inicializacao do banco
├── model/ # Entidades do dominio
│   ├── cinema.py
│   ├── filme.py
│   ├── sessao.py
│   └── registro_publico.py
├── repository/ # Acesso a dados (SQLite)
│   ├── cinema_repository.py
│   ├── filme_repository.py
│   ├── sessao_repository.py
│   └── registro_publico_repository.py
├── service/ # Regras de negocio
│   ├── cinema_service.py
│   ├── filme_service.py
│   └── sessao_service.py
├── controller/ # Orquestracao das acoes
│   ├── cinema_controller.py
│   ├── filme_controller.py
│   └── sessao_controller.py
├── view/
│   └── app_view.py # Interface de usuario (menu CLI)
└── main.py # Ponto de entrada
```

## Como executar

```bash
python main.py
```

## Diagramas UML

Os arquivos `.puml` podem ser visualizados em:
- [PlantUML Online](https://www.plantuml.com/plantuml/uml/)
- Plugin PlantUML no VS Code
