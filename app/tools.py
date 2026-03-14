from langchain_tavily import TavilySearch

search_tool = TavilySearch(max_results=5)

def search_places(destination: str):
    query = f"top attractions and things to do in {destination}"
    results = search_tool.invoke({"query": query})
    return results

def search_places(destination: str):
    query = f"best tourist attractions and things to do in {destination}"
    results = search_tool.invoke(query)
    return results