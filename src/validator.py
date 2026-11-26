
import math
class TelemetryValidator:
    LIMIT = {
        "altitude": (0, 500), 
        "speed": (0, 50),
        "battery": (0, 100),
        "temperature": (-48, 85)
    }
        
    def is_valid_number(self,value):
        return (
            isinstance(value, (int, float)) 
            and not isinstance(value, bool)
            and not math.isinf(value)
        )
    
    def get_errors(self, measurements):
        errors = []
        for field, limits in self.LIMIT.items():
            if field not in measurements:
                errors.append(f"Missing field: {field}")
                continue

            value = measurements[field]
            if not self.is_valid_number(value):
                errors.append(f"Invalid value for {field}: {value}")
                continue

            min_limit, max_limit = limits
            if not (min_limit <= value <= max_limit):
                errors.append(
                    f"{field} must be between {min_limit} and {max_limit}"
                )

        return errors
    
    def validate(self, measurements):
        if not isinstance(measurements, dict):
            raise TypeError("Measurements must be a dictionary")
        
        errors = self.get_errors(measurements)
        return len(errors) == 0