import requests
from bs4 import BeautifulSoup


def dvwa_login(base_url):
    """
    Logs into DVWA and returns an authenticated session.
    If the target is not DVWA, it returns a normal session.
    """

    session = requests.Session()

    login_url = base_url.rstrip("/") + "/login.php"

    try:
        # Step 1: Open login page
        response = session.get(login_url, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        token_input = soup.find("input", {"name": "user_token"})

        # Not a DVWA website
        if token_input is None:
            print("[*] DVWA login page not found. Continuing without login.")
            return session

        token = token_input["value"]

        # Step 2: Login
        payload = {
            "username": "admin",
            "password": "password",
            "Login": "Login",
            "user_token": token
        }

        session.post(login_url, data=payload)

        # Step 3: Set Security Level = Low
        security_url = base_url.rstrip("/") + "/security.php"

        response = session.get(security_url, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        token_input = soup.find("input", {"name": "user_token"})

        if token_input:
            token = token_input["value"]

            payload = {
                "security": "low",
                "seclev_submit": "Submit",
                "user_token": token
            }

            session.post(security_url, data=payload)

        print("[✓] Logged into DVWA successfully.")

    except Exception as e:
        print(f"[*] DVWA login skipped: {e}")

    return session