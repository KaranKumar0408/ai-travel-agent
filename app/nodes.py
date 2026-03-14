from langchain_groq import ChatGroq
from .tools import search_places
from .prompts import itinerary_prompt

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

def search_node(state):
    destination = state["destination"]

    print("\nSearching travel information...\n")

    results = search_places(destination)

    print("Search results from Tavily:")
    print(results)

    state["search_results"] = results
    return state

from langchain_groq import ChatGroq
from .tools import search_places
from .prompts import itinerary_prompt

llm = ChatGroq(model="llama-3.3-70b-versatile")


def search_node(state):
    destination = state["destination"]

    print("\nSearching travel information...\n")

    results = search_places(destination)

    print("Search Results:", results)

    state["search_results"] = results
    return state


def itinerary_node(state):

    prompt = itinerary_prompt.format(
        destination=state["destination"],
        days=state["days"],
        budget=state["budget"],
        interests=state["interests"],
        search_results=state["search_results"]
    )

    response = llm.invoke(prompt)

    state["itinerary"] = response.content
    return state