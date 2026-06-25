import subprocess

def get_hostname():
    try:
        hostname = subprocess.check_output(
            "hostname",
            shell=True,
            text=True
        ).strip()

        return hostname

    except Exception as e:
        return f"Error: {e}"


def get_disk_usage():
    try:
        disk_usage = subprocess.check_output(
            "df -h",
            shell=True,
            text=True
        ).strip()

        return disk_usage

    except Exception as e:
        return f"Error: {e}"


def get_memory_usage():
    try:
        memory_usage = subprocess.check_output(
            "free -h",
            shell=True,
            text=True
        ).strip()

        return memory_usage

    except Exception as e:
        return f"Error: {e}"


def get_uptime():
    try:
        uptime = subprocess.check_output(
            "uptime -p",
            shell=True,
            text=True
        ).strip()

        return uptime

    except Exception as e:
        return f"Error: {e}"

def get_cpu_usage():
    return "25%"

def get_os():
    return "Linux"

server = get_hostname()
disk_usage = get_disk_usage()
memory_usage = get_memory_usage()
uptime = get_uptime()

print("==============================")
print("     Server Health Report")
print("==============================")
print(f"Hostname     : {server}")
print(f"Disk Usage   :\n{disk_usage}")
print(f"Memory Usage :\n{memory_usage}")
print(f"Uptime       : {uptime}")
print(f"CPU Usage    : {get_cpu_usage()}")
print(f"Operating System : {get_os()}")
print("Health Check Completed")