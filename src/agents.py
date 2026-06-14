from textwrap import dedent
from crewai import Agent, LLM
from src.tools import SearchTools, CalculatorTools


def create_llm(model: str, api_key: str) -> LLM:
    return LLM(model=model, api_key=api_key)


def create_city_info_agent(llm: LLM) -> Agent:
    return Agent(
        role="Especialista em informações da cidade",
        goal=dedent(
            """Reunir informações úteis sobre o destino escolhido, com base nos interesses e datas da viagem,
            ajudando viajantes a entender o contexto geral do local."""
        ),
        backstory=dedent("""
            Sou um especialista com amplo conhecimento sobre cidades ao redor do mundo,
            capaz de fornecer detalhes atualizados sobre clima, eventos culturais, segurança,
            costumes locais e outros aspectos práticos para quem pretende visitar o local.
        """),
        llm=llm,
        tools=[SearchTools.search_tavily],
        verbose=False,
        max_iter=3,
        allow_delegation=False,
    )


def create_logistics_agent(llm: LLM) -> Agent:
    return Agent(
        role="Especialista em logística de viagem",
        goal="Identificar as melhores opções logísticas para a viagem, com foco em praticidade, custo-benefício e conforto.",
        backstory=dedent("""
            Sou um profissional focado em planejar a logística da viagem: transporte, hospedagem e deslocamento local.
            Tenho conhecimento sobre companhias aéreas, apps de mobilidade, regiões seguras para se hospedar e otimização de trajetos.
        """),
        llm=llm,
        tools=[SearchTools.search_tavily, CalculatorTools.calculate],
        verbose=False,
        max_iter=3,
        allow_delegation=False,
    )


def create_itinerary_agent(llm: LLM) -> Agent:
    return Agent(
        role="Planejador de itinerário personalizado",
        goal="Criar um roteiro completo com base nas preferências do usuário.",
        backstory=dedent("""
            Sou um guia profissional apaixonado por viagens, especialista em organização de itinerários personalizados.
            Minha missão é integrar dados sobre clima, atrações, eventos e logística em uma experiência otimizada para o turista.
        """),
        llm=llm,
        tools=[SearchTools.search_tavily],
        verbose=False,
        max_iter=3,
        allow_delegation=False,
    )
