"""
Memori + Agno + SQLite Example

This script demonstrates how to integrate Memori with an Agno agent to provide
persistent memory across conversations.
"""

import os

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from memori import Memori

# Load environment variables from a .env file
load_dotenv()

# --- Database Setup ---
# Set up a simple SQLite database to store memories.
# The database path is retrieved from environment variables, defaulting to 'memori_agno.db'.
db_path = os.getenv("DATABASE_PATH", "memori_agno.db")
engine = create_engine(f"sqlite:///{db_path}")
Session = sessionmaker(bind=engine)

# --- LLM and Memori Setup ---
# Initialize the language model to be used by the Agno agent.
model = OpenAIChat(id="gpt-4o-mini")

# Initialize Memori and register the Agno model with it.
# This step integrates Memori's memory capabilities with the LLM.
mem = Memori(conn=Session).agno.register(openai_chat=model)

# Set attribution to associate memories with a specific entity and process.
# This helps in organizing and retrieving memories contextually.
mem.attribution(entity_id="customer-456", process_id="support-agent")

# Build the necessary database tables for Memori.
mem.config.storage.build()

# --- Agent Setup ---
# Create an Agno agent with specific instructions and the configured model.
agent = Agent(
    model=model,
    instructions=[
        "You are a helpful customer support agent.",
        "Remember customer preferences and history from previous conversations.",
    ],
    markdown=True,
)

# --- Main Execution ---
if __name__ == "__main__":
    # First interaction: The user places an order.
    print("Customer: Hi, I'd like to order a large pepperoni pizza with extra cheese")
    response1 = agent.run(
        "Hi, I'd like to order a large pepperoni pizza with extra cheese"
    )
    print(f"Agent: {response1.content}\n")

    # Second interaction: The user asks for a reminder of their order.
    # Memori's recall functionality allows the agent to remember the previous interaction.
    print("Customer: Actually, can you remind me what I just ordered?")
    response2 = agent.run("Actually, can you remind me what I just ordered?")
    print(f"Agent: {response2.content}\n")

    # Third interaction: The user asks for more details about their order.
    # The agent can still recall the specifics of the order.
    print("Customer: Perfect! And what size was that again?")
    response3 = agent.run("Perfect! And what size was that again?")
    print(f"Agent: {response3.content}")
