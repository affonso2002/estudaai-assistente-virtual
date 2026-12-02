# 2. Base de Conhecimento

## Dados utilizados

O projeto não utiliza os dados financeiros mockados do exemplo de referência, pois o tema foi adaptado para educação e aprendizagem. Foi criada uma base específica em `data/base_conhecimento.json`.

| Arquivo | Formato | Utilização |
|---|---|---|
| `base_conhecimento.json` | JSON | Oito conteúdos sobre estratégias de estudo, com resumos, palavras-chave, passos práticos, ressalvas e fontes. |
| `casos_teste.json` | JSON | Perguntas de teste e resultado de recuperação esperado. |

## Conteúdos incluídos

1. Aprendizagem ativa e prática de recuperação;
2. Revisão espaçada;
3. Técnica Pomodoro e pausas planejadas;
4. Planejamento de uma rotina de estudos;
5. Como começar quando bate a procrastinação;
6. Como fazer resumos úteis;
7. O que fazer quando não entendo uma matéria;
8. Preparação para provas e avaliações.

Cada documento tem um identificador, título, tópicos, palavras-chave, resumo, passos, ressalva e referências. Essa estrutura permite que a aplicação recupere a informação e mostre a origem do conteúdo.

## Fontes de referência

A base foi elaborada a partir de referências acadêmicas e de um recurso explicativo do método Pomodoro. As referências são indicadas junto aos documentos correspondentes:

- Roediger e Karpicke (2006), sobre prática de recuperação: https://doi.org/10.1111/j.1467-9280.2006.01693.x
- Cepeda et al. (2006), sobre prática distribuída: https://doi.org/10.1037/0033-2909.132.3.354
- Dunlosky et al. (2013), revisão de técnicas de aprendizagem: https://doi.org/10.1177/1529100612453266
- Gollwitzer (1999), sobre intenções de implementação e planos simples: https://doi.org/10.1037/0003-066X.54.7.493
- The Pomodoro Technique: https://www.pomodorotechnique.com/

As fontes são utilizadas para embasar orientações gerais. O agente não afirma que uma técnica isolada funciona igualmente para todas as pessoas.

## Como os dados são carregados

A função `load_knowledge_base()` em `src/assistant.py` abre o arquivo JSON local no início da execução da aplicação. A estrutura é validada para confirmar que existe uma lista `documents`.

## Estratégia de recuperação

1. A pergunta é convertida para minúsculas e tem seus acentos e pontuações normalizados.
2. Palavras comuns são removidas para reduzir ruído.
3. Cada documento é comparado por palavras-chave, tópicos, título, resumo e passos.
4. Correspondências com palavras-chave e título recebem pesos maiores.
5. Os documentos mais bem pontuados são retornados até o limite de três resultados, desde que atinjam o limiar mínimo.
6. Se nenhum documento for suficientemente relacionado, o agente usa uma resposta de fallback e não chama o modelo generativo.

Essa recuperação é uma versão simples de busca aumentada por recuperação (RAG). Ela não utiliza embeddings ou banco vetorial.

## Como os dados são usados no prompt

Quando o Ollama está habilitado, apenas os documentos recuperados são enviados como contexto na mensagem de usuário. O system prompt contém as regras de escopo, fundamentação, linguagem e segurança. A aplicação não envia a base completa nem informações pessoais.

No modo sem LLM, o programa monta a resposta diretamente com o resumo, os passos e a ressalva do primeiro documento recuperado.

## Exemplo de contexto enviado ao modelo

Exemplo ilustrativo simplificado para a pergunta “Como funciona a revisão espaçada?”:

```json
{
  "id": "revisao-espacada",
  "title": "Revisão espaçada",
  "summary": "A revisão espaçada distribui o estudo ao longo do tempo...",
  "steps": [
    "Faça uma primeira sessão para compreender o assunto.",
    "Programe uma revisão breve no dia seguinte.",
    "Retome o conteúdo alguns dias depois..."
  ],
  "caution": "Não existe um único calendário ideal para todas as pessoas..."
}
```

## Como ampliar a base

Para adicionar um conteúdo, inclua um novo objeto em `documents`, mantendo os campos existentes e referências verificáveis. Depois, crie pelo menos uma pergunta de teste em `data/casos_teste.json` e valide se a recuperação seleciona o documento esperado. Não inclua informações pessoais ou materiais protegidos sem autorização.
