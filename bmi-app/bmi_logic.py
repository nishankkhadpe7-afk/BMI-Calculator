def calculate_bmi(weight: float, height: float) -> float:
    """
    Calculate BMI using the formula:
    BMI = weight (kg) / height^2 (m)
    """
    return round(weight / (height ** 2), 2)


def classify_bmi(bmi: float) -> str:
    """
    Classify BMI according to WHO standards
    """
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"
