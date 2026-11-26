from src.drone import Drone
from src.sensors import Sensor
from src.telemetry import Telemetry
from src.validator import TelemetryValidator

drone = Drone("Drone1")
status = drone.get_status()

sensor = Sensor()
telemetry = Telemetry()
validator = TelemetryValidator()
measurements = sensor.read_all()
drone.attitude = measurements["attitude"]
drone.speed = measurements["speed"]
drone.battery = measurements["battery"]
drone.temperature = measurements["temperature"]


print("DRONE TELEMETRY")
print("----------------")

for i in range(10):
    if validator.validate(measurements):
        measurements = sensor.read_all()
        drone.attitude = measurements["attitude"]
        drone.speed = measurements["speed"]
        drone.battery = measurements["battery"]
        drone.temperature = measurements["temperature"]

        telemetry.log(measurements)

        print(f"\nMeasurement #{i + 1}:")
        print("VALID DATA")
        print(drone.get_status())
    else: 
        errors = validator.get_errors(measurements)
        print(f"\nMeasurement #{i + 1}")
        print("INVALID DATA")
        
        for error in errors:
            print(f"Error: {error}")

print("\n10 measurements logged to telemetry.csv")