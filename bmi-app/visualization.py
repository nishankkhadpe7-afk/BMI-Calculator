import matplotlib.pyplot as plt
from database import fetch_user_history


def show_bmi_trend(username):
    data = fetch_user_history(username)

    if not data:
        raise ValueError("No data available for this user.")

    dates = [row[0] for row in data]
    bmis = [row[1] for row in data]

    plt.figure(figsize=(8, 4))
    plt.plot(dates, bmis, marker='o')
    plt.xlabel("Date")
    plt.ylabel("BMI")
    plt.title(f"BMI Trend for {username}")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()
