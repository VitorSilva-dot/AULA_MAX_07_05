# Requisitos e Regras de Negócio – Rede de Cinemas

## Requisitos Funcionais

| ID   | Requisito |
|------|-----------|
| RF01 | O sistema deve permitir o cadastro de cinemas com nome, endereço completo, cidade, estado e capacidade. |
| RF02 | O sistema deve permitir o cadastro de filmes com título, duração, gênero, diretor e elenco. |
| RF03 | O sistema deve permitir o cadastro de sessões, associando um filme a um cinema com data, hora e sala. |
| RF04 | O sistema deve permitir o registro diário do público de cada sessão. |
| RF05 | O sistema deve exibir o total de público por sessão. |
| RF06 | O sistema deve exibir o total de público por filme (somando todas as sessões). |
| RF07 | O sistema deve exibir o total de público por cinema (somando todas as sessões do cinema). |
| RF08 | O sistema deve listar os filmes em cartaz em um determinado cinema. |
| RF09 | O sistema deve permitir consultar informações de elenco, diretor e gênero de um filme. |

## Regras de Negócio

| ID   | Regra |
|------|-------|
| RN01 | Toda sessão deve estar associada a um cinema e a um filme previamente cadastrados. |
| RN02 | O intervalo mínimo entre o término de uma sessão e o início da próxima, na mesma sala, é de 15 minutos. |
| RN03 | O público registrado em uma sessão não pode exceder a capacidade do cinema. |
| RN04 | Não é permitido cadastrar duas sessões no mesmo horário, na mesma sala do mesmo cinema. |
| RN05 | A duração de uma sessão é determinada pela duração do filme associado. |
| RN06 | Um filme pode ser exibido em múltiplos cinemas simultaneamente. |
| RN07 | Um cinema pode exibir múltiplos filmes em cartaz ao mesmo tempo (em salas diferentes). |
