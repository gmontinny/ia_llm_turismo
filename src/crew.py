from crewai import Crew, Process
from src.agents import create_llm, create_city_info_agent, create_logistics_agent, create_itinerary_agent
from src.tasks import city_info_task, plan_logistics_task, build_itinerary_task


def run_travel_crew(
    api_key: str,
    model: str,
    from_city: str,
    destination_city: str,
    date_from: str,
    date_to: str,
    interests: str,
) -> str:
    llm = create_llm(model=model, api_key=api_key)

    city_agent = create_city_info_agent(llm)
    logistics_agent = create_logistics_agent(llm)
    itinerary_agent = create_itinerary_agent(llm)

    task_city = city_info_task(city_agent, from_city, destination_city, interests, date_from, date_to)
    task_logistics = plan_logistics_task([task_city], logistics_agent, destination_city, interests, date_from, date_to)
    task_itinerary = build_itinerary_task([task_city, task_logistics], itinerary_agent, destination_city, interests, date_from, date_to)

    crew = Crew(
        agents=[city_agent, logistics_agent, itinerary_agent],
        tasks=[task_city, task_logistics, task_itinerary],
        process=Process.sequential,
        verbose=False,
        memory=False,
    )

    result = crew.kickoff()
    return result.raw
