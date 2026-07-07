import json
import os
from voice import speak, takecommand
import hashlib

def access():
    from utils import password, user_name

    speak("Attention, Un access aux donnees interne a ete detecter! Veillez vous identifier!")
    user = ""
    key = ""
    while user_name() not in user:
        user = takecommand()
        if "Annulation" in user:
            speak("Success de Annulation de la demande.")
            return 0
        elif user_name() not in user:
            speak("Aucun utilisateur n'as ete enregistrer a ce nom, veiller reessayer ou dites 'Annulation' pour annuler la demande d'access")

    if password() == "none":
        return 1

    speak("Veiller entrer le mot de passe!")
    while password() not in key:
        key = takecommand()
        if "Annulation" in key:
            speak("Success de Annulation de la demande.")
            return 0
        elif password() not in key:
            speak("Erreur de mot de passe, veillez reessayer ou dites 'Annulation' pour annuler la demande d'access")
    return 1

def cryptage(word):
    #text to bytes after to SHA-256
    word_bytes = word.encode('utf-8')
    hash_object = hashlib.sha256(word_bytes)

    #return the crypted word
    return hash_object.hexdigest()

def password_verification(word, file = "historique.json"):
    if not os.path.exists(file):
        return False

    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    hash_stored = data["configuration"]["password"]
    hash_entered = cryptage(word)

    if hash_stored == hash_entered:
        print("Access granted!")
        return True
    else:
        print("Access denied!")
        return False