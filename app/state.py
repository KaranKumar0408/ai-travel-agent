from typing import TypedDict, List

class TripState(TypedDict):
    destination: str
    days: int
    budget: str
    interests: str
    search_results: List[str]
    itinerary: str