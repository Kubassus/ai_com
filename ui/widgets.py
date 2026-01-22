import tkinter as tk
from tkinter import scrolledtext

def create_chatbox(root):
    chatbox = scrolledtext.ScrolledText(root, width=60, height=20)
    chatbox.pack(padx=10, pady=10)
    return chatbox

def create_entry(root):
    entry = tk.Entry(root, width=50)
    entry.pack(side=tk.LEFT, padx=10, pady=10)
    return entry

def create_button(root, callback):
    button = tk.Button(root, text="Send", command=callback)
    button.pack(side=tk.RIGHT, padx=10)
    return button
