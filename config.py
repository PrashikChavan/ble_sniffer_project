def load_devices(file_path):
    with open(file_path) as f:
        return set(line.strip().upper() for line in f if line.strip())

