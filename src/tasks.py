from textwrap import dedent
from crewai import Task, Agent


def city_info_task(agent: Agent, from_city: str, destination_city: str, interests: str, date_from: str, date_to: str) -> Task:
    return Task(
        description=dedent(f"""
            Levantar informações detalhadas sobre a cidade e coletar dados úteis sobre clima, segurança e costumes locais.
            Identificar marcos culturais, pontos históricos, locais de entretenimento, experiências gastronômicas e quaisquer atividades que se alinhem às preferências do usuário.
            Também destacar eventos e festivais sazonais que podem ser de interesse durante a visita do viajante.

            Viajando de: {from_city}
            Para: {destination_city}
            Interesses do viajante: {interests}
            Chegada: {date_from}
            Partida: {date_to}

            Seja criterioso, como se estivesse ajudando alguém a ter uma experiência inesquecível.
        """),
        expected_output=dedent("""
            Um guia detalhado (em formato markdown) em português que inclui:
            - Resumo da cidade e sua cultura;
            - Uma lista selecionada de lugares recomendados para visitar e eventos (se houver);
            - Um detalhamento das despesas diárias, como custos médios com alimentação;
            - Recomendações de segurança;
            - Dicas de costumes locais;
        """),
        agent=agent,
    )


def plan_logistics_task(context: list, agent: Agent, destination_city: str, interests: str, date_from: str, date_to: str) -> Task:
    return Task(
        description=dedent(f"""
            Planejar a logística da viagem.
            Identificar as melhores opções de hospedagem, voos e transporte local considerando:

            Destino: {destination_city}
            Data de chegada: {date_from}
            Data de partida: {date_to}
            Interesses: {interests}

            Avalie preço, localização, conveniência e segurança.
        """),
        expected_output=dedent("""
            Relatório em português (em formato markdown):
            - Sugestão de hospedagens, preferencialmente com localização estratégica;
            - Opções de voos ou meios de transporte para chegada/partida;
            - Sugestões de deslocamento dentro da cidade;
            - Estimativas de custo para cada item;
        """),
        context=context,
        agent=agent,
    )


def build_itinerary_task(context: list, agent: Agent, destination_city: str, interests: str, date_from: str, date_to: str) -> Task:
    return Task(
        description=dedent(f"""
            Esta tarefa sintetiza todas as informações para criar o roteiro final da viagem.
            Com base nas informações dos outros agentes, desenvolva um itinerário detalhado.
            Cada dia deve conter atividades, clima, transporte, refeições e estimativa de gastos.

            Destino: {destination_city}
            Interesses: {interests}
            Data de chegada: {date_from}
            Data de partida: {date_to}
        """),
        expected_output=dedent("""
            Documento em português (em formato markdown):
            - Boas vindas e apresentação da cidade em até 2 parágrafos.
            - Programação diária com sugestões de horários e atividades
            - Atrações distribuídas por região e logística
            - Clima previsto, sugestões de transporte e alimentação
            - Eventos e festivais sazonais (se houver)
            - Estimativa de gastos por dia, custo médio das despesas diárias e pontos turísticos.
            - Visão geral dos destaques da cidade com base nas recomendações do guia.
            - Outras dicas e informações adicionais para uma viagem e estadia tranquila.
        """),
        context=context,
        agent=agent,
    )
