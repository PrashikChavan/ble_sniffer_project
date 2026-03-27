from config import load_devices
from sniffer import start_sniffer
from parser import parse_line
from logger import Logger

INTERFACE = "nRF Sniffer for Bluetooth LE"
DEVICE_FILE = "devices.txt"
LOG_FILE = "ble_log.txt"

def main():
    macs = load_devices(DEVICE_FILE)
    print(f"Loaded {len(macs)} devices")

    process = start_sniffer(INTERFACE, macs)
    logger = Logger(LOG_FILE)

    try:
        for line in process.stdout:
            parsed = parse_line(line)

            if parsed:
                print(parsed)
                logger.log(parsed)

    except KeyboardInterrupt:
        print("Stopping...")

    finally:
        logger.flush()
        process.terminate()

if _name_ == "_main_":
    main()
