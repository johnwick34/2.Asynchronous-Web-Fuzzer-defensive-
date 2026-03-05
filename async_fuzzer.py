import asyncio
import aiohttp
import argparse
import sys
from urllib.parse import urljoin

# 1. Setup Command Line Arguments
def parse_args():
    parser = argparse.ArgumentParser(description="Pro-Level Async Directory Fuzzer")
    parser.add_argument("-u", "--url", required=True, help="Target Base URL (e.g., http://example.com)")
    parser.add_argument("-w", "--wordlist", required=True, help="Path to the wordlist file")
    parser.add_argument("-c", "--concurrency", type=int, default=50, help="Number of concurrent requests (Default: 50)")
    return parser.parse_args()

# 2. The Core Request Engine
async def fetch(session, url, semaphore):
    # The semaphore limits how many requests happen at the EXACT same time
    async with semaphore:
        try:
            # We use a custom User-Agent so we don't look like a standard Python script
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AsyncFuzzer/1.0'}
            
            async with session.get(url, headers=headers, allow_redirects=False) as response:
                status = response.status
                # If the page exists (200) or redirects (301/302), it's a hit!
                if status in [200, 301, 302, 307, 401, 403]:
                    print(f"[+] Found: {url} (Status: {status})")
        except Exception as e:
            # Silently ignore connection drops to keep the fuzzer running fast
            pass

# 3. The Orchestrator
async def main(target_url, wordlist_path, concurrency):
    print(f"[*] Starting Async Fuzzer on {target_url}")
    print(f"[*] Concurrency level: {concurrency}")
    print("-" * 50)

    # Load the wordlist
    try:
        with open(wordlist_path, 'r') as f:
            words = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"[-] Error: Wordlist '{wordlist_path}' not found.")
        sys.exit(1)

    # Set the concurrency limit
    semaphore = asyncio.Semaphore(concurrency)
    
    # Create an asynchronous HTTP session (connection pooling)
    async with aiohttp.ClientSession() as session:
        tasks = []
        for word in words:
            # Build the full URL (e.g., http://example.com/admin)
            test_url = urljoin(target_url if target_url.endswith('/') else target_url + '/', word)
            
            # Create a task for each word and add it to our list
            task = asyncio.create_task(fetch(session, test_url, semaphore))
            tasks.append(task)
        
        # Run all tasks concurrently
        await asyncio.gather(*tasks)

    print("-" * 50)
    print("[*] Fuzzing Complete.")

if __name__ == "__main__":
    args = parse_args()
    
    # Python 3.7+ way to run asyncio
    try:
        asyncio.run(main(args.url, args.wordlist, args.concurrency))
    except KeyboardInterrupt:
        print("\n[!] Fuzzer interrupted by user. Exiting...")
        sys.exit(0)