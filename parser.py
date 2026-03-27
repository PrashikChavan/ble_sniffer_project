def parse_line(line):
    try:
        parts = line.decode().strip().split("\t")

        return {
            "mac": parts[0] if len(parts) > 0 else "N/A",
            "rssi": parts[1] if len(parts) > 1 else "N/A",
            "time": parts[2] if len(parts) > 2 else "N/A"
        }
    except:
        return None
