# Entrega do Lab DIO — EstudaAí

Desenvolvi o **EstudaAí — Assistente Virtual de Estudos com IA**, um protótipo de assistente educativo voltado a apoiar estudantes com métodos de aprendizagem, revisão, foco, planejamento da rotina e preparação para provas.

O projeto foi organizado para contemplar as seis etapas propostas no desafio:

1. **Documentação:** definição do problema, público-alvo, persona, escopo, arquitetura e estratégias de segurança em `docs/01-documentacao-agente.md`.
2. **Base de conhecimento:** criação de uma base própria em JSON, com oito conteúdos, orientações práticas, ressalvas e referências, descrita em `docs/02-base-conhecimento.md`.
3. **Prompts:** elaboração de um system prompt com regras de fundamentação, escopo, linguagem e tratamento de perguntas sem resposta em `docs/03-prompts.md`.
4. **Aplicação funcional:** desenvolvimento de uma interface de conversa com Streamlit, recuperação de informações na base local e integração opcional com Ollama em `src/`.
5. **Avaliação e métricas:** criação de testes automatizados e cenários de avaliação para observar recuperação, segurança, fundamentação e clareza em `docs/04-metricas.md` e `tests/`.
6. **Pitch:** preparação de um roteiro de apresentação de aproximadamente três minutos em `docs/05-pitch.md`.

Um dos cuidados do projeto foi evitar respostas inventadas. Quando não encontra informação suficiente, o EstudaAí comunica a limitação. O modelo generativo local é opcional: sem Ollama, a aplicação continua demonstrando o fluxo por meio de respostas estruturadas com base no conteúdo recuperado.

**Tecnologias:** Python, Streamlit, JSON, Requests e Ollama (opcional).

**Como executar:** instalar as dependências com `pip install -r requirements.txt` e iniciar com `streamlit run src/app.py`.

O repositório contém o código-fonte, a base de conhecimento, a documentação, os testes e o roteiro de pitch. O vídeo de apresentação será adicionado após a gravação.
