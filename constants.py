MINEFORT_API = "https://minefort.com/api/v1"
REQUEST_TIMEOUT_MS = 30000
COOLDOWN_MS = 30000

COMMANDS = {
    "START": "!start",
    "SET_COOKIE": "!setcookie",
    "COOKIE_STATUS": "!cookiestatus",
}

MESSAGES = {
    "SERVER_START_SUCCESS": "✅ Server is starting!",
    "SERVER_START_FAILURE": "❌ Failed to start server.",
    "SERVER_WAKE_SUCCESS": "✅ Server is waking up!",
    "SERVER_WAKE_FAILURE": "❌ Failed to wake server.",
    "SERVER_SLEEP_SUCCESS": "✅ Server is sleeping!",
    "SERVER_SLEEP_FAILURE": "❌ Failed to sleep server.",
    "SERVER_RESTART_SUCCESS": "✅ Server is restarting!",
    "SERVER_RESTART_FAILURE": "❌ Failed to restart server.",
    "SERVER_STOP_SUCCESS": "✅ Server is stopping!",
    "SERVER_STOP_FAILURE": "❌ Failed to stop server.",
    "SERVER_GET_ALL_SUCCESS": "✅ Successfully retrieved all servers!",
    "SERVER_GET_ALL_FAILURE": "❌ Failed to retrieve all servers.",
    "SERVER_GET_ALL_EMPTY": "❌ No servers found.",
    "NOT_VALID_OPTION": "❌ Not a valid option.",
    "TIME_OUT_OPTION": "⏱️ Waktu habis, slowhand bgt jirlah.",
}

def url_wake(workload_id: str) -> str:
    return f"{MINEFORT_API}/workloads/{workload_id}/wake"

def url_start(workload_id: str) -> str:
    return f"{MINEFORT_API}/workloads/{workload_id}/start"

def url_sleep(workload_id: str) -> str:
    return f"{MINEFORT_API}/workloads/{workload_id}/sleep"

def url_stop(workload_id: str) -> str:
    return f"{MINEFORT_API}/workloads/{workload_id}/stop"

def url_restart(workload_id: str) -> str:
    return f"{MINEFORT_API}/workloads/{workload_id}/restart"

def url_get_all() -> str:
    return f"{MINEFORT_API}/workloads"

wn = {"ws": "gw pengen cipok dan genjod winsen"}   