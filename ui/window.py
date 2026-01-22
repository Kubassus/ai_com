import tkinter as tk
from ui.widgets import create_chatbox, create_entry, create_button
from core.ai_client import ask_ai
from core.prompts import SYSTEM_PROMPT
from core.memory import add_message, get_history
import speech_recognition as sr
import threading

'''def recognize_speech():
    r = sr.Recognizer()
    mic = sr.Microphone()  # default microphone

    with mic as source:
        status_label.config(text="Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        status_label.config(text=f"You said: {text}")
        # You can now send this text to your AI send() function
        # send_to_ai(text)
    except sr.UnknownValueError:
        status_label.config(text="Could not understand audio")
    except sr.RequestError:
        status_label.config(text="Error connecting to Google API")

def start_listening():
    # Run in separate thread so GUI doesn't freeze
    threading.Thread(target=recognize_speech).start()

root = tk.Tk()
root.title("Voice Input Example")
root.geometry("300x150")

# Status label
status_label = tk.Label(root, text="Click 🎤 to speak", font=("Arial", 12))
status_label.pack(pady=10)

# Mic button
mic_button = tk.Button(
    root,
    text="🎤",
    font=("Arial", 24),
    bg="#7289DA",
    fg="white",
    relief=tk.FLAT,
    command=start_listening
)
mic_button.pack(pady=20)
'''

def start_window():
    root = tk.Tk()
    root.title("AI Companion")
    root.geometry("1000x800")
    root.configure(bg="#00FF00")

    chatbox = create_chatbox(root)
    entry = create_entry(root)

    def send():
        user_text = entry.get()
        if not user_text:
            return

        entry.delete(0, tk.END)
        chatbox.insert(tk.END, f"You: {user_text}\n")

        add_message("user", user_text)
        reply = ask_ai(user_text, SYSTEM_PROMPT, get_history())
        add_message("assistant", reply)

        chatbox.insert(tk.END, f"AI: {reply}\n\n")

    create_button(root, send)
    root.mainloop()



