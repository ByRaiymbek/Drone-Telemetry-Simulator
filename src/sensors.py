import random

class Sensor:
    def read_attitude(self):
        return round(random.uniform(0, 100), 2)

    def read_speed(self):
        return round(random.uniform(0, 20), 2)
    
    def read_battery(self):
        return round(random.uniform(70, 100), 2)
    
    def read_temperature(self):
        return round(random.uniform(20, 45), 2)
    
    def read_all(self):
        return {
            "attitude": self.read_attitude(),
            "speed": self.read_speed(),
            "battery": self.read_battery(),
            "temperature": self.read_temperature()
        }

    
    