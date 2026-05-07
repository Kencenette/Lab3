import Lab2.bmi as bmi

def test_bmi_normal_weight():
    result = bmi.calculate_bmi(height=1.73, weight=57)  # BMI ≈ 19.04
    assert result == (0, "Normal Weight")
 
def test_bmi_over_weight():
    result = bmi.calculate_bmi(height=1.70, weight=80)  # BMI ≈ 27.68
    assert result == (1, "Over Weight")
 
def test_bmi_under_weight():
    result = bmi.calculate_bmi(height=1.75, weight=50)  # BMI ≈ 16.33
    assert result == (-1, "Under Weight")
