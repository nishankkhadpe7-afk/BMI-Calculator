import tkinter as tk
from database import init_db
from gui import BMIGUI


def main():
    init_db()

    root = tk.Tk()
    app = BMIGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
