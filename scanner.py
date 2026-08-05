import requests
import argparse
import time
from colorama import Fore, init

from authentication import dvwa_login
from crawler import crawl
from vulnerabilities import (
    check_security_headers,
    check_sql_injection,
    check_xss,
    check_server_information
)

# Initialize Colorama
init(autoreset=True)


def banner():
    print(Fore.CYAN + "=" * 50)
    print(Fore.GREEN + "     Web Application Vulnerability Scanner")
    print(Fore.YELLOW + "            Developed by Mina Fatima")
    print(Fore.CYAN + "=" * 50)


def main():

    parser = argparse.ArgumentParser(
        description="Simple Web Application Vulnerability Scanner"
    )

    parser.add_argument(
        "url",
        help="Target URL (Example: http://192.168.1.10/dvwa/)"
    )

    parser.add_argument(
        "--delay",
        type=float,
        default=1,
        help="Delay between requests in seconds"
    )

    args = parser.parse_args()

    banner()

    print(Fore.BLUE + f"\n[+] Target URL : {args.url}")
    print(Fore.BLUE + f"[+] Request Delay : {args.delay} second(s)")

    print(Fore.YELLOW + "\n[+] Starting Scan...\n")

    time.sleep(args.delay)

    # -----------------------------------
    # Login to DVWA
    # -----------------------------------

    parsed = requests.utils.urlparse(args.url)
    base_url = f"{parsed.scheme}://{parsed.netloc}"

    session = dvwa_login(base_url)

    # -----------------------------------
    # Crawling
    # -----------------------------------

    results = crawl(session, args.url)

    print(Fore.CYAN + "========== Crawling ==========")
    print(f"[+] Links Found : {len(results['links'])}")
    print(f"[+] Forms Found : {len(results['forms'])}")

    if results["links"]:
        for link in results["links"]:
            print(f"   -> {link}")
    else:
        print("   No links found.")

    # -----------------------------------
    # Security Headers
    # -----------------------------------

    print(Fore.CYAN + "\n========== Security Headers ==========")

    missing_headers = check_security_headers(session, args.url)

    if missing_headers:
        for header in missing_headers:
            print(Fore.RED + f"[-] Missing: {header}")
    else:
        print(Fore.GREEN + "[✓] All important security headers are present.")

    # -----------------------------------
    # SQL Injection
    # -----------------------------------

    print(Fore.CYAN + "\n========== SQL Injection ==========")

    sql_results = check_sql_injection(session, args.url)

    if sql_results:
        for result in sql_results:
            print(Fore.RED + "[!] Possible SQL Injection Detected")
            print(f"    Parameter : {result['parameter']}")
            print(f"    URL       : {result['url']}")
            print(f"    Error     : {result['error']}")
    else:
        print(Fore.GREEN + "[✓] No SQL Injection detected.")

    # -----------------------------------
    # Reflected XSS
    # -----------------------------------

    print(Fore.CYAN + "\n========== Reflected XSS ==========")

    xss_results = check_xss(session, args.url)

    if xss_results:
        for result in xss_results:
            print(Fore.RED + "[!] Possible Reflected XSS Detected")
            print(f"    URL     : {result['url']}")
            print(f"    Payload : {result['payload']}")
    else:
        print(Fore.GREEN + "[✓] No Reflected XSS detected.")

    # -----------------------------------
    # Server Information
    # -----------------------------------

    print(Fore.CYAN + "\n========== Server Information ==========")

    server_results = check_server_information(session, args.url)

    if server_results:
        for result in server_results:
            print(Fore.YELLOW + f"[!] {result['header']}: {result['value']}")
    else:
        print(Fore.GREEN + "[✓] No server information exposed.")

    # -----------------------------------

    print(Fore.GREEN + "\n==========================================")
    print(Fore.GREEN + "        Scan Completed Successfully")
    print(Fore.GREEN + "==========================================")


if __name__ == "__main__":
    main()