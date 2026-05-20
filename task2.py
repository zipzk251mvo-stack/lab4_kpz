class CommandCentre:
    def __init__(self):
        self.runways = []
        self.aircrafts = []

    def register_runway(self, runway):
        self.runways.append(runway)

    def register_aircraft(self, aircraft):
        self.aircrafts.append(aircraft)

    def request_landing(self, aircraft):
        for runway in self.runways:
            if not runway.is_busy:
                runway.is_busy = True
                print("Command Centre: Runway is free. Landing granted for " + aircraft.name)
                return True
        print("Command Centre: All runways are busy. Denied for " + aircraft.name)
        return False

    def notify_takeoff(self, runway):
        runway.is_busy = False
        print("Command Centre: Runway is now free.")


class Aircraft:
    def __init__(self, name, mediator):
        self.name = name
        self.mediator = mediator
        self.mediator.register_aircraft(self)

    def land(self):
        print(self.name + " requests landing...")
        self.mediator.request_landing(self)


class Runway:
    def __init__(self, mediator):
        self.is_busy = False
        self.mediator = mediator
        self.mediator.register_runway(self)

    def release_runway(self):
        self.mediator.notify_takeoff(self)


if __name__ == "__main__":
    center = CommandCentre()

    runway1 = Runway(center)
    plane1 = Aircraft("Boeing-737", center)
    plane2 = Aircraft("Airbus-A320", center)

    plane1.land()
    plane2.land()

    print("\nPlane 1 leaves the runway...")
    runway1.release_runway()

    print("\nPlane 2 tries to land again...")
    plane2.land()