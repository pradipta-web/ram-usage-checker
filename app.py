import psutil
import time
import os
from datetime import datetime


RAM_WARNING_LIMIT = 80


def format_bytes(size):
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"

        size /= 1024

    return f"{size:.2f} PB"


def get_ram_info():
    return psutil.virtual_memory()


def display_ram():
    ram = get_ram_info()

    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 55)
    print("             PYTHON RAM USAGE CHECKER")
    print("=" * 55)

    print("\nRAM INFORMATION")
    print("-" * 55)

    print(f"Total RAM     : {format_bytes(ram.total)}")
    print(f"Used RAM      : {format_bytes(ram.used)}")
    print(f"Available RAM : {format_bytes(ram.available)}")
    print(f"Free RAM      : {format_bytes(ram.free)}")

    print("\nRAM USAGE")
    print("-" * 55)

    print(f"Usage         : {ram.percent}%")

    bar_length = 30
    filled = int(bar_length * ram.percent / 100)

    progress_bar = "#" * filled + "-" * (bar_length - filled)

    print(f"[{progress_bar}] {ram.percent}%")

    print("\nMEMORY STATUS")
    print("-" * 55)

    if ram.percent >= RAM_WARNING_LIMIT:
        print("WARNING: RAM usage is high!")
    else:
        print("RAM usage is normal.")

    print("\nMONITORING INFORMATION")
    print("-" * 55)

    print(f"Last Updated : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Refresh Rate : 2 seconds")

    print("\n" + "=" * 55)
    print("Press CTRL+C to stop monitoring.")


def monitor_ram():
    try:
        while True:
            display_ram()
            time.sleep(2)

    except KeyboardInterrupt:
        print("\n\nRAM monitoring stopped.")


if __name__ == "__main__":
    monitor_ram()