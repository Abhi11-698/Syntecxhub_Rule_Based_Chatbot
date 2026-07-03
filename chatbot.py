import re
from datetime import datetime

print("=" * 50)
print("      Syntecxhub Rule-Based Chatbot")
print("=" * 50)

name = input("Enter your name :").strip()

print(f"\nHello, {name}!👋")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

chat_history = []

knowledge_base = {
    "python": "Python is a high-level programming language widely used for AI, web development, automation, and data science.",
    "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
    "machine learning": "Machine Learning is a branch of AI where computers learn from data without being explicitly programmed.",
    "opencv": "OpenCV is an open-source computer vision library used for image and video processing.",
    "syntecxhub": "Syntecxhub provides internships and hands-on learning opportunities through practical projects."
}

while True:

    user = input("You: ").strip()
    lower = user.lower()

    chat_history.append(f"You: {user}")

    if re.search(r"\b(hi|hello|hey)\b", lower):
        response = "Hello! 👋 How can I help you today?"

    elif "help" in lower:
        response = (
            "I can help you with:\n"
            "- Greetings\n"
            "- Python\n"
            "- Artificial Intelligence\n"
            "- Machine Learning\n"
            "- OpenCV\n"
            "- Syntecxhub\n"
            "- Current Date & Time"
        )

    elif "date" in lower:
        response = f"Today's date is {datetime.now().strftime('%d-%m-%Y')}"

    elif "time" in lower:
        response = f"Current time is {datetime.now().strftime('%I:%M:%S %p')}"

    elif "python" in lower:
        response = knowledge_base["python"]

    elif "artificial intelligence" in lower or lower == "ai":
        response = knowledge_base["ai"]

    elif "machine learning" in lower:
        response = knowledge_base["machine learning"]

    elif "opencv" in lower:
        response = knowledge_base["opencv"]

    elif "syntecxhub" in lower:
        response = knowledge_base["syntecxhub"]

    elif re.search(r"\b(how are you)\b", lower):
        response = "I'm doing great! Thanks for asking."

    elif re.search(r"\b(thank you|thanks)\b", lower):
        response = "You're welcome! 😊"

    elif re.search(r"\b(bye|exit|quit)\b", lower):
        response = "Goodbye! Have a wonderful day!"
        print(f"\nBot: {response}")
        chat_history.append(f"Bot: {response}")
        break
    
    elif "your name" in lower:
       response = "I'm Syntecxhub Rule-Based Chatbot."

    elif "who made you" in lower:
       response = "I was developed using Python as an internship project."

    elif "good morning" in lower:
        response = "Good Morning! ☀️ Have a wonderful day."

    elif "good afternoon" in lower:
        response = "Good Afternoon! 😊"

    elif "good evening" in lower:
        response = "Good Evening! 🌙"

    else:
        response = "Sorry, I don't understand that yet. Type 'help' to see what I can answer."

    print(f"\nBot: {response}\n")

    chat_history.append(f"Bot: {response}")

with open("chat_history.txt", "w") as file:

    file.write("=" * 50 + "\n")
    file.write("Syntecxhub Rule-Based Chatbot\n")
    file.write(f"Date: {datetime.now()}\n")
    file.write("=" * 50 + "\n\n")

print("\nConversation saved to chat_history.txt")