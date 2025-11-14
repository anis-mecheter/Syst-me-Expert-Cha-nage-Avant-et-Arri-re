from tkinter import Tk
from ui_class import UI
from db_class import DBManager
from reasoning_class import InferenceEngine


# la fonction principale
def main():
    root = Tk()
    ui = UI(root)
    db = DBManager()
    engine = InferenceEngine(db, ui)

    def execute():
        if ui.radio_var.get() == "Avant":
            engine.chainage_avant() # Appel chainage_avant()
        else:
            engine.chainage_arriere() # Appel chainage_arriere()

    ui.bind_execute(execute)
    root.mainloop()

if __name__ == "__main__":
    main()
