from minefort import get_all_servers, wake, start, stop, sleep, restart
from constants import wn
from interface import RequestResult

HELP_TEXT = (
    "Commands:\n"
    " !getall — list all servers\n"
    " !wake — wake a sleeping server\n"
    " !start — start a stopped server\n"
    " !stop — stop a running server\n"
    " !sleep — put a running server to sleep\n"
    " !restart — restart a running server\n"
    " !help — show this message"
)


async def route(content: str, message) -> RequestResult:
    match content:
        case "!getall":  return await get_all_servers(message)
        case "!wake":    return await wake(message)
        case "!start":   return await start(message)
        case "!stop":    return await stop(message)
        case "!sleep":   return await sleep(message)
        case "!restart": return await restart(message)
        case "!jomok":   return RequestResult(wn["ws"], 200, [])
        case "!help":    return RequestResult(HELP_TEXT, 200, [])
        case _:          return RequestResult("Unknown command. Type !help.", 400, [])   