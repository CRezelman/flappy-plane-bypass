import requests
import hmac
import hashlib
import time
import sys

COOKIE = "YOUR_COOKIE_HERE"


def log(msg):
    """Simple timestamped logger"""
    print(f"[{time.strftime('%H:%M:%S')}] {msg}")


def countdown(seconds: int):
    """Countdown timer with live update in the same line"""
    log(f"Waiting {seconds} seconds before submitting score...")
    for remaining in range(seconds, 0, -1):
        sys.stdout.write(f"\r⏳ Time remaining: {remaining:>3}s")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write("\r✅ Time remaining:   0s\n")


def get_session():
    log("Getting session...")
    req = requests.post(
        "https://flappy.flysafair.co.za/api/game/session",
        headers={
            "Content-Type": "application/json",
            "Cookie": COOKIE
        }
    )

    data = req.json()
    session_id = data.get("session_id")
    session_key = data.get("session_key")

    if not session_id or not session_key:
        log("Failed to get session ID or key.")
        sys.exit(1)

    log(f"Session ID: {session_id}")
    log(f"Session Key: {session_key}")

    return session_id, session_key


def submit_score(session_id, session_key, score, duration_ms):
    log("Submitting score...")

    x = f"{score}:{session_id}:{duration_ms}"
    hmac_sig = get_hmac(x, session_key)

    payload = {
        "session_id": session_id,
        "idempotency_key": session_id,
        "score": score,
        "pipe_count": score,
        "duration_ms": duration_ms,
        "hmac": hmac_sig
    }

    log(f"Payload: {payload}")

    req = requests.post(
        "https://flappy.flysafair.co.za/api/scores/submit",
        headers={
            "Content-Type": "application/json",
            "Cookie": COOKIE
        },
        json=payload
    )

    return req.json()


def get_hmac(X: str, session_key: str) -> str:
    key = session_key.encode("utf-8")
    message = X.encode("utf-8")
    return hmac.new(key, message, hashlib.sha256).hexdigest()


def main():
    session_id, session_key = get_session()

    score = 2812
    seconds = int(score * 0.9)
    duration_ms = seconds * 1000

    countdown(seconds)

    result = submit_score(session_id, session_key, score, duration_ms)
    log(f"Result: {result}")


if __name__ == "__main__":
    main()