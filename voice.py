
import pyttsx3

def speak_answer(text):
    print("\nAgent is reading the answer...")

    engine = pyttsx3.init()
    engine.setProperty("rate", 150)

    engine.say(text)
    engine.runAndWait()
    engine.stop()
