# 🌍 Planejador de Viagens com IA (Multiagente)

Sistema multiagente usando CrewAI + Gemini para criar roteiros de viagem personalizados com interface Streamlit.

## Arquitetura

- **Agente 1** - Especialista em informações da cidade (cultura, clima, segurança)
- **Agente 2** - Especialista em logística (voos, hospedagem, transporte)
- **Agente 3** - Planejador de itinerário (roteiro dia a dia)

## Configuração

Crie um arquivo `.env` na raiz com:

```
GOOGLE_API_KEY=sua_chave_aqui
TAVILY_API_KEY=sua_chave_aqui
```

## Executar Localmente

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Acesse: http://localhost:8501

## Executar com Docker

```bash
docker compose up --build
```

Acesse: http://localhost:8501

## Estrutura

```
├── .env                # Variáveis de ambiente (não versionado)
├── .dockerignore
├── app.py              # Interface Streamlit
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── agents.py       # Definição dos agentes
│   ├── crew.py         # Orquestração da crew
│   ├── tasks.py        # Definição das tarefas
│   └── tools.py        # Ferramentas (busca web, calculadora)
└── notebook/           # Notebook original
```

## Problema Conhecido: chromadb

O `crewai==0.120.1` depende do `chromadb`, que pode apresentar erros de import como:

```
ImportError: cannot import name 'Space' from 'chromadb.api.types'
ImportError: cannot import name 'maybe_cast_one_to_many_ids' from 'chromadb.api.types'
```

**Causa:** Versões mais recentes do chromadb (0.5.20+) possuem arquivos internos incompatíveis, e instalações anteriores podem deixar arquivos residuais na pasta do pacote.

**Solução:**

```bash
pip uninstall chromadb -y
```

Remova manualmente a pasta residual (se existir):

```bash
# Windows
rmdir /S /Q <caminho_site-packages>\chromadb

# Linux/Mac
rm -rf <caminho_site-packages>/chromadb
```

Reinstale a versão compatível:

```bash
pip install --no-cache-dir chromadb==0.5.18
```
