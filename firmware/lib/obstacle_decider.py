class ObstacleDecider:
    SENSOR_ERROR = "SENSOR_HATASI"
    OVERHEAT = "ASIRI_ISINMA"
    STOP = "DUR"
    SLOW = "YAVAS"
    FORWARD = "ILERI"

    def __init__(self, stop_cm = 20, slow_cm = 50, max_temp = 45):
        if stop_cm >= slow_cm:
            raise ValueError("stop_cm, slow_cm degerinden kucuk olamaz")

        self.stop_cm = stop_cm
        self.slow_cm = slow_cm
        self.max_temp = max_temp

    def decide(self, distance, temp):
        if distance is None or temp is None:
            return self.SENSOR_ERROR
        elif temp > self.max_temp:
            return self.OVERHEAT
        elif distance < self.stop_cm:
            return self.STOP
        elif distance < self.slow_cm:
            return self.SLOW
        else:
            return self.FORWARD