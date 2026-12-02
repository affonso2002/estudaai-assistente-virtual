# 🎓 EstudaAí — Assistente Virtual de Estudos com IA

> Protótipo de assistente virtual que ajuda estudantes a organizar a rotina, conhecer estratégias de aprendizagem, revisar conteúdos e se preparar para avaliações. As respostas são apoiadas por uma base de conhecimento e incluem fontes; quando não há informação suficiente, o agente admite a limitação.

## Sobre o projeto

O EstudaAí foi desenvolvido como projeto prático para o Lab **“Construa Seu Assistente Virtual com Inteligência Artificial”**, da DIO. O tema escolhido foi apoio aos estudos, em vez do exemplo financeiro apresentado nos repositórios de referência.

O protótipo combina duas camadas:

1. **Recuperação de conhecimento (RAG simplificado):** procura conteúdos relevantes em `data/base_conhecimento.json` e constrói uma resposta com base nesses trechos.
2. **Geração opcional com IA local:** se o Ollama estiver instalado, ativo e habilitado na interface, um modelo local recebe somente os trechos recuperados e redige a resposta. Sem Ollama, o sistema continua funcional no modo fundamentado por regras.

Essa escolha permite demonstrar o fluxo mesmo em um computador sem chave de API ou serviço externo. O modo sem LLM não é apresentado como geração por modelo: a interface identifica claramente qual modo produziu cada resposta.

## Funcionalidades

- Chat interativo em português, com Streamlit.
- Base de conhecimento própria em JSON, com conteúdos de aprendizagem e referências.
- Recuperação dos documentos mais relacionados à pergunta.
- Respostas com passos práticos, ressalvas e links das fontes consultadas.
- Resposta de segurança quando a pergunta está fora do escopo ou não encontra apoio na base.
- Integração opcional com Ollama local, sem envio de dados para uma API externa.
- Histórico da conversa durante a sessão e opção para limpar o chat.
- Testes automatizados para verificar os principais cenários de recuperação e fallback.

## Estrutura do repositório

```text
estudaai-assistente-virtual/
├── README.md
├── ENTREGA_DIO.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── data/
│   ├── base_conhecimento.json
│   └── casos_teste.json
├── docs/
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
├── src/
│   ├── __init__.py
│   ├── app.py
│   └── assistant.py
├── tests/
│   └── test_assistant.py
└── assets/
    └── arquitetura.mmd
```

## Como executar

### 1. Pré-requisitos

- Python 3.10 ou superior.
- Internet apenas para instalar as dependências. Depois disso, o modo sem Ollama pode funcionar localmente.

### 2. Baixar o projeto e entrar na pasta

```bash
git clone https://github.com/SEU-USUARIO/estudaai-assistente-virtual.git
cd estudaai-assistente-virtual
```

> Antes de publicar, substitua `SEU-USUARIO` pelo seu usuário do GitHub. Se você baixou o ZIP, extraia-o e abra a pasta do projeto no terminal.

### 3. Criar um ambiente virtual (recomendado)

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Iniciar a aplicação

Na raiz do projeto, execute:

```bash
streamlit run src/app.py
```

O Streamlit abrirá a aplicação no navegador. Se isso não acontecer automaticamente, acesse o endereço local exibido no terminal (normalmente `http://localhost:8501`).

## Ativar a IA generativa local (opcional)

O aplicativo não exige Ollama. Para habilitar a geração local:

1. Instale o [Ollama](https://ollama.com/).
2. No terminal, baixe um modelo compatível, por exemplo:

   ```bash
   ollama pull qwen2.5:3b
   ```

3. Inicie o serviço Ollama, caso ainda não esteja ativo:

   ```bash
   ollama serve
   ```

4. Atualize a aplicação no navegador. Na barra lateral, confirme o endereço `http://localhost:11434`, selecione um modelo instalado e marque **“Usar IA generativa local quando disponível”**.

Se o modelo estiver indisponível ou ocorrer um erro de comunicação, a aplicação recorre automaticamente à resposta baseada na base de conhecimento. O nome do modelo pode ser alterado na interface para outro modelo que você tenha instalado.

## Executar os testes

Na raiz do projeto:

```bash
python -m unittest discover -s tests -v
```

Os testes verificam a recuperação de conteúdos conhecidos, o tratamento de perguntas sem correspondência e a presença de fontes nas respostas fundamentadas. Eles não substituem uma avaliação humana da clareza ou da utilidade das respostas do modelo.

## Os seis passos do desafio

| Etapa solicitada | Onde está no projeto |
|---|---|
| 1. Documentação do agente | `docs/01-documentacao-agente.md` |
| 2. Base de conhecimento | `data/base_conhecimento.json` e `docs/02-base-conhecimento.md` |
| 3. Prompts | `docs/03-prompts.md` e `src/assistant.py` |
| 4. Aplicação funcional | `src/app.py` e `src/assistant.py` |
| 5. Avaliação e métricas | `docs/04-metricas.md` e `tests/` |
| 6. Pitch | `docs/05-pitch.md` |

## Limitações conhecidas

- A base inicial é pequena e cobre métodos gerais de estudo; não contém o conteúdo programático de todas as disciplinas.
- A recuperação é lexical e simples, não é um mecanismo vetorial ou um sistema RAG avançado.
- O modo com Ollama depende de um modelo instalado localmente e da capacidade do computador.
- O modo sem LLM usa respostas estruturadas por regras; não possui compreensão generativa aberta.
- As orientações são gerais, sem promessa de desempenho ou substituição do professor.

## Melhorias futuras

- Permitir inserir materiais próprios e indexá-los com validação de fontes.
- Adicionar busca semântica com embeddings e um banco vetorial.
- Criar avaliações humanas com mais participantes e registrar notas de utilidade, clareza e confiança.
- Incluir plano de estudo configurável por disciplina, prazo e disponibilidade.
- Exibir métricas de latência e taxa de fallback em um painel.

## Referências principais

- Roediger, H. L.; Karpicke, J. D. (2006). *Test-enhanced learning: Taking memory tests improves long-term retention*. https://doi.org/10.1111/j.1467-9280.2006.01693.x
- Cepeda, N. J. et al. (2006). *Distributed practice in verbal recall tasks: A review and quantitative synthesis*. https://doi.org/10.1037/0033-2909.132.3.354
- Dunlosky, J. et al. (2013). *Improving Students’ Learning With Effective Learning Techniques*. https://doi.org/10.1177/1529100612453266
- Gollwitzer, P. M. (1999). *Implementation intentions: Strong effects of simple plans*. https://doi.org/10.1037/0003-066X.54.7.493
- [Ollama](https://ollama.com/) e [Streamlit](https://streamlit.io/), ferramentas utilizadas no protótipo.

---

Projeto acadêmico/educacional desenvolvido para fins de aprendizado.
