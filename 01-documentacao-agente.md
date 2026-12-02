# 1. Documentação do Agente — EstudaAí

## Caso de uso

### Problema

Muitos estudantes sabem que precisam estudar, mas têm dúvidas sobre como começar, como distribuir revisões, como manter o foco e como transformar leitura em aprendizagem. A quantidade de técnicas disponíveis também pode gerar confusão: a pessoa não sabe qual estratégia experimentar primeiro ou como aplicá-la na rotina.

### Solução

O EstudaAí é um assistente virtual educativo que responde perguntas sobre métodos de estudo, organização da rotina, revisão e preparação para avaliações. Ele consulta uma base de conhecimento estruturada, seleciona os conteúdos relacionados à dúvida e apresenta uma explicação acompanhada de ações práticas e referências.

Quando habilitado, um modelo de linguagem executado localmente pelo Ollama redige a resposta utilizando somente os trechos recuperados. Quando o modelo não está disponível, o agente produz uma resposta estruturada diretamente a partir da base. Se não encontra apoio suficiente, informa isso em vez de inventar uma orientação.

### Público-alvo

Estudantes do ensino médio, técnico ou superior e pessoas em aprendizagem contínua que desejam organizar melhor seus estudos. O protótipo foi pensado para iniciantes e usa linguagem acessível.

### Objetivo principal

Ajudar a pessoa usuária a escolher um próximo passo de estudo simples, fundamentado e possível de colocar em prática.

## Persona e tom de voz

- **Nome:** EstudaAí.
- **Personalidade:** acolhedora, paciente, didática e transparente.
- **Tom:** português brasileiro, simples, respeitoso e direto; evita termos técnicos sem explicação.
- **Comportamento:** explica uma ideia de cada vez, oferece passos práticos, reconhece incertezas e estimula a pessoa a contextualizar a dúvida.

Exemplos de linguagem:

- **Saudação:** “Olá! Sou o EstudaAí. O que você gostaria de melhorar nos seus estudos?”
- **Confirmação:** “Entendi. Vou procurar na base uma estratégia relacionada a isso.”
- **Limitação:** “Não encontrei informação suficiente na minha base para responder com segurança. Você pode reformular a pergunta ou consultar o professor da disciplina.”

## Escopo

O agente aborda:

- Aprendizagem ativa e prática de recuperação;
- Revisão espaçada;
- Técnica Pomodoro e pausas planejadas;
- Planejamento e rotina de estudos;
- Procrastinação e início de tarefas;
- Resumos e anotações;
- Dificuldades de compreensão;
- Preparação para provas e avaliações.

O agente não fornece conteúdo específico de disciplinas ausente da base, não garante notas, não faz diagnósticos e não substitui professores ou profissionais especializados.

## Arquitetura

```mermaid
flowchart TD
    A[Pessoa usuária] --> B[Interface Streamlit]
    B --> C[Normalização da pergunta]
    C --> D[Recuperação lexical na base JSON]
    D --> E{Conteúdo relevante encontrado?}
    E -- Não --> F[Fallback seguro]
    E -- Sim --> G{Ollama local habilitado?}
    G -- Sim --> H[Modelo local + trechos recuperados]
    G -- Não --> I[Resposta estruturada por regras]
    H --> J[Resposta e fontes]
    I --> J
    F --> J
```

| Componente | Tecnologia | Responsabilidade |
|---|---|---|
| Interface | Streamlit | Receber perguntas e exibir conversa, modo de resposta e fontes. |
| Lógica do agente | Python | Normalizar a pergunta, recuperar documentos e montar a resposta. |
| Base de conhecimento | JSON | Armazenar resumos, tópicos, palavras-chave, passos, ressalvas e fontes. |
| IA generativa opcional | Ollama + modelo local | Redigir resposta limitada ao contexto recuperado. |
| Validação | Limite de relevância + fallback + testes | Evitar responder quando a base não oferece suporte suficiente. |

## Segurança e anti-alucinação

- As respostas são ancoradas em documentos recuperados da base local.
- Se nenhum documento atinge o limite mínimo de relevância, o agente informa que não encontrou informação suficiente.
- As fontes associadas aos documentos são exibidas na interface.
- Quando Ollama é utilizado, o prompt restringe a geração ao contexto recuperado e proíbe inventar referências, datas ou fatos.
- A aplicação não solicita dados pessoais, credenciais ou informações acadêmicas identificáveis.
- Não há envio de perguntas para uma API de IA na internet; a integração prevista é com Ollama em `localhost`.
- O histórico fica na sessão do Streamlit e pode ser limpo pela pessoa usuária.
- O agente não promete resultados nem substitui orientação pedagógica individual.

## Limitações declaradas

A base é pequena e introdutória. O mecanismo de recuperação atual é lexical, baseado em palavras-chave e correspondência de termos, portanto pode deixar passar sinônimos ou recuperar conteúdo aproximado. O modo sem LLM é uma resposta estruturada por regras, não uma IA generativa. A qualidade de uma resposta gerada pelo modelo local depende do modelo instalado e deve ser avaliada com testes adicionais.
