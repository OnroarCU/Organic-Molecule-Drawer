import tkinter as tk
import View

def main():
    """
    initilizes  MolEngine, MainWindow
    launches tool's UI.
    """
    root = tk.Tk()
    root.withdraw()
    
    app = View.MainWindow()
    app.mainloop()
    
if __name__ == "__main__":
    main()