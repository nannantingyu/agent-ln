# agent/memory.py

class Memory:
    def __init__(self):
        self.short = []
        self.long = []

    def add(self, item):
        self.short.append(item)

        if len(self.short) > 10:
            self.long.append(self.short)
            self.short = []

    def get_recent(self, n=5):
        return self.short[-n:]