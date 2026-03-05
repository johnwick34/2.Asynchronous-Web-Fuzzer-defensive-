

```markdown
# ⚡ Async Web Fuzzer: High-Performance Directory Buster

## 📖 Overview
**Async Web Fuzzer** is a custom, high-speed directory and file brute-forcing tool built for offensive security reconnaissance. Designed as a lightweight alternative to tools like `ffuf` or `DirBuster`, it relies on Python's `asyncio` and `aiohttp` libraries to send concurrent HTTP requests, drastically reducing the time required to map a target web server's hidden infrastructure.

This project was built to demonstrate proficiency in **advanced Python (Asynchronous I/O)**, **HTTP protocol analysis**, and the **Reconnaissance phase** of the Cyber Kill Chain.

## ✨ Technical Features
* **Massive Concurrency:** Utilizes asynchronous network requests (`aiohttp`) to test hundreds of endpoints per second, outperforming standard synchronous `requests`-based scripts.
* **Resource Management:** Implements `asyncio.Semaphore` to cap maximum concurrent connections, preventing local socket exhaustion and accidental Denial of Service (DoS) against the target.
* **Smart Response Filtering:** Automatically filters out noise (e.g., `404 Not Found`) and only alerts on actionable HTTP status codes (`200 OK`, `301 Redirect`, `403 Forbidden`).
* **CLI Architecture:** Fully integrated with Python's `argparse` for seamless terminal usage, complete with customizable concurrency levels and target flags.

## ⚙️ Prerequisites & Installation
This tool requires Python 3.7+ and the `aiohttp` library.

1. Clone the repository:
   ```bash
   git clone [https://github.com/YourUsername/Async-Web-Fuzzer.git](https://github.com/YourUsername/Async-Web-Fuzzer.git)
   cd Async-Web-Fuzzer

```

2. Install the required asynchronous HTTP library:
```bash
pip install aiohttp

```



## 🚀 Usage & User Manual

| Argument | Flag | Description | Default |
| --- | --- | --- | --- |
| **--url** | `-u` | **(Required)** Target Base URL (e.g., http://target.com) | *None* |
| **--wordlist** | `-w` | **(Required)** Path to the `.txt` wordlist file | *None* |
| **--concurrency** | `-c` | *(Optional)* Maximum concurrent HTTP requests | `50` |

### Basic Execution:

```bash
python async_fuzzer.py -u [http://127.0.0.1:8080](http://127.0.0.1:8080) -w wordlist.txt

```

### Advanced Execution (High Speed):

```bash
python async_fuzzer.py -u [http://127.0.0.1:8080](http://127.0.0.1:8080) -w wordlist.txt -c 100

```

## 📊 Example Output

```text
[*] Starting Async Fuzzer on [http://127.0.0.1:8080](http://127.0.0.1:8080)
[*] Concurrency level: 50
--------------------------------------------------
[+] Found: [http://127.0.0.1:8080/admin](http://127.0.0.1:8080/admin) (Status: 200)
[+] Found: [http://127.0.0.1:8080/robots.txt](http://127.0.0.1:8080/robots.txt) (Status: 200)
[+] Found: [http://127.0.0.1:8080/.git](http://127.0.0.1:8080/.git) (Status: 403)
[+] Found: [http://127.0.0.1:8080/secret_backup.zip](http://127.0.0.1:8080/secret_backup.zip) (Status: 200)
--------------------------------------------------
[*] Fuzzing Complete.

```

## 🛡️ Security & Real-World Application

In penetration testing, discovering hidden directories (like `.git`, `.env`, or `backup.zip`) often leads to critical data exposure or source code leakage. This tool automates the discovery of these misconfigurations efficiently.

## ⚠️ Disclaimer

**Educational and Authorized Use Only.** This tool was developed solely for educational purposes and for use in authorized penetration testing engagements. Do not use this tool against infrastructure you do not own or do not have explicit, written permission to test. The author is not responsible for any misuse or damage caused by this script.

