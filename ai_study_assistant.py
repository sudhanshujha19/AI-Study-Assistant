# AI Study Assistant
# Module 05 - AI Tools & Mini Project

def study_assistant():
    print("Welcome to AI Study Assistant!")
    print("I can help you learn basic Python and AI concepts.")

    while True:
        question = input("\nAsk a study question (or type exit): ")

        if question.lower() == "exit":
            print("Thank you for using AI Study Assistant!")
            break

        elif "python" in question.lower():
            print("Python is a beginner-friendly programming language.")

        elif "machine learning" in question.lower():
            print("Machine Learning helps computers learn patterns from data.")

        elif "ai" in question.lower():
            print("AI stands for Artificial Intelligence.")

        elif "coding" in question.lower():
            print("Coding means writing instructions for a computer.")

        else:
            print("Keep learning! Try asking about Python, AI, or Machine Learning.")

study_assistant()
