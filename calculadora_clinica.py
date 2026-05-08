def _validate_range(value, min_val, max_val, label, unit):
    """Validates that a numeric value falls within an accepted clinical range."""
    if value < min_val or value > max_val:
        raise ValueError(f"{label} must be between {min_val} and {max_val} {unit}")
    
def calculate_bmi(weight_kg, height_m):
    _validate_range(weight_kg, 30, 300, "Weight", "kg")
    _validate_range(height_m, 1.3, 2.5, "Height", "m")

    bmi = weight_kg / height_m ** 2

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    elif bmi < 35:
        category = "Obesity grade 1"
    elif bmi < 40:
        category = "Obesity grade 2"
    else:
        category = "Obesity grade 3"

    return {"bmi": round(bmi, 2), "category": category}


def calculate_bmr(weight_kg, height_m, age, sex):
    _validate_range(weight_kg, 30, 300, "Weight", "kg")
    _validate_range(height_m, 1.3, 2.5, "Height", "m")
    _validate_range(age, 18, 120, "Age", "years")

    if sex not in ["male", "female"]:
        raise ValueError("Sex must be 'male' or 'female'")

    height_cm = height_m * 100

    if sex == "male":
        bmr = 66.5 + (13.75 * weight_kg) + (5.003 * height_cm) - (6.755 * age)
    else:
        bmr = 655.1 + (9.563 * weight_kg) + (1.850 * height_cm) - (4.676 * age)

    return {"bmr": round(bmr, 1), "sex": sex, "age": age}


def calculate_dose(weight_kg, dose_per_kg):
    _validate_range(weight_kg, 30, 300, "Weight", "kg")

    if dose_per_kg <= 0:
        raise ValueError("Dose per kg must be a positive number")

    total_dose = weight_kg * dose_per_kg

    return {
        "total_dose": round(total_dose, 3),
        "weight_kg": weight_kg,
        "dose_per_kg": dose_per_kg
    }