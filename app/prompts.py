from langchain_core.prompts import PromptTemplate

itinerary_prompt = PromptTemplate.from_template("""
You are an expert travel planner.

Create a {days}-day travel itinerary for {destination}.

Budget: {budget}
User Interests: {interests}

Use the following travel research data:
{search_results}

Generate a structured travel itinerary.

Format strictly as:

Day 1
Morning:
Afternoon:
Evening:

Day 2
Morning:
Afternoon:
Evening:

Continue this format until Day {days}.

Include:
- food experiences
- local attractions
- adventure activities
- realistic travel timing
""")