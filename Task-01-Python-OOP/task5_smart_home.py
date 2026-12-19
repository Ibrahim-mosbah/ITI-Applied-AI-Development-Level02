from abc import ABC, abstractmethod


class Device(ABC):
    def __init__(self, name):
        self.name = name
        self._on = False

    def toggle(self):
        self._on = not self._on

    def is_on(self):
        return self._on

    @abstractmethod
    def status(self):
        pass


class Light(Device):
    def __init__(self, name, brightness):
        super().__init__(name)
        self.brightness = brightness

    def status(self):
        if self._on:
            return f"{self.name}: ON ({self.brightness}%)"
        return f"{self.name}: OFF"


class AC(Device):
    def __init__(self, name, temperature):
        super().__init__(name)
        self.temperature = temperature

    def status(self):
        if self._on:
            return f"{self.name}: ON ({self.temperature}C)"
        return f"{self.name}: OFF"


if __name__ == '__main__':
    devices = [Light('Bedroom', 80), AC('Hall', 22), Light('Kitchen', 100), AC('Office', 18)]

    devices[0].toggle()
    devices[1].toggle()
    devices[3].toggle()

    on_devices = list(filter(lambda d: d.is_on(), devices))

    for d in on_devices:
        print(d.status())

    print(f"ON devices = {len(on_devices)}")
