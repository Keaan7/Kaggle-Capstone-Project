Travel Assistant AI Agent
Overview
This project is a Concierge Agent built with Google's Agent Development Kit (ADK) in Python to automate and assist users with travel planning. The AI agent handles trip suggestions, weather updates, and activity recommendations to simplify the travel preparation process.

Problem Statement
Planning a trip can be time-consuming and fragmented, requiring users to manually search for destinations, weather forecasts, and activities. This agent automates those tasks to save time and enhance travel experiences.

Solution
The Travel Assistant AI Agent uses multiple specialized sub-agents and external tools to provide a seamless trip planning experience. Users receive personalized travel suggestions, real-time weather updates, and curated activity recommendations all within a conversational interface.

Architecture
Main Agent: Orchestrates the interaction and routes requests to sub-agents.

Tools: Weather API tool, Travel info tool, and built-in Google Search tool.

Memory & Context: Session-based memory stores user preferences to personalize ongoing conversations.

Model: Gemini LLM (Google's latest model recommended in ADK docs).

Setup and Run
Clone or download the repository.

Install dependencies:

bash
pip install google-adk
Add any API keys or credentials required for external tools in a .env file (do not commit secrets).

Run the agent script:

bash
python agent.py
Interact with the agent via command line or integrate with your preferred front-end.

Key Features
Multi-agent orchestration with clear separation of concerns.

Tool integrations for external data retrieval.

Session memory for personalized interactions.

Modular and extensible codebase.

Contribution and Licensing
This is an educational project aligned with the 2025 Google AI Agents Intensive Capstone. Contributions should follow the project style and do not include sensitive information in the code. Licensed under MIT for educational use.
