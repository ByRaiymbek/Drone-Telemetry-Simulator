from src.drone import Drone
from src.sensors import Sensor

drone = Drone("Drone1")
status = drone.get_status()

sensor = Sensor()
measurements = sensor.read_all()
drone.atitude = measurements["attitude"]
drone.speed = measurements["speed"]
drone.battery = measurements["battery"]
drone.temperature = measurements["temperature"]

print("DRONE TELEMETRY")
