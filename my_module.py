from google.adk.agents import Agent
from google.adk.tools import google_search

# Tool: Mock Weather API tool for example
def get_weather(city: str) -> dict:
    # Placeholder for real API integration
    return {"status": "success", "city": city, "weather": "Sunny, 25°C"}

# Tool: Mock Travel Info Tool (could be extended for real APIs)
def get_travel_info(destination: str) -> dict:
    return {
        "status": "success",
        "destination": destination,
        "activities": [
            "Visit museum",
            "Try local cuisine",
            "City walking tour"
        ],
    }

# Main Travel Assistant Agent
travel_assistant = Agent(
    name="travel_assistant",
    model="gemini-3-pro-preview",  # Use the specified model from your environment
    description="An AI travel assistant that helps plan trips with weather updates and activity recommendations.",
    instruction="You are a helpful travel assistant. Use tools to get weather and travel info.",
    tools=[get_weather, get_travel_info, google_search],
)

def run_travel_planning():
    # Example usage scenario
    destination = "Paris"
    weather_result = travel_assistant.run(f"Get weather for {destination}")
    travel_info_result = travel_assistant.run(f"Suggest activities for {destination}")

    print(f"Weather in {destination}: {weather_result}")
    print(f"Activities in {destination}: {travel_info_result}")

if __name__ == "__main__":
    run_travel_planning()
