# some_inheritance.py
class Engine:
    def start(self):
        print('Engine started')

    def stop(self):
        print('Engine stopped')

class ElectricEngine(Engine):  # Is-A Engine
    pass

class V8Engine(Engine):  # Is-A Engine
    pass

class Headlights:
    def lights_on(self):
        print('Lights are on')

    def lights_off(self):
        print('Lights are off')

class Car:
    engine_cls = Engine

    def __init__(self):
        self.engine = self.engine_cls()  # Has-A Engine
        self.headlights = Headlights()   # HAS-A Headlights

    def start(self):
        print(
            'Starting engine {0} for car {1}... Wroom, wroom!'.format(
                self.engine.__class__.__name__,
                self.__class__.__name__
            )
        )
        self.engine.start()
        self.headlights.lights_on()

    def stop(self):
        self.engine.stop()
        self.headlights.lights_off()

class RaceCar(Car):  # Is-A Car
    engine_cls = V8Engine

class CityCar(Car):  # Is-A Car
    engine_cls = ElectricEngine

class F1Car(RaceCar):  # Is-A RaceCar and Is-A Car
    pass

cars = [Car(), RaceCar(), CityCar(), F1Car()]
for car in cars:
    car.start()
