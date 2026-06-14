# Orquestração de Sistemas Multiagente para Planejamento de Viagens Personalizado: Uma Abordagem com CrewAI e Google Gemini

**Resumo**
Este artigo apresenta o desenvolvimento de um sistema inteligente de planejamento de viagens baseado em arquitetura multiagente. Utilizando o framework CrewAI em conjunto com o modelo de linguagem de grande escala (LLM) Google Gemini e a API de busca semântica Tavily, o sistema automatiza a coleta de informações, análise logística e criação de itinerários personalizados. A solução demonstra como a colaboração entre agentes especializados, orientada por papéis e metas específicas, supera as limitações de interações simples (zero-shot) com LLMs, entregando resultados mais precisos, estruturados e contextuais. São discutidos os benefícios da modularização de tarefas, a mitigação de alucinações através do uso de ferramentas de pesquisa em tempo real e os desafios técnicos de engenharia enfrentados em ambiente de produção.

---

## 1. Introdução
A ascensão da Inteligência Artificial Generativa redefiniu a forma como interagimos com a informação. No entanto, tarefas complexas que exigem múltiplos passos de raciocínio, pesquisa em tempo real e síntese de dados variados ainda representam um desafio para modelos de linguagem isolados. No setor de turismo, o planejamento de uma viagem envolve variáveis dinâmicas como clima, disponibilidade de voos, preferências culturais e logística urbana. 

O paradigma de sistemas multiagente (MAS - *Multi-Agent Systems*) surge como uma solução robusta para esse cenário. Ao decompor um problema complexo em sub-tarefas executadas por agentes autônomos com domínios de especialidade distintos, é possível obter uma solução mais granular e confiável. Este artigo descreve a implementação de uma "Crew" (equipe) de IA capaz de transformar interesses vagos em roteiros de viagem profissionais, incluindo os desafios reais de engenharia encontrados durante o desenvolvimento.

## 2. Arquitetura do Sistema e Engenharia de Prompt

### 2.1. Visão Geral da Arquitetura

```
┌─────────────────────────────────────────────────────────┐
│                    Interface Streamlit                    │
│         (Entrada do usuário + Exibição do roteiro)       │
└──────────────────────────┬──────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────┐
│                   Orquestrador (CrewAI)                   │
│              Processo Sequencial + Contexto               │
└──────┬──────────────────┬──────────────────┬────────────┘
       │                  │                  │
       ▼                  ▼                  ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────────┐
│   Agente 1   │  │   Agente 2   │  │     Agente 3     │
│  Informações │──│  Logística   │──│   Itinerário     │
│   da Cidade  │  │  de Viagem   │  │  Personalizado   │
└──────┬───────┘  └──────┬───────┘  └──────┬───────────┘
       │                  │                  │
       ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────┐
│                    Camada de Ferramentas                  │
│         Tavily Search API  │  Calculadora Customizada    │
└─────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────┐
│              Google Gemini (LLM - Inferência)             │
│              gemini-2.5-flash / gemini-2.5-pro           │
└─────────────────────────────────────────────────────────┘
```

### 2.2. Papéis e "Backstories"
Diferente de prompts convencionais, cada agente no CrewAI é definido por um **Role** (Papel), **Goal** (Objetivo) e **Backstory** (Contexto Histórico). No projeto implementado, o Agente de Logística não apenas "pesquisa voos", mas atua sob a premissa de ser um "profissional focado em planejar a logística da viagem, com conhecimento em companhias aéreas e otimização de trajetos". Essa técnica de *Role-Playing* ajusta o comportamento do LLM, refinando o tom de voz e a priorização de informações.

### 2.3. Camada de Inteligência e Orquestração
O núcleo cognitivo utiliza o **Google Gemini**, integrado via framework **CrewAI**. A orquestração é realizada através de um **Processo Sequencial**, onde o *output* de uma tarefa serve como *input* enriquecido para a próxima. Por exemplo, o Agente de Itinerário recebe o contexto cultural do Especialista de Cidade e as opções de hospedagem do Especialista de Logística, permitindo uma síntese coerente que respeita a proximidade geográfica entre o hotel e os pontos turísticos.

### 2.4. Ferramentas (Tools) e Grounding
Para garantir o "pé no chão" (*grounding*) e mitigar alucinações, os agentes utilizam:
*   **Tavily Search API:** Busca semântica otimizada para agentes, retornando dados reais e atualizados sobre eventos e preços.
*   **Calculadora Customizada:** Garante precisão em estimativas orçamentárias, evitando erros aritméticos comuns em LLMs.

## 3. Implementação e Fluxo de Trabalho

### 3.1. Estrutura Modular do Projeto
O sistema foi implementado seguindo princípios de separação de responsabilidades:

```
├── app.py              # Interface Streamlit (camada de apresentação)
├── src/
│   ├── agents.py       # Definição dos agentes (camada de domínio)
│   ├── crew.py         # Orquestração da crew (camada de aplicação)
│   ├── tasks.py        # Definição das tarefas (camada de domínio)
│   └── tools.py        # Ferramentas externas (camada de infraestrutura)
├── Dockerfile          # Containerização
└── docker-compose.yml  # Orquestração de containers
```

### 3.2. Pipeline de Agentes
A equipe de agentes foi estruturada para cobrir o ciclo completo de planejamento:

1.  **Especialista em Informações da Cidade:** Realiza o levantamento de clima, segurança, costumes e eventos sazonais.
2.  **Especialista em Logística:** Avalia opções de transporte (voos/apps) e hospedagem estratégica baseada no perfil do usuário.
3.  **Planejador de Itinerário:** Consolida os dados em um cronograma detalhado, com sugestões de horários, alimentação e estimativas de gastos diários.

O fluxo de dados é gerenciado por uma interface **Streamlit**, que permite ao usuário final interagir com o sistema sem necessidade de conhecimentos técnicos, inserindo apenas origem, destino e interesses.

### 3.3. Containerização com Docker
Para garantir reprodutibilidade e facilitar o deploy, o sistema conta com containerização completa:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8501
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

O `docker-compose.yml` gerencia variáveis de ambiente sensíveis (API keys) via arquivo `.env`, garantindo que credenciais não sejam versionadas na imagem.

## 4. Otimizações de Performance
O tempo de execução é um fator crítico para a experiência do usuário. O sistema inicial apresentava tempos de resposta superiores a 9 minutos, inaceitáveis para uso interativo. As seguintes otimizações foram aplicadas:

| Parâmetro | Antes | Depois | Impacto |
|-----------|-------|--------|---------|
| Modelo LLM | gemini-pro (preview) | gemini-2.5-flash | ~3x mais rápido |
| max_iter (por agente) | 5 | 3 | Menos chamadas de API |
| max_results (busca) | 4 | 2 | Menos contexto para processar |
| verbose | True | False | Elimina overhead de I/O |

**Resultado:** Redução do tempo de execução de ~9 minutos para ~2-3 minutos, mantendo a qualidade do roteiro gerado.

## 5. Desafios Técnicos e Soluções

### 5.1. Incompatibilidade de Dependências (chromadb)
O CrewAI 0.120.1 exige `chromadb>=0.5.23`, porém versões recentes do chromadb (0.5.20+) introduziram breaking changes em módulos internos (`Space`, `SparseEmbeddingFunction`), causando falhas de importação:

```
ImportError: cannot import name 'Space' from 'chromadb.api.types'
```

**Causa raiz:** Instalações anteriores de versões mais recentes deixam arquivos `.py` residuais na pasta `site-packages/chromadb/` que referenciam símbolos inexistentes na versão alvo.

**Solução:** Remoção completa da pasta do pacote seguida de reinstalação limpa com `--no-cache-dir`:
```bash
pip uninstall chromadb -y
rm -rf <site-packages>/chromadb
pip install --no-cache-dir chromadb==0.5.18
```

### 5.2. Encoding em Ambiente Windows
O CrewAI emite logs com emojis Unicode (✨, 🚀, 🌙) no modo verbose. O console padrão do Windows utiliza encoding `cp1252` (charmap), que não suporta esses caracteres:

```
UnicodeEncodeError: 'charmap' codec can't encode character '\U0001f311'
```

**Solução:** Desabilitar `verbose=False` nos agentes e na Crew para ambiente de produção, eliminando a escrita de emojis no stdout.

### 5.3. Modelos Descontinuados
Modelos em preview (ex: `gemini-3-pro-preview`) podem ser descontinuados sem aviso prévio, retornando erro 404. A solução foi implementar um dropdown na interface com modelos estáveis como fallback.

## 6. Análise de Resultados e Discussão
A abordagem multiagente demonstrou superioridade em relação a modelos únicos em três aspectos principais:
*   **Especialização:** A divisão de tarefas impede que o modelo ignore detalhes logísticos ao focar demais em descrições turísticas.
*   **Resiliência:** Caso um agente encontre informações conflitantes, o processo de revisão entre tarefas ajuda a filtrar o conteúdo mais relevante.
*   **Formatação:** O uso de tarefas com *Expected Outputs* bem definidos garante que o resultado final seja sempre um documento Markdown profissional e pronto para uso.

### 6.1. Limitações Identificadas
*   **Latência:** Mesmo otimizado, o sistema leva 2-3 minutos — aceitável para planejamento, mas não para interações conversacionais.
*   **Custo de tokens:** Cada execução consome milhares de tokens entre os 3 agentes, o que deve ser considerado em escala.
*   **Dependência de APIs externas:** Falhas na Tavily ou no Gemini impactam diretamente a qualidade do resultado.

## 7. Tecnologias Envolvidas
*   **Python 3.11**: Base para o desenvolvimento.
*   **CrewAI 0.120.1**: Orquestração e gerenciamento de estados dos agentes.
*   **Google Gemini API (gemini-2.5-flash)**: Motor de inferência e raciocínio.
*   **Tavily AI**: Recuperação de informações em tempo real (RAG externo).
*   **Streamlit**: Interface de usuário (UI) e gerenciamento de sessão.
*   **Docker**: Containerização e deploy reprodutível.

## 8. Trabalhos Futuros
*   Integração com APIs de reserva (Booking, Skyscanner) para cotações em tempo real.
*   Implementação de cache de resultados para destinos frequentes.
*   Processo hierárquico com agente "Gerente" para supervisão de qualidade.
*   Execução paralela dos agentes de Cidade e Logística (independentes entre si).
*   Suporte a streaming do resultado para feedback progressivo na interface.

## 9. Conclusão
A integração de agentes autônomos representa um salto qualitativo no desenvolvimento de aplicações de IA. O sistema de planejamento de viagens aqui apresentado não apenas automatiza uma tarefa, mas simula o raciocínio de uma equipe de especialistas. Os desafios técnicos enfrentados — desde incompatibilidades de dependências até problemas de encoding em produção — reforçam que a engenharia de software aplicada à IA vai muito além da configuração de prompts, exigindo domínio em gestão de dependências, containerização e tratamento de falhas em cascata.

## 10. Referências Bibliográficas
*   CREWAI. **CrewAI: Multi-agent systems for autonomous AI agents**. 2024. Disponível em: https://docs.crewai.com/.
*   GOOGLE. **Gemini: A family of highly capable multimodal models**. Google DeepMind, 2024. Disponível em: https://ai.google.dev/.
*   GOOGLE. **Gemini API - Modelos e depreciações**. 2025. Disponível em: https://ai.google.dev/gemini-api/docs/deprecations.
*   TAVILY. **Search Engine optimized for LLMs and AI Agents**. 2024. Disponível em: https://tavily.com/.
*   STREAMLIT. **Streamlit: The fastest way to build and share data apps**. 2024. Disponível em: https://docs.streamlit.io/.
*   LANGCHAIN. **Building applications with LLMs through composability**. 2024. Disponível em: https://python.langchain.com/.
*   DOCKER. **Docker Documentation**. 2024. Disponível em: https://docs.docker.com/.
*   WOOLDRIDGE, M. **An Introduction to MultiAgent Systems**. John Wiley & Sons, 2009.
