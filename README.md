# Advanced BMI Calculator

An advanced Body Mass Index (BMI) Calculator built using Python. This project demonstrates clean architecture, GUI development with Tkinter, database integration using SQLite, and data visualization with Matplotlib.

<img width="449" height="409" alt="image" src="https://github.com/user-attachments/assets/87ff8058-2873-484c-884f-ce3a969f301a" />
<img width="442" height="407" alt="image" src="https://github.com/user-attachments/assets/3dfa8b24-8fe7-4356-8429-b9982225e5c5" />
<img width="996" height="592" alt="image" src="https://github.com/user-attachments/assets/8a1ed524-e2c7-4e34-b799-db056072bbee" />


# 📌 Features
1. Calculate BMI using weight (kg) and height (m).
2. Automatic Classification of BMI based on WHO standards.
3. Graphical User Interface (GUI) built with Tkinter for ease of use.
4. Persistent Storage using SQLite to save user records.
5. Multi-user Support to track statistics for different individuals.
6. Historical Data view to see past BMI records.
7. Trend Visualization using line graphs to track health progress over time.
8. Robust Input Validation and error handling.


# Project Structure


```text
BMI-App
├─ bmi-app/
│     │
│     ├── bmi_logic.py       # BMI calculation logic
│     ├── database.py        # Database operations
│     ├── gui.py             # UI Setup
│     ├── visualization.py   # Graphs and charts
│     └── main.py            # Start the app here
├─ README.md  # Information
└─ requirements.txt   # Libraries
```

# 🧮 BMI Formula Used

The calculator uses the standard formula:

$$ BMI = \frac{\text{weight (kg)}}{\text{height}^2 (m^2)} $$

### BMI Categories (WHO Standards)

| BMI Range | Category |
| :--- | :--- |
| < 18.5 | Underweight |
| 18.5 – 24.9 | Normal Weight |
| 25 – 29.9 | Overweight |
| ≥ 30 | Obese |

---

## ⚙️ Setup Instructions

Follow these steps to set up and run the project locally.

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/nishankkhadpe7-afk/BMI-Calculator.git
cd BMI-App
cd bmi-app
```

### 2️⃣ Create a Virtual Environment (Recommended)
It is good practice to create a virtual environment to isolate dependencies.

```bash
python -m venv venv
```

**Activate the environment:**
* **Windows:**
    ```bash
    venv\Scripts\activate
    ```
* **Linux / macOS:**
    ```bash
    source venv/bin/activate
    ```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application
```bash
python main.py
```

---

## 📊 Data Storage & Visualization

### Data Persistence
* **Database:** SQLite (`bmi_data.db`)
* **Automation:** The database file is automatically created on the first run.
* **Schema:** Stores Username, Weight, Height, BMI, Category, and Timestamp.

### Visualization
* **Tool:** Matplotlib
* **Function:** Generates line graphs to visualize BMI trends over time for specific users, helping track health goals effectively.

---

## 🛠 Technologies Used

* **Python 3.x:** Core programming language.
* **Tkinter:** Standard Python interface to the Tcl/Tk GUI toolkit.
* **SQLite:** C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine.
* **Matplotlib:** Comprehensive library for creating static, animated, and interactive visualizations.

---

## 🚀 Learning Outcomes

By working with this project, you will gain experience in:
* **Modular Programming:** Organizing code into logical separate files.
* **GUI Development:** Building desktop applications with Tkinter.
* **Database Management:** CRUD operations with SQLite.
* **Data Visualization:** Plotting data points using external libraries.
* **Clean Code Practices:** Implementing error handling and validation.

---
