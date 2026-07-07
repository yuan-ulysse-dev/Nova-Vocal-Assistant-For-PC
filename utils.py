import os
import json
from datetime import datetime
import re
import unicodedata

mode_openai = False
user_input = None
def set_user_input(var):
    global user_input
    user_input = var

fin = [
    "Voulez-vous autre chose ?",
    "Puis-je faire autre chose ?",
    "Avez-vous une autre requête ?",
    "Je suis toujours là si besoin."
]

def normalize(text):
    if not isinstance(text, str):
        return ""
    text = unicodedata.normalize('NFD', text)
    text = text.encode('ascii', 'ignore').decode('utf-8')
    return re.sub(r'[^\w\s]', '', text.lower()).strip()

def basculer_mode():
    global mode_openai
    mode_openai = not mode_openai
    from gui import bouton_mode
    bouton_mode.config(text="ADVANCED SYSTEM: ON" if mode_openai else "ADVANCED SYSTEM: OFF")
    bouton_mode.config(bg='green' if mode_openai else "grey")
    bouton_mode.config(fg="light_green" if mode_openai else "white")

def sauvegarde(message_user, reponse_assistant, file = "historique.json"):
    from voice import speak
    from security import cryptage

    #Get Date of today (Format = YYYY-MM-DD)
    date_today = datetime.now().strftime("%Y-%m-%d")

    #default data
    default_data = {
        "configuration":{
            "user_name": "yuan",
            "password": cryptage("1234"), #1234 default password
            "assistant_name": "Nova"
        },
        "history":{}
    }

    #Charge file if existing
    if os.path.exists(file):
        with open(file, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                #in case the file is wrongly structured
                if "configuration" not in data or "history" not in data:
                    data = default_data
            except json.JSONDecodeError: 
                #If file is empty or corrupted or nothing else I don't know, Go back at 0
                speak("Erreur de docodage de la memoire. Memoire remise a zero")
                data = default_data
    else:
        data = default_data
    
    #Verify if date already exist. Else, create new instance
    if date_today not in data["history"]:
        data["history"][date_today] = []
    
    #Add new conversation in memory instance
    data["history"][date_today].append({"role": "user", "message": message_user})
    data["history"][date_today].append({"role": "assistant", "message": reponse_assistant})

    #Save all in memory instance 
    with open(file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def memoire(date, file = "historique.json"):
    from voice import speak
    #If file exist
    if not os.path.exists(file):
        speak("Je n'ai aucun historique de conversation enregistre pour le moment.")
        return 0

    #charge the json file
    with open(file, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            speak("Desole, le fichier d'historique est illisible ou corrompu.")
            return 0
    
    #Verify if date exist in memory
    if date not in data["history"]:
        speak(f"Je suis desole mais nous n'avons pas discuter a la date du {date}.")
        return 0
    
    #Extract the conversation from memory
    daily_message = data["history"][date]
    complete_discussion = ""

    for msg in daily_message:
        role = "Utilisateur" if msg["role"] == "user" else "Assistant"
        complete_discussion += f"{role} : {msg['message']}\n"
    return None

    #resume from AI

def assistant_name(file = "historique.json"):
    if os.path.exists(file):
        with open(file, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                return data["configuration"]["assistant_name"]
            except(json.JSONDecodeError, KeyError):
                pass

    return "Nova"

def user_name(file = "historique.json"):
    if os.path.exists(file):
        with open(file, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                return data["configuration"]["user_name"]
            except(json.JSONDecodeError, KeyError):
                pass

    return "yuan"

def password(file = "historique.json"):
    if os.path.exists(file):
        with open(file, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                return data["configuration"]["password"]
            except(json.JSONDecodeError, KeyError):
                pass

    return "none"

