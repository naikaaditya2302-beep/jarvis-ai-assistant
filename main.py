import speech_recognition as sr
import webbrowser
import pyttsx3
import datetime

# Initialize
recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=5
        )

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        speak("Internet connection is required.")
        return ""


def execute_command(command):

    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")

    elif "open chatgpt" in command:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    elif "search" in command:
        query = command.replace("search", "").strip()

        if query:
            speak(f"Searching for {query}")
            webbrowser.open(
                f"https://www.google.com/search?q={query}"
            )
        else:
            speak("What should I search?")

    elif "exit" in command or "stop" in command or "bye" in command:
        speak("Goodbye Sir.")
        exit()

    else:
        speak("Sorry, I didn't understand that.")


if __name__ == "__main__":

    speak("Initializing Jarvis")
    speak("Say Jarvis to wake me up.")

    while True:

        wake_word = listen()

        if "jarvis" in wake_word:

            speak("Yes Sir. How can I help you?")

            command = listen()

            if command:
                execute_command(command)