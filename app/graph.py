from langgraph.graph import StateGraph
from .state import TripState
from .nodes import search_node, itinerary_node

def build_graph():

    graph = StateGraph(TripState)

    graph.add_node("search", search_node)
    graph.add_node("plan", itinerary_node)

    graph.set_entry_point("search")
    graph.add_edge("search", "plan")

    return graph.compile()