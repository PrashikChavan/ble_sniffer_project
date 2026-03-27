class Logger:
    def __init__(self, file_name, buffer_size=50):
        self.file_name = file_name
        self.buffer = []
        self.buffer_size = buffer_size

    def log(self, data):
        self.buffer.append(f"{data}\n")

        if len(self.buffer) >= self.buffer_size:
            self.flush()

    def flush(self):
        with open(self.file_name, "a") as f:
            f.writelines(self.buffer)
        self.buffer.clear()
