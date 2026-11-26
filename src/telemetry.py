import csv
import os
from datetime import datetime
from pathlib import Path


class Telemetry:
    def __init__(self, filename="data/telemetry.csv"):
        self.filename = Path(filename)

        with open(
            self.filename,
            mode="w",
            newline="",
            encoding="utf-8",
        ) as file:
        
            writer = csv.writer(file)

            writer.writerow(
                ["timestamp", "attitude", "speed", "battery", "temperature"]
            )

    def log(self, measurements):
        timestamp = datetime.now().isoformat(timespec="seconds")

        
        with open(
            self.filename,
            mode="a",
            newline="",
            encoding="utf-8",
        ) as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    timestamp,
                    measurements["attitude"],
                    measurements["speed"],
                    measurements["battery"],
                    measurements["temperature"],
                ]
            )

    def log_multiple(self, measurements_list):
        for measurements in measurements_list:
            self.log(measurements)