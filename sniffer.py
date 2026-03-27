import subprocess

def build_filter(mac_set):
    return " || ".join([f"btcommon.addr=={mac}" for mac in mac_set])

def start_sniffer(interface, mac_set):
    filter_exp = build_filter(mac_set)

    cmd = [
        "tshark",
        "-i", interface,
        "-Y", filter_exp,
        "-T", "fields",
        "-e", "btcommon.addr",
        "-e", "btcommon.rssi",
        "-e", "frame.time"
    ]

    return subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
