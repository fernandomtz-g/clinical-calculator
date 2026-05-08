from calculadora_clinica import calculate_bmi, calculate_bmr, calculate_dose
import pytest


# --- BMI ---

def test_bmi_normal():
    result = calculate_bmi(70, 1.75)
    assert result["bmi"] == 22.86
    assert result["category"] == "Normal"

def test_bmi_obese():
    result = calculate_bmi(100, 1.70)
    assert result["category"] == "Obesity grade 1"

def test_bmi_invalid_weight():
    with pytest.raises(ValueError):
        calculate_bmi(10, 1.75)

def test_bmi_invalid_height():
    with pytest.raises(ValueError):
        calculate_bmi(70, 0.5)


# --- BMR ---

def test_bmr_male():
    result = calculate_bmr(70, 1.75, 30, "male")
    assert result["bmr"] > 0
    assert result["sex"] == "male"

def test_bmr_female():
    result = calculate_bmr(60, 1.60, 25, "female")
    assert result["bmr"] > 0

def test_bmr_invalid_sex():
    with pytest.raises(ValueError):
        calculate_bmr(70, 1.75, 30, "other")

def test_bmr_invalid_age():
    with pytest.raises(ValueError):
        calculate_bmr(70, 1.75, 15, "male")


# --- Dose ---

def test_dose_basic():
    result = calculate_dose(70, 0.5)
    assert result["total_dose"] == 35.0

def test_dose_zero():
    with pytest.raises(ValueError):
        calculate_dose(70, 0)

def test_dose_negative():
    with pytest.raises(ValueError):
        calculate_dose(70, -1)