from dotenv import load_dotenv
import os

load_dotenv()

from app.graph import build_graph

app = build_graph()

print("Welcome to the AI Travel Planner")

destination = input("Enter destination: ")
days = int(input("Number of days: "))
budget = input("Budget (low / medium / high): ")
interests = input("Interests (food, beaches, culture, adventure): ")

trip = {
    "destination": destination,
    "days": days,
    "budget": budget,
    "interests": interests
}

result = app.invoke(trip)

print("\nGenerated Travel Itinerary:\n")
print(result["itinerary"])