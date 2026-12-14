# Validação técnica — DataOps AI com OpenAI

**Cenário simulado:** sprint de 14 dias, capacidade 30 pontos, backlog de 10 itens.

## Resultado reproduzível

- Itens selecionados (em ordem): `02`, `01`, `10`, `03`, `06`, `04`.
- Capacidade utilizada: **29 pontos**; restante: **1 ponto**.
- Fora desta sprint: `07`, `05`, `09` (capacidade insuficiente).
- Precisa de refinamento: `08` (estimativa ausente).
- O item `10` vem após `01`; o item `03` vem após `02`; o item `04` vem após `01`.
- A tarefa grande `07` (28 pontos) é avaliada, mas não impede selecionar outros itens.

## Evidência de testes

O comando `python -m unittest discover -s tests -v` executa **9 testes**: capacidade, dependências, estimativa ausente, partição de itens, tarefa grande, dependência circular, capacidade zero, requisição OpenAI simulada e resposta vazia. O resultado da execução está em `testes.txt`.

## Limitações e próximos testes

- Os testes da integração OpenAI usam um mock; **não houve chamada real à API**.
- A interface visual do Streamlit **não foi testada em navegador** nesta verificação.
- O motor escolhe itens por uma regra gulosa, não garante otimização global.
- Classificações, estimativas e métricas da base são simuladas e demandam validação pela equipe.
- Próxima validação recomendada: usar uma chave OpenAI válida em ambiente local e comparar a revisão em texto com `resultado.json`.
- A aplicação utiliza o modelo padrão `gpt-4.1-mini`; é configurável por `.env` e pela interface.
- Nenhuma chave ou credencial deve ser publicada.
