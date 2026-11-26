from src.validator import TelemetryValidator


def test_validate():
    validator = TelemetryValidator()
    data = {
    "altitude": -20,
    "speed": 20,
    "battery": 90,
    "temperature": 25
}

    original = data.copy()

    assert validator.validate(data) is False
    assert data == original