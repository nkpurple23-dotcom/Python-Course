from abc import ABC, abstractmethod
class SmartDevice(ABC):
    def show_device(self,name):
        print("Device Name:", name)
    @abstractmethod
    def turn_on(self):
        pass
class SmartLight(SmartDevice):
    def turn_on(self):
        print("Smart Light is now ON.")
class SmartFan(SmartDevice):
    def turn_on(self):
        print("Smart Fan is now ON.")
class SmartSpeaker(SmartDevice):
     def turn_on(self):
        print("Smart Speaker is now ON.")
light=SmartLight()
fan=SmartFan()
speaker=SmartSpeaker()
light.show_device("Living Room Light")
light.turn_on()
fan.show_device("Bedroom Fan")
fan.turn_on()
speaker.show_device("Music Speaker")
speaker.turn_on()
class SecurityCam:
    def check_status(self):
        print("Security Camera is recording.")
class DoorLock:
    def check_status(self):
        print("Door lock is secure.")
devices=[SecurityCam(),DoorLock()]
print("---Smart Device Status---")
for device in devices:
    device.check_status()