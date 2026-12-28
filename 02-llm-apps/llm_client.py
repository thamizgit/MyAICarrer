import time

state = {"calls": 0}

def unreliable_call():
    state["calls"] += 1
    if state["calls"] < 3:
        raise ConnectionError("server busy")
    return "ok"

def call_with_retry():
    delay = 1
    for attempt in range(4):
        try:
            return unreliable_call()
        except ConnectionError as e:
            print(f"Failed on attempt {attempt+1} of 4")
            time.sleep(delay)
            ## Wait 1 second after the first failure, 2 after the second, 4 after the third, doubling each time, so a struggling server gets breathing room
            delay *= 2
    raise ConnectionError("gave up after 4 tries")