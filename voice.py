import pyttsx3
import speech_recognition as sr
import random
import datetime
from utils import assistant_name

ai_name = assistant_name()

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 150)
engine.setProperty('volume', 1)

erreurs = [
    "Je n'ai pas compris, pouvez-vous répéter ?",
    "Désolé, je n'ai pas saisi.",
    "Pouvez-vous reformuler s'il vous plaît ?",
    "Pouvez-vous répéter s'il vous plaît ?",
    "Erreur de comprehension !"
]

def speak(audio):
    engine.say(audio)
    print(ai_name, ":", audio)
    engine.runAndWait()
    return audio

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Écoute...")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=7)
        except sr.WaitTimeoutError:
            speak("Je n'ai rien entendu.")
            return "none"

    try:
        print("Reconnaissance...")
        command = r.recognize_google(audio, language='fr-FR')
        print(f"Utilisateur : {command}")
    except Exception:
        speak(random.choice(erreurs))
        return "none"
    return command

def wish():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour <= 12:
        speak("Bonjour")
    elif hour > 12 and hour < 18:
        speak("Bon après-midi")
    else:
        speak("Bonsoir")
    speak(f"Mon nom est {ai_name}. Dites-moi comment puis-je vous aider.")
