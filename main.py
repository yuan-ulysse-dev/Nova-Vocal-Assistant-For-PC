import threading
from gui import start_gui
from commands import command_loop
from voice import wish
from utils import sauvegarde

if __name__ == "__main__":
    threading.Thread(target=command_loop, daemon=True).start()
    wish()
    start_gui()
