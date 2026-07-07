import datetime, os, webbrowser, sys, random, re
from requests import get
import wikipedia
from queue import Queue
from voice import speak, takecommand, ai_name
from utils import normalize, mode_openai, fin, basculer_mode
from openai_module import reponse_openai
command_queue = Queue()

wikipedia.set_lang("fr")
assist = ""

def command_loop():
    global assist, sauvegarde
    while True:
        try:
            command_raw = command_queue.get(timeout=1)
        except:
            continue

        command = normalize(command_raw)
        if not command or command == "none":
            continue

        if mode_openai:
            reponse = reponse_openai(command)
            assist += speak(reponse)

        elif "ouvre" in command and "youtube" in command:
            assist += speak("J'ouvre YouTube pour vous.")
            webbrowser.open("https://www.youtube.com")

        elif ("active" in command or "passe" in command)  and (("open" in command and "ai" in command) or ("avance" in command)):
            basculer_mode()
            assist += speak("Le mode openAI a bien ete activer avec success")

        elif "ouvre" in command and ("blocnote" in command or "notepad" in command):
            assist += speak("Ouverture du Bloc-notes.")
            os.system("notepad")

        elif "ouvre" in command and ("invite de commande" in command or "cmd" in command):
            assist += speak("Ouverture de l'invite de commandes.")
            os.system("start cmd")

        elif "ouvre" in command and "whatsapp" in command:
            assist += speak("Ouverture de WhatsApp Web.")
            webbrowser.open("https://web.whatsapp.com")

        elif "ouvre" in command and "tiktok" in command:
            webbrowser.open("https://www.tiktok.com")

        elif "ouvre" in command and "chatgpt" in command:
            webbrowser.open("https://chat.openai.com")

        elif re.search(r"(quelle heure|il est quelle heure)", command):
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            assist += speak(f"Il est actuellement {current_time}")

        elif "joue" in command and "musique" in command:
            music = r"C:\Users\MARKETMYX\Music\MEmu Music"
            songs = [s for s in os.listdir(music) if s.endswith(".mp3")]
            if songs:
                song = random.choice(songs)
                os.startfile(os.path.join(music, song))
                assist += speak("Je lance de la musique.")
            else:
                assist += speak("Vous n'avez pas de musique dans ce dossier.")

        elif "adresse ip" in command:
            ip = get('https://api.ipify.org').text
            assist += speak(f"Votre adresse IP est {ip}")

        elif "wikipedia" in command:
            assist += speak("Recherche sur Wikipedia... ")
            command = command.replace("wikipedia", "").strip()
            try:
                results = wikipedia.summary(command, sentences=2)
                assist += speak("D'après Wikipedia, ")
                assist += speak(results)
            except Exception:
                assist += speak("Je n'ai pas trouvé d'article a ce sujet.")

        elif "cherche" in command or "recherche" in command:
            query = command.replace("cherche", "").replace("recherche", "").strip()
            assist += speak(f"Voici ce que j'ai trouvé pour {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")

        elif "date" in command and "aujourd" in command:
            date = datetime.datetime.now().strftime("%A %d %B %Y")
            assist += speak(f"Aujourd'hui, nous sommes le {date}")

        elif "note" in command or "prends une note" in command:
            from utils import sauvegarde
            assist += speak("D'accord. Que dois-je noter ? ")
            sauvegarde(command, assist)
            assist = ""
            command = takecommand()
            with open("notes.txt", "a", encoding="utf-8") as f:
                f.write(f"{datetime.datetime.now()} - {command}\n")
            assist += speak("Note enregistrée.")

        elif "desactive toi" in command or "ferme-toi" in command:
            assist += speak("Merci de m'avoir utilisée, à bientôt.")
            sys.exit()

        elif "toi" in command:
            assist += speak(f"Mon nom est {ai_name}, assistante vocale développée par Yuan pour l'aider dans ses tâches quotidiennes.")

        else:
            assist += speak("Commande non reconnue.")

        speak(random.choice(fin))
        sauvegarde(command, assist)
        command_queue.task_done()
