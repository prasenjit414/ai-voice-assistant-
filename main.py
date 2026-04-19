import pyttsx3
import speech_recognition as sr
import webbrowser
import os
from openai import OpenAI

# OpenAI setup
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    r.pause_threshold = 1
    r.energy_threshold = 300

    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = r.listen(source, timeout=4, phrase_time_limit=6)
        except:
            return ""

    try:
        command = r.recognize_google(audio, language="en-IN")
        print("You said:", command)
        return command.lower()
    except:
        return ""

def ask_ai(prompt):
    try:
        response = client.responses.create(
            model="gpt-5-mini",
            input=prompt
        )
        return response.output[0].content[0].text
    except Exception as e:
        print("AI Error:", e)
        return "Sorry, I am not able to answer right now"

def run_assistant():
    speak("AI voice assistant started")

    while True:
        command = take_command()

        if command == "":
            continue

        # Exit
        if "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

        # Websites
        elif "youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "linkedin" in command:
            speak("Opening LinkedIn")
            webbrowser.open("https://www.linkedin.com")

        elif "github" in command:
            speak("Opening GitHub")
            webbrowser.open("https://www.github.com")

        elif "instagram" in command:
            speak("Opening Instagram")
            webbrowser.open("https://www.instagram.com")

        elif "classroom" in command:
            speak("Opening Google Classroom")
            webbrowser.open("https://classroom.google.com")

        # Google search
        elif "search" in command:
            speak("What should I search?")
            query = take_command()
            if query:
                webbrowser.open(f"https://www.google.com/search?q={query}")

        # YouTube play
        elif "play" in command:
            speak("What should I play?")
            song = take_command()
            if song:
                webbrowser.open(f"https://www.youtube.com/results?search_query={song}")

        # AI conversation (default)
        else:
            reply = ask_ai(command)
            speak(reply)

if __name__ == "__main__":
    run_assistant()