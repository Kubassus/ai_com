import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

'''def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("listen")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print (f"u said: {text}")
            return text
        except sr.UnknownValueError:
            print("nie kumam")
            return None'''


def ask_ai(user_message, system_prompt, conversation=None):

    messages = [{"role": "system", "content": system_prompt}]
    if conversation:
        messages.extend(conversation)
    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    text = response.choices[0].message.content
    print("GPT says:", text) 


    '''while True:
        user_input = listen()
        if user_input:
            ai_response = ask_ai(user_input)
            print(f"AI: {ai_response}")
            print(ai_response)'''

    return text
