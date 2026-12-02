import asyncio
import json
import re
from curl_cffi import requests as cffi_requests

from config import MINEFORT_COOKIE
from constants import MESSAGES, url_wake, url_start, url_sleep, url_stop, url_restart, url_get_all
from interface import RequestResult, Workload

HEADERS = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.8",
    "priority": "u=1, i",
    "referer": "https://minefort.com/dashboard",
    "sec-ch-ua": '"Chromium";v="158", "Not.A/Brand";v="24", "Brave";v="158"',
    "sec-ch-ua-arch": '"x86"',
    "sec-ch-ua-bitness": '"64"',
    "sec-ch-ua-full-version-list": '"Chromium";v="158.0.0.0", "Not.A/Brand";v="24.0.0.0", "Brave";v="158.0.0.0"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-model": '""',
    "sec-ch-ua-platform": '"Windows"',
    "sec-ch-ua-platform-version": '"19.0.0"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "sec-gpc": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
    "cookie": MINEFORT_COOKIE,
}   

async def make_request(url: str, method: str = "POST", success_msg: str = "", failure_msg: str = "") -> RequestResult:
    def _sync():
        if method == "GET":
            return cffi_requests.get(url, headers=HEADERS, impersonate="chrome", timeout=30)
        return cffi_requests.post(url, headers=HEADERS, impersonate="chrome", timeout=30)

    try:
        resp = await asyncio.to_thread(_sync)
        status, body = resp.status_code, resp.text
    except Exception as e:
        return RequestResult("❌ Could not reach Minefort (network error).", 0, str(e))

    return _check_response(success_msg, failure_msg, status, body)


def parse_workloads(body: str) -> list[Workload]:
    trimmed = body.strip()
    if not trimmed:
        return []
    if re.match(r"^(<!doctype html|<html)", trimmed, re.I):
        print("Cloudflare blocked the request (HTML returned).")
        return []
    try:
        data = json.loads(trimmed)
        items = data.get("data", {}).get("workloads", [])
        return [Workload.from_dict(w) for w in items]   
    except (json.JSONDecodeError, TypeError) as e:
        print(f"Invalid JSON from Minefort: {e}")
        return []


def _check_response(success_msg: str, failure_msg: str, status: int, body: str | list) -> RequestResult:
    if 200 <= status < 300:
        return RequestResult(success_msg, status, body)

    text = "\n".join(body) if isinstance(body, list) else str(body)
    if status == 0:
        return RequestResult("❌ Network/DNS error reaching Minefort.", status, body)
    if status == 403 and re.search(r"Just a moment|Checking your connection|Cf-Mitigated", text, re.I):
        return RequestResult("❌ Cloudflare block. Refresh cookies (session_token + cf_clearance).", status, body)
    if status == 401:
        return RequestResult("❌ Session expired. Refresh your Minefort cookie.", status, body)
    if status == 403:
        return RequestResult("❌ Minefort rejected the request (403).", status, body)
    return RequestResult(failure_msg, status, body)


# ---- Server actions ----
async def get_all_servers(message) -> RequestResult:
    res = await make_request(url_get_all(), "GET", MESSAGES["SERVER_GET_ALL_SUCCESS"], MESSAGES["SERVER_GET_ALL_FAILURE"])
    if res.status < 200 or res.status >= 300:
        return res

    workloads = parse_workloads(res.body)
    if not workloads:
        return RequestResult(MESSAGES["SERVER_GET_ALL_EMPTY"], res.status, [])

    total_players = sum(len(w.players) for w in workloads)
    lines = [f"👥 Total online: {total_players}", ""]
    for i, w in enumerate(workloads):
        lines.append(f"{i+1}. {w.name} — {w.state} ({len(w.players)} players)")

    await message.channel.send("\n".join(lines))
    res.body = [w.id for w in workloads]
    return res   


async def choose_server(message) -> str | None:
    res = await get_all_servers(message)
    if not res.body:
        return None

    def check(m):
        return m.author.id == message.author.id and m.channel.id == message.channel.id

    try:
        collected = await client.wait_for("message", check=check, timeout=30.0)
        choice = int(collected.content)
        if not 1 <= choice <= len(res.body):
            await message.channel.send(MESSAGES["NOT_VALID_OPTION"])
            return None
        return res.body[choice - 1]
    except (asyncio.TimeoutError, ValueError):
        await message.channel.send(MESSAGES["TIME_OUT_OPTION"])
        return None


async def _act(message, url_fn, success_key: str, failure_key: str) -> RequestResult:
    selected = await choose_server(message)
    if not selected:
        return RequestResult(MESSAGES["NOT_VALID_OPTION"], 400, [])
    return await make_request(url_fn(selected), "POST", MESSAGES[success_key], MESSAGES[failure_key])


async def wake(message):    return await _act(message, url_wake,    "SERVER_WAKE_SUCCESS",    "SERVER_WAKE_FAILURE")
async def start(message):   return await _act(message, url_start,   "SERVER_START_SUCCESS",   "SERVER_START_FAILURE")
async def stop(message):    return await _act(message, url_stop,    "SERVER_STOP_SUCCESS",    "SERVER_STOP_FAILURE")
async def sleep(message):   return await _act(message, url_sleep,   "SERVER_SLEEP_SUCCESS",   "SERVER_SLEEP_FAILURE")
async def restart(message): return await _act(message, url_restart, "SERVER_RESTART_SUCCESS", "SERVER_RESTART_FAILURE")   