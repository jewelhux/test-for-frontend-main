class Counter:
    def __init__(self):
        self._counter = 0

    def get_count(self):
        return self._counter

    def increase_count(self):
        self._counter += 1

    def reset_count(self):
        self._counter = 0
