from strands import Agent, tool
from strands_tools import calculator, current_time
# Temporarily using default model instead of Gemini due to SDK version conflict
from strands.models.gemini import GeminiModel
import logging
from dotenv import load_dotenv
import os

# Enables Strands debug log level
#logging.getLogger("strands").setLevel(logging.DEBUG)

# Sets the logging format and streams logs to stderr
#logging.basicConfig(
#    format="%(levelname)s | %(name)s | %(message)s",
#    handlers=[logging.StreamHandler()]
#)

# Load environment variables
load_dotenv()

# Define a custom tool as a Python function using the @tool decorator
@tool
def letter_counter(word: str, letter: str) -> int:
    """
    Count occurrences of a specific letter in a word.

    Args:
        word (str): The input word to search in
        letter (str): The specific letter to count

    Returns:
        int: The number of occurrences of the letter in the word
    """
    if not isinstance(word, str) or not isinstance(letter, str):
        return 0

    if len(letter) != 1:
        raise ValueError("The 'letter' parameter must be a single character")

    return word.lower().count(letter.lower())

# NOTE: Gemini support in Strands requires google-generativeai 1.0+ which isn't released yet
# For now, using the default model (or you can use Ollama, Bedrock, etc.)
# Once google-generativeai 1.0 is released, uncomment the Gemini code above

# Create Gemini model
# Using gemini-2.5-flash (stable, fast, and capable)
gemini_model = GeminiModel(
    client_args={
        "api_key": os.getenv("GEMINI_API_KEY"),
    },
    model_id="gemini-2.5-flash",  # Updated to use available model
    params={"temperature": 0.7}
)

# Create an agent with tools (using default model for now)
agent = Agent(model=gemini_model,tools=[calculator, current_time, letter_counter])

# Ask the agent a question that uses the available tools
message = """
I have 4 requests:

1. What is the time right now?
2. Calculate 3111696 / 74088
3. Tell me how many letter R's are in the word "strawberry" 🍓
"""
agent(message)

print()

print(agent.model.config)