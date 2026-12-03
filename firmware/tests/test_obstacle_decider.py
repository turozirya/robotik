import sys
sys.path.append("lib")
from obstacle_decider import ObstacleDecider
from runner import run_tests

CASES = [
    # (mesafe, sicaklik, beklenen)
    (None, 25, ObstacleDecider.SENSOR_ERROR),
    (100, None, ObstacleDecider.SENSOR_ERROR),
    (None, 60, ObstacleDecider.SENSOR_ERROR),
    (10, 60, ObstacleDecider.OVERHEAT),
    (0, 25, ObstacleDecider.STOP),
    (19.9, 25, ObstacleDecider.STOP),
    (20, 25, ObstacleDecider.SLOW),
    (49.9, 25, ObstacleDecider.SLOW),
    (50, 25, ObstacleDecider.FORWARD),
    (300, 45, ObstacleDecider.FORWARD),
    (300, 45.1, ObstacleDecider.OVERHEAT),
]

def test_decision_table():
    decider = ObstacleDecider()
    errors = []
    for distance, temp, expected in CASES:
        actual = decider.decide(distance, temp)
        
        if actual != expected:            
            errors.append(f"Test basarisiz: distance={distance} temp={temp}, beklenen={expected},gelen={actual}")
    
    if len(errors) > 0 :
        mesaj = "\n\t*".join(errors)
        assert False, f"\n\t*{mesaj}"
    
def test_invalid_thresholds():
    try:
        ObstacleDecider(stop_cm = 50, slow_cm = 20)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Gecersiz esiklerde ValueError bekleniyordu."
        )
    
    try:
        ObstacleDecider(stop_cm = 20, slow_cm = 20)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Gecersiz esiklerde ValueError bekleniyordu."
        )

def test_custom_thresholds():
    decider = ObstacleDecider(stop_cm = 10, slow_cm = 30)

    actual = decider.decide(15, 25)

    assert actual == ObstacleDecider.SLOW, (
        f"15 cm icin SLOW bekleniyordu, gelen: {actual}"
    )

TESTS = [
    test_decision_table,
    test_invalid_thresholds,
    test_custom_thresholds
]

if __name__ == "__main__":
    run_tests(TESTS)