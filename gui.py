from tkinter import *
import threading
from voice import takecommand
from commands import command_queue
from utils import basculer_mode, user_input

global bouton_mode

def start_gui():
    def start_listening():
        threading.Thread(target=listen_command, daemon=True).start()

    def listen_command():
        set_user_input("Écoute en cours...")
        command = takecommand()
        if command == "none":
            set_user_input("Je n'ai rien entendu.")
        else:
            set_user_input(f"Vous : {command}")
            command_queue.put(command)

    nova = Tk()
    nova.title("Nova")
    nova.minsize(525, 350)
    nova.maxsize(530, 355)
    nova.iconbitmap("logo.ico")
    nova.config(bg='#2C003E')

    from utils import set_user_input
    set_user_input(StringVar())

    title = Label(nova, text="Nova", font=("Orbitron", 20), bg='#2C003E', fg='violet')
    title.pack(pady=10)

    input_label = Label(nova, textvariable=user_input, wraplength=350, bg='#2C003E', fg='White', font=("Orbitron", 12))
    input_label.pack(pady=10)

    listen_button = Button(nova, text="🎤 Écouter", command=start_listening, font=("Orbitron", 12), bg='Violet', fg='white')
    listen_button.pack(pady=1, padx=10, expand=1)


    bouton_mode = Button(nova, text="ADVANCED SYSTEM: OFF", command=basculer_mode, font=("Orbitron", 12), bg='gray', fg='white')
    bouton_mode.pack(pady=10)

    nova.mainloop()


