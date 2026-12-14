# DataOps AI — Intelligent Sprint Planner

Projeto de portfólio para o desafio DIO: agente de planejamento de sprints para **Engenharia de Dados, Business Intelligence e Data Analytics**. Inclui prompt estruturado de três passos, backlog de teste, motor determinístico de priorização, interface Streamlit, exportação de resultados e revisão opcional com a **OpenAI Responses API**.

> **Escopo:** projeto acadêmico com dados simulados. O motor respeita capacidade e dependências; não garante a combinação matematicamente ótima. A IA apenas sugere análises: não substitui nem altera automaticamente o plano calculado.

## Funcionalidades

- Importação e edição de backlog CSV com Streamlit.
- Classificação informada nos dados: tipo, prioridade, urgência, impacto e esforço.
- Priorização por regras explícitas; validações para dados incompletos, IDs duplicados e dependências circulares.
- Seleção da sprint sem ultrapassar a capacidade configurada.
- Três saídas: **Sprint priorizada**, **Fora desta sprint** e **Precisa de refinamento**.
- Exportação do plano em JSON e CSV; gráficos e indicadores.
- Revisão opcional do backlog via OpenAI API, com justificativas, perguntas de refinamento e sugestões **não aplicadas automaticamente**.

## Tecnologias

Python, Streamlit, Pandas, Plotly, OpenAI SDK, python-dotenv, unittest e GitHub Actions.

## Instalação no Windows / VS Code

Abra a pasta do projeto no VS Code. No terminal PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Acesse `http://localhost:8501`. **Não precisa de chave da OpenAI para utilizar o motor de planejamento.**

## Configuração opcional da OpenAI

1. Crie uma chave de API em https://platform.openai.com/api-keys. A API possui faturamento separado da assinatura ChatGPT.
2. Execute `Copy-Item .env.example .env` no PowerShell.
3. Abra o arquivo `.env` e configure:

```dotenv
OPENAI_API_KEY=COLE_SUA_CHAVE_NOVA_AQUI
OPENAI_MODEL=gpt-4.1-mini
```

4. No dashboard, clique em **Analisar backlog com OpenAI**. O modelo usado pode ser alterado para outro disponível em sua conta.

**Segurança:** nunca faça commit de `.env`, tokens de API, bases confidenciais ou credenciais. A `.gitignore` protege o arquivo local. Uma chave potencialmente exposta deve ser revogada e substituída. O backlog é enviado à API somente quando o usuário solicita a análise. A chamada usa `store=False`.

## Estrutura do projeto

```text
.
├── app.py                 # Interface Streamlit
├── ai.py                  # Integração OpenAI Responses API
├── engine.py              # Motor determinístico de priorização
├── backlog.csv            # Base de teste simulada
├── prompt-final.md        # Prompt da entrega DIO (passos 1, 2 e 3)
├── resultado.json         # Resultado reproduzível do motor
├── validacao.md           # Conferências, limites e conclusões
├── testes.txt             # Evidências locais de testes
├── requirements.txt
├── .env.example           # Modelo seguro, sem credenciais
├── .gitignore
├── tests/
│   ├── test_ai.py
│   └── test_engine.py
└── .github/workflows/tests.yml  # Testes automatizados no GitHub
```

## Critérios de priorização

O agente ordena os itens elegíveis por: **prioridade (1–5)**, **impacto**, **urgência**, **menor esforço** e **ID**. Só seleciona um item quando suas dependências estão dentro da sprint. Um item grande que não cabe é excluído, e os demais continuam sendo avaliados. Itens sem estimativa ou com dados essenciais inválidos vão para refinamento.

## Execução e resultados da base demonstrativa

Backlog de 10 itens, sprint de 14 dias e capacidade de **30 pontos**. Resultado do motor: **29 pontos selecionados, 1 restante**, com seis atividades selecionadas. Item `08` exige estimativa. O item grande `07` não cabe na capacidade remanescente. Dados e classificações são simulados.

| Ordem | ID | Atividade | Pontos |
|---:|---|---|---:|
| 1 | 02 | Eliminar duplicados | 5 |
| 2 | 01 | Corrigir pipeline ETL | 8 |
| 3 | 10 | Alertas de falhas | 3 |
| 4 | 03 | Validar qualidade | 5 |
| 5 | 06 | Otimizar SQL | 3 |
| 6 | 04 | Automatizar Power BI | 5 |

Para detalhes e limitações, consulte [validacao.md](validacao.md).

## Testes

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Há testes do motor de prioridade, capacidade, dependências, refinamento e da integração OpenAI com um cliente **simulado** (sem custo de API). **Os testes não equivalem a uma chamada real à OpenAI** nem à validação visual do Streamlit.

## Entrega do desafio DIO

O arquivo [**prompt-final.md**](prompt-final.md) reúne as etapas pedidas:

1. **Papel, entrada e saída:** contexto do time Data & Analytics, capacidade e entrega.
2. **Critérios e limites:** categorias, desempates, formato de saída e refinamento.
3. **Teste e refinamento:** backlog difícil com 10 itens, incluindo ausência de estimativa, dependências e tarefa grande.

[Backlog](backlog.csv) · [Resultado](resultado.json) · [Validação](validacao.md) · [Evidências](testes.txt)

## Publicação no GitHub

Depois de criar um repositório **público e vazio** com o nome `dataops-ai` no GitHub, use na pasta do projeto:

```powershell
git init
git add .
git commit -m "feat: DataOps AI com Streamlit e OpenAI"
git branch -M main
git remote add origin https://github.com/roxotec/dataops-ai.git
git push -u origin main
```

Confirme que o arquivo `.env` **não** aparece em `git status` nem nos commits. O link de entrega DIO será `https://github.com/roxotec/dataops-ai/blob/main/prompt-final.md`, **somente após a publicação efetiva**.

## Avisos

- Dados simulados para aprendizado e portfólio; sem dados sensíveis reais.
- A revisão de IA requer chave válida, permissão ao modelo, saldo e conexão.
- A classificação é recebida como entrada e pode receber sugestões da IA, mas não é inferida automaticamente pelo motor.
- A implementação não substitui planejamento humano nem otimização matemática.
