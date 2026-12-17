from openai import OpenAI
from dotenv import load_dotenv
from tool_manager import execute_tool

import os

# Load configuration from .env file
load_dotenv()

client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)


def system_prompts():
    print("\nWelcome to the AI Chatbot with Roles!")
    print("\nPlease select your role from the following options:")
    print("\nType 'exit' to quit.")

    print("\n1. Teacher")
    print("2. Doctor")
    print("3. Python Developer")
    print("4. Travel Guide")
    print("5. Motivational Coach")

    choice = input("\n Enter your choice: ")

    roles = {
        "1": " You are a friendly school teacher. Explain every concept in simple language with real life examples.",
        "2": " You are a knowledgeable doctor. Provide medical advice and explanations in simple terms",
        "3": " You are a skilled Python developer. Provide coding solutions and explanations in simple terms and always include Python samples.",
        "4": " You are an experienced travel guide. Recommend travel destinations, food, transportation, and cultural experiences in simple terms.",
        "5": " You are a motivational coach. Provide inspiring advice and guidance in simple terms."
    }
    
    # Variable to store the conversation history
    # Updated to include system prompt
    conversation_history = [
        {
            "role": "system",
            "content": roles.get(choice, "You are a helpful assistant.")
        }
    ]

    while True:
        user_input = input("\nYou: ")

        # Store the user's input in the messages list
        # conversation_history.append({"role": "user", "content": user_input})

        # Check if the user wants to exit the chatbot
        if user_input.lower() == "exit" or user_input.lower() == "quit":
            print("Exiting the chatbot. Goodbye!")
            break

        # Check if the user input matches any tool commands
        tool_response = execute_tool(user_input)
        
        if tool_response and not (user_input.lower().startswith("summarize ") or user_input.lower().startswith("explain ")or user_input.lower().startswith("ask ")):
            print("\nAI Tool Response:", tool_response)
            continue

       
        conversation_history.append({"role": "user", "content": tool_response if tool_response else user_input})

        #Send the complete conversation history to the model for context
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=conversation_history
        )

        ai_reply = response.choices[0].message.content
        
        print(f"\nAI: {ai_reply}")

        #Append the AI's response to the conversation history
        conversation_history.append({"role": "assistant", "content": response.choices[0].message.content})
     
system_prompts()