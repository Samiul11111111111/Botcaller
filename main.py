import time
import requests
import threading

def run_single(name, url, interval, timeout=None):
    if timeout is None:
        timeout = min(max(interval * 0.8, 0.5), 10)

    next_call = time.monotonic()
    while True:
        start = time.monotonic()
        try:
            r = requests.get(url, timeout=timeout)
            took = time.monotonic() - start
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [{name}] {url} → {r.status_code} ({took:.2f}s)")
        except Exception as e:
            took = time.monotonic() - start
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] [{name}] Error: {e} ({took:.2f}s)")

        next_call += interval
        sleep_time = next_call - time.monotonic()
        if sleep_time > 0:
            time.sleep(sleep_time)
        else:
            next_call = time.monotonic()

# --- URL groups ---
bot1_urls = [
    "https://siyamahmmed.shop/zihadnr.php",
    "https://siyamahmmed.shop/jihadnr.php",
    "https://siyamahmmed.shop/isahaknr.php"
]

bot2_urls = [
    "https://siyamahmmed.shop/jihadr.php",
    "https://siyamahmmed.shop/samiulrr.php",
    "https://siyamahmmed.shop/zihadur.php"
]

bot3_urls = [f"https://zihadbd.shop/clientbot{i}.php" for i in range(1, 17)]
bot4_urls = [f"https://zihadbd.shop/clientbotn{i}.php" for i in range(1, 7)]
hadiji_url = ["https://siyamahmmed.shop/hadiji.php"]
jimkar_url = ["https://siyamahmmed.shop/jimkar.php"]

# --- Start threads ---
def start_threads(urls, interval, prefix):
    for idx, url in enumerate(urls, 1):
        name = f"{prefix}-{idx}"
        t = threading.Thread(target=run_single, args=(name, url, interval), daemon=True)
        t.start()

start_threads(bot1_urls, 16, "bot1")
start_threads(bot2_urls, 10, "bot2")
start_threads(bot3_urls, 10, "clientbot")
start_threads(bot4_urls, 16, "clientbotn")
start_threads(hadiji_url, 5, "hadiji")
start_threads(jimkar_url, 2, "jimkar")

while True:
    time.sleep(60)