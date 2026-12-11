
from gpiozero import MotionSensor
from time import sleep

pir = MotionSensor(17)

print("PIR test started")
print("Waiting for sensor...")

try:
    while True:
        if pir.motion_detected:
            print("MOTION DETECTED!")
        else:
            print("NO MOTION")

        sleep(1)

except KeyboardInterrupt:
    print("Test stopped")

finally:
    pir.close()
