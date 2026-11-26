class Drone:
    def __init__(self, name):
        self.name = name
        self.atitude = 0
        self.speed = 0
        self.battery = 100.0
        self.temperature = 25.0

    def get_status(self):
        return {
            "name": self.name,
            "atitude": self.atitude,
            "speed": self.speed,
            "battery": self.battery,
            "temperature": self.temperature
        }