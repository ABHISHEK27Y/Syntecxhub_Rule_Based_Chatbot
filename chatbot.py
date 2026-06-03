import re
import json
import datetime
import os

# Define intents and their corresponding regex patterns
INTENTS = {
    "greeting": [r"\b(hello|hi|hey|greetings|good morning|good afternoon|good evening)\b"],
    "goodbye": [r"\b(bye|goodbye|see ya|catch you later|exit|quit)\b"],
    "help": [r"\b(help|assist|support|what can you do)\b"],
    "small_talk_name": [r"\b(what is your name|who are you)\b"],
    "small_talk_how_are_you": [r"\b(how are you|how are you doing)\b"],
}

# Define rule-based responses for intents
RESPONSES = {
    "greeting": "Hello there! How can I help you today?",
    "goodbye": "Goodbye! Have a great day!",
    "help": "I am a simple rule-based chatbot. I can greet you, answer basic questions, and provide domain-specific knowledge.",
    "small_talk_name": "I am a simple rule-based bot created for the Syntecxhub Week 2 task.",
    "small_talk_how_are_you": "I'm just a computer program, but I'm doing great! How about you?",
    "fallback": "I'm sorry, I didn't quite understand that. Could you rephrase?"
}

# Domain knowledge base
KNOWLEDGE_BASE = {
    "what is ai": "Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especially computer systems.",
    "what is machine learning": "Machine learning is a subset of AI that involves the use of data and algorithms to imitate the way that humans learn, gradually improving its accuracy.",
    "what is python": "Python is a high-level, interpreted programming language known for its ease of use and readability.",
    "what is syntecxhub": "Syntecxhub is a forward-thinking company that bridges learning with practical experience through internship projects."
}

def log_conversation(user_input, bot_response, log_file="chat_history.log"):
    """Logs the conversation to a file with timestamps."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] User: {user_input}\n")
        f.write(f"[{timestamp}] Bot: {bot_response}\n\n")

def get_intent(user_input):
    """Matches user input to defined intents."""
    user_input_lower = user_input.lower()
    
    for intent, patterns in INTENTS.items():
        for pattern in patterns:
            if re.search(pattern, user_input_lower):
                return intent
    return None

def get_knowledge_answer(user_input):
    """Searches the domain knowledge base for an answer."""
    user_input_lower = user_input.lower()
    # Remove punctuation
    user_input_clean = re.sub(r'[^\w\s]', '', user_input_lower).strip()
    
    # Direct match
    if user_input_clean in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE[user_input_clean]
    
    # Partial match
    for question, answer in KNOWLEDGE_BASE.items():
        if question in user_input_clean or user_input_clean in question:
            return answer
            
    return None

def get_response(user_input):
    """Generates a response based on the intent or knowledge base."""
    # First, check if it's a goodbye (so we can exit smoothly)
    intent = get_intent(user_input)
    
    # Check domain knowledge first
    knowledge_answer = get_knowledge_answer(user_input)
    if knowledge_answer:
        return knowledge_answer, intent
        
    # Then check intents
    if intent:
        return RESPONSES[intent], intent
        
    # Default fallback
    return RESPONSES["fallback"], intent

def main():
    print("========================================")
    print("       Rule-Based Chatbot Started       ")
    print("========================================")
    print("Type 'quit' or 'bye' to exit.")
    print("")
    
    # Ensure log file exists or start fresh optionally
    log_file = "chat_history.log"
    print(f"Conversation will be logged to '{log_file}'.\n")
    
    while True:
        try:
            user_input = input("You: ")
            if not user_input.strip():
                continue
                
            response, intent = get_response(user_input)
            print(f"Bot: {response}")
            
            log_conversation(user_input, response, log_file)
            
            if intent == "goodbye":
                break
                
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Goodbye! Have a great day!")
            log_conversation("user manually interrupted", "Goodbye! Have a great day!", log_file)
            break

if __name__ == "__main__":
    main()
