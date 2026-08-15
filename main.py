from litellm import completion
from dotenv import load_dotenv
import threading
import os

load_dotenv()

messages = [
    {"role": "system", "content": "You are a helpful AI assistant."}
]

is_processing = False
lock = threading.Lock()

def get_ai_response(user_input):
    global is_processing

    try:
        with lock:
            messages.append({"role": "user", "content": user_input})

        response = completion(
          model="groq/llama-3.1-8b-instant",
            messages=messages,
            api_key=os.getenv("GROQ_API_KEY")
        )

        reply = response['choices'][0]['message']['content']

        with lock:
            messages.append({"role": "assistant", "content": reply})

        print("\nBot:", reply)

    except Exception as e:
        print("\nError:", str(e))

    finally:
        is_processing = False


def main():
    global is_processing

    print("🤖 AI Chatbot (type 'exit' to quit)\n")

    while True:
        if is_processing:
            continue  # prevent multiple requests

        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Bot: Goodbye!")
            break

        is_processing = True

        thread = threading.Thread(target=get_ai_response, args=(user_input,))
        thread.start()


if __name__ == "__main__":
    main()
