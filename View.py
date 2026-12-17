import tkinter as tk
import tkinter.ttk as ttk
import tkinter.filedialog as filedialog
import tkinter.messagebox as messagebox
import Model


class MainWindow(tk.Tk):
    """
    Main GUI and Controller class for Molle-Draw.
    Handles layout, rendering, user events, dialogs, and calls Model.MolEngine.
    """

    def __init__(self):
        super().__init__()
        
        self.Model = Model.MolEngine()
        self.geometry("1080x680")
        self.minsize(820, 540)
        self.resizable(True, True)
        
################################################
# temporary for testing the UI in place 
if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()