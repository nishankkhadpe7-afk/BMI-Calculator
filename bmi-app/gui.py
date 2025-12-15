import tkinter as tk
from tkinter import messagebox

from bmi_logic import calculate_bmi, classify_bmi
from database import insert_record
from visualization import show_bmi_trend


class BMIGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced BMI Calculator")
        self.root.geometry("360x300")

        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="Username").pack(pady=4)
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()

        tk.Label(self.root, text="Weight (kg)").pack(pady=4)
        self.weight_entry = tk.Entry(self.root)
        self.weight_entry.pack()

        tk.Label(self.root, text="Height (m)").pack(pady=4)
        self.height_entry = tk.Entry(self.root)
        self.height_entry.pack()

        tk.Button(self.root, text="Calculate BMI", command=self.calculate).pack(pady=10)
        tk.Button(self.root, text="View BMI Trend", command=self.show_trend).pack(pady=5)

        self.result_label = tk.Label(self.root, text="", font=("Arial", 11, "bold"))
        self.result_label.pack(pady=10)

    def calculate(self):
        try:
            username = self.username_entry.get().strip()
            weight = float(self.weight_entry.get())
            height = float(self.height_entry.get())

            if not username:
                raise ValueError("Username required.")

            if weight <= 0 or height <= 0:
                raise ValueError("Weight and height must be positive.")

            bmi = calculate_bmi(weight, height)
            category = classify_bmi(bmi)

            insert_record(username, weight, height, bmi, category)

            self.result_label.config(
                text=f"BMI: {bmi} ({category})"
            )

        except ValueError as e:
            messagebox.showerror("Input Error", str(e))

    def show_trend(self):
        username = self.username_entry.get().strip()
        if not username:
            messagebox.showwarning("Missing Username", "Enter username first.")
            return

        try:
            show_bmi_trend(username)
        except ValueError as e:
            messagebox.showinfo("No Data", str(e))
