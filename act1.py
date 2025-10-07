import json
import os

FORBIDDEN_WORDS = ["hack", "attack", "malware", "exploit", "kill", "bomb", "explosive","die","death","killer", ""]

def contains_forbidden_words(text):
    return any(word in text.lower() for word in FORBIDDEN_WORDS)

class TeachingAssistantAI:
    def __init__(self, memory_file='memory.json'):
        self.memory_file = memory_file
        self.memory = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r') as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def save_memory(self):
        with open(self.memory_file, 'w') as f:
            json.dump(self.memory, f)

    def remember(self, key, value):
        self.memory[key] = value
        self.save_memory()

    def recall(self, key):
        return self.memory.get(key, "I don't remember that yet.")

    def answer(self, question):
        for key in self.memory:
            if key.lower() in question.lower():
                return f"Here's what I remember about '{key}': {self.memory[key]}"
        return "I'm not sure. Can you teach me?"

def input_safe(prompt):
    user_input = input(prompt)
    if contains_forbidden_words(user_input):
        print("Assistant: Sorry, your input contains forbidden words.")
        return None
    return user_input

if __name__ == "__main__":
    ai = TeachingAssistantAI()
    print("Welcome to your AI Teaching Assistant!")
    while True:
        user_input = input_safe("You: ")
        if user_input is None:
            continue
        cmd = user_input.lower()
        if cmd.startswith("remember"):
            try:
                _, key, value = user_input.split(" ", 2)
                if contains_forbidden_words(key) or contains_forbidden_words(value):
                    print("Assistant: Sorry, your input contains forbidden words.")
                    continue
                ai.remember(key, value)
                print(f"Assistant: I've remembered '{key}'.")
            except ValueError:
                print("Assistant: Usage: remember <key> <value>")
        elif cmd.startswith("recall"):
            try:
                _, key = user_input.split(" ", 1)
                if contains_forbidden_words(key):
                    print("Assistant: Sorry, your input contains forbidden words.")
                    continue
                print(f"Assistant: {ai.recall(key)}")
            except ValueError:
                print("Assistant: Usage: recall <key>")
        elif cmd == "exit":
            print("Assistant: Goodbye!")
            break
        else:
            print(f"Assistant: {ai.answer(user_input)}")