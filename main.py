from src.drone import Drone
from src.sensors import Sensor
from src.telemetry import Telemetry

drone = Drone("Drone1")
status = drone.get_status()

sensor = Sensor()
telemetry = Telemetry()
measurements = sensor.read_all()
drone.attitude = measurements["attitude"]
drone.speed = measurements["speed"]
drone.battery = measurements["battery"]
drone.temperature = measurements["temperature"]


print("DRONE TELEMETRY")
print("----------------")

for i in range(10):
    measurements = sensor.read_all()
    drone.attitude = measurements["attitude"]
    drone.speed = measurements["speed"]
    drone.battery = measurements["battery"]
    drone.temperature = measurements["temperature"]

    telemetry.log(measurements)

    print(f"\nMeasurement #{i + 1}:")
    print(drone.get_status())

print("\n10 measurements logged to telemetry.csv")