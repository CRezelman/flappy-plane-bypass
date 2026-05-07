# Flappy Score Submitter

A small Python utility that:

1. Creates a new game session
2. Waits for a configurable amount of time
3. Submits a score using the generated session credentials and HMAC signature

The script reproduces the client-side HMAC signing logic used by the game API.

---

# Features

- Automatically creates a new session
- Generates valid HMAC-SHA256 signatures
- Configurable score and duration
- Live countdown timer before submission
- Simple logging with timestamps
- Minimal dependencies

---

# Requirements

- Python 3.9+
- `requests`

---

# Installation

Clone the repository:

```bash
git clone <repo-url>
cd <repo-name>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install requests
```

---

# Configuration

The script currently uses a hardcoded session cookie.

Update the `COOKIE` variable in the script:

```python
COOKIE = "your_cookie_here"
```

You can retrieve this value from your browser developer tools after logging into the game.

---

# Usage

Run the script:

```bash
python main.py
```

Example flow:

1. Request a new game session
2. Receive:
   - `session_id`
   - `session_key`

3. Wait for the configured duration
4. Generate the HMAC signature
5. Submit the score

---

# Example Output

```text
[12:00:01] Getting session...
[12:00:02] Session ID: abc123
[12:00:02] Session Key: xyz789
[12:00:02] Waiting 100 seconds before submitting score...
⏳ Time remaining:  99s
...
⏳ Time remaining:   1s
✅ Time remaining:   0s
[12:01:42] Submitting score...
[12:01:42] Result: {'success': True}
```

---

# HMAC Generation

The repository includes a Python implementation equivalent to the browser Web Crypto API logic:

```javascript
crypto.subtle.sign("HMAC", key, message);
```

Python equivalent:

```python
hmac.new(key, message, hashlib.sha256).hexdigest()
```

---

# Project Structure

```text
.
├── main.py
├── requirements.txt
└── README.md
```

---

# Disclaimer

This project is intended for educational and research purposes only.

Ensure that your usage complies with the terms of service of any platform or API you interact with.
