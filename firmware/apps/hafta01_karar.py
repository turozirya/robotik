import sys
sys.path.append("lib")
from sensor import Sensor
from obstacle_decider import ObstacleDecider

class DistanceTestSource:

    def __init__(self, value=200):
        self._value = value    

    def __call__(self):        
        value = self._value
        self._value -= 4        
        return value


temp_sensor = Sensor("sicaklik", "C", -10, 50, noise=0.5)
distance_sensor = Sensor("mesafe", "cm", 2, 400, noise=2)

decider = ObstacleDecider()
decisions = {}
temperatures = []
distances = []
temp_sensor_error = 0
distance_sensor_error = 0

for _ in range(50):
    temp = temp_sensor.read()
    distance = distance_sensor.read()   

    if temp is None : 
       temp_sensor_error += 1 
    else: 
        temperatures.append(temp)   
    
    if distance is None:
        distance_sensor_error += 1        
    else:
        distances.append(distance)
             
    decision = decider.decide(distance,temp)

    decisions[decision] = decisions.get(decision,0) + 1

print("========== 50 OKUMA RAPORU ==========")
print()
for karar, sayi in decisions.items():
    print(f"{karar}: {sayi}",end="\t")
print()
print()
print(f"Mesafe\t\t "
      f"min: {round(min(distances),2)} cm\t "
      f"max: {round(max(distances),2)} cm \t "
      f"ort: {round(sum(distances)/len(distances),2)} cm")

print(f"Sicaklik\t "
      f"min: {round(min(temperatures),2)} \u00b0C\t "
      f"max: {round(max(temperatures),2)} \u00b0C \t "
      f"ort: {round(sum(temperatures)/len(temperatures),2)} \u00b0C")

print(f"Sensor Hatalari\t "
      f"mesafe: {distance_sensor_error} \t "
      f"Sicaklik: {temp_sensor_error} \t ")


test_distance_sensor = Sensor("mesafe", "cm", 2, 400, noise=0,source=DistanceTestSource())

print()
for _ in range(50):
    distance = test_distance_sensor.read()
    print(decider.decide(distance,30))