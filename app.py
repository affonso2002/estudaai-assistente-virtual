"""Interface web do EstudaAí, construída com Streamlit."""

from __future__ import annotations

import streamlit as st

from assistant import answer_question, load_knowledge_base, ollama_status

st.set_page_config(
    page_title="EstudaAí | Assistente Virtual de Estudos",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .stApp { background: linear-gradient(180deg, #f6f8fc 0%, #ffffff 42%); }
      .main .block-container { max-width: 1050px; padding-top: 2rem; padding-bottom: 3rem; }
      .hero { padding: 1.4rem 1.6rem; border: 1px solid #e4eaf4; border-radius: 20px;
              background: #ffffff; box-shadow: 0 8px 28px rgba(27, 45, 80, .05); }
      .hero small { color: #53627a; letter-spacing: .08em; text-transform: uppercase; font-weight: 700; }
      .hero h1 { margin: .35rem 0; color: #15233b; font-size: 2.4rem; }
      .hero p { color: #526178; margin-bottom: 0; font-size: 1.05rem; }
      .hint { color: #63718a; font-size: .9rem; }
      div[data-testid="stChatMessage"] { border: 1px solid #edf0f6; border-radius: 16px; padding: .35rem .7rem; }
      section[data-testid="stSidebar"] { background: #f1f4fa; }
    </style>
    """,
    unsafe_allow_html=True,
)

try:
    knowledge_base = load_knowledge_base()
except (OSError, ValueError) as error:
    st.error(f"Não foi possível carregar a base de conhecimento: {error}")
    st.stop()

with st.sidebar:
    st.title("🎓 EstudaAí")
    st.caption("Seu apoio para estudar com mais intenção.")
    st.divider()

    st.subheader("Modo de funcionamento")
    ollama_host = st.text_input("Endereço do Ollama", value="http://localhost:11434")
    service_online, installed_models = ollama_status(ollama_host)
    if service_online:
        st.success("Ollama conectado")
        model_options = installed_models or ["qwen2.5:3b"]
        if not installed_models:
            st.warning("O serviço está ativo, mas nenhum modelo foi encontrado. Instale um modelo antes de habilitar a geração.")
        default_index = next((i for i, name in enumerate(model_options) if name.startswith("qwen2.5:3b")), 0)
        model_name = st.selectbox("Modelo local", model_options, index=default_index)
    else:
        st.info("Ollama não detectado. O modo baseado na base de conhecimento continua disponível.")
        model_name = st.text_input("Nome do modelo (opcional)", value="qwen2.5:3b")

    use_ollama = st.checkbox("Usar IA generativa local quando disponível", value=service_online and bool(installed_models))
    if use_ollama and not service_online:
        st.caption("Sem conexão com Ollama, o aplicativo responderá pelo modo de base de conhecimento.")

    st.divider()
    st.subheader("O que posso ajudar?")
    st.markdown(
        "- Métodos de estudo e memorização\n"
        "- Revisão espaçada\n"
        "- Foco e pausas\n"
        "- Organização da rotina\n"
        "- Preparação para provas"
    )
    st.divider()
    if st.button("🧹 Limpar conversa", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.caption(f"Base inicial: {len(knowledge_base.get('documents', []))} conteúdos. Consulte as fontes exibidas em cada resposta.")

st.markdown(
    """
    <div class="hero">
      <small>Assistente virtual com inteligência artificial</small>
      <h1>Aprender melhor começa com um bom plano. ✨</h1>
      <p>Converse sobre métodos de estudo, organização, revisão e preparação para avaliações.
      O EstudaAí consulta uma base de conhecimento e mostra as fontes usadas.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Olá! Eu sou o EstudaAí. Posso ajudar com estratégias de aprendizagem, organização da rotina e preparação para provas. O que você gostaria de melhorar nos seus estudos?",
            "mode": "Mensagem inicial",
            "sources": [],
        }
    ]

st.markdown("### Sua conversa")
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("mode") and message["role"] == "assistant" and message["mode"] != "Mensagem inicial":
            st.caption(f"Modo: {message['mode']}")
        if message.get("sources"):
            with st.expander("Ver fontes consultadas"):
                for source in message["sources"]:
                    st.markdown(f"- [{source['name']}]({source['url']})")

with st.expander("Sugestões de perguntas para começar"):
    examples = [
        "Como funciona a revisão espaçada?",
        "O que é a técnica Pomodoro?",
        "Como posso parar de procrastinar na hora de estudar?",
        "Como montar uma rotina de estudos para uma prova?",
        "Como memorizar melhor o conteúdo?",
    ]
    columns = st.columns(len(examples))
    for index, example in enumerate(examples):
        with columns[index]:
            st.markdown(f"<div class='hint'>💡 {example}</div>", unsafe_allow_html=True)

question = st.chat_input("Digite sua dúvida sobre estudos...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Consultando a base de conhecimento..."):
            result = answer_question(
                question,
                use_ollama=use_ollama and service_online,
                model=model_name,
                host=ollama_host,
                knowledge_base=knowledge_base,
            )
        st.markdown(result["answer"])
        st.caption(f"Modo: {result['mode']}")
        if result["sources"]:
            with st.expander("Ver fontes consultadas"):
                for source in result["sources"]:
                    st.markdown(f"- [{source['name']}]({source['url']})")

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["answer"],
            "mode": result["mode"],
            "sources": result["sources"],
        }
    )

st.divider()
st.markdown(
    "<p class='hint'>Protótipo educacional. As sugestões são gerais e não substituem orientações específicas de professores ou materiais oficiais da disciplina.</p>",
    unsafe_allow_html=True,
)
