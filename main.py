from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key = key)

model = "gemini-3.5-flash"

print("Добро пожаловать в мою игру <Угадай животное>")
command= input("Введи Start, чтобы начать игру: ")
try:
    print(f"\nProveraem: {model}")
    if command == "Start":
        response = client.models.generate_content(
            model= "gemini-3.5-flash",
              contents = "Придумай одго случайное животное и три запрещенных слова для игры и ответь на русском языке" 
              )
        print(response.text)

    else:
        print("Ввели неправильно!")
except Exception as e:
        print("Otvet:", e)
