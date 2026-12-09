class Memory:
    def __init__(self):
        self.size = 256
        self.cells = [0] * self.size

    def is_valid_address(self, address):
        return isinstance(address, int) and 0 <= address < self.size

    def is_valid_value(self, value):
        return isinstance(value, int) and 0 <= value <= 255

    def read(self, address):
        if not self.is_valid_address(address):
            raise ValueError("Invalid memory address")

        return self.cells[address]

    def write(self, address, value):
        if not self.is_valid_address(address):
            raise ValueError("Invalid memory address")

        if not self.is_valid_value(value):
            raise ValueError("Invalid memory value")

        self.cells[address] = value

    def reset(self):
        for i in range(self.size):
            self.cells[i] = 0