import openai
import json

historique = []

openai.api_key = "METS_TA_CLE_ICI"

#To be repared :

def reponse_openai(message):
    global historique
    historique.append({"role": "user", "content": message})

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=historique
        )
        content = response['choices'][0]['message']['content']
        historique.append({"role": "assistant", "content": content})
        return content
    except Exception as e:
        print("Erreur OpenAI :", e)
        return "Erreur lors de la connexion à OpenAI."

def sauvegarde_historique():
    with open("historique.json", "w", encoding="utf-8") as f:
        json.dump(historique, f, ensure_ascii=False, indent=2)

def charger_historique():
    global historique
    try:
        with open("historique.json", "r", encoding="utf-8") as f:
            historique = json.load(f)
    except FileNotFoundError:
        historique = []
##