import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse


# ------------------------------------
# Security Headers
# ------------------------------------

def check_security_headers(session, url):

    required_headers = [
        "Content-Security-Policy",
        "X-Frame-Options",
        "Strict-Transport-Security",
        "X-Content-Type-Options"
    ]

    missing = []

    try:
        response = session.get(url, timeout=10)

        for header in required_headers:
            if header not in response.headers:
                missing.append(header)

    except Exception as e:
        print(f"[!] Error checking headers: {e}")

    return missing


# ------------------------------------
# SQL Injection
# ------------------------------------

def check_sql_injection(session, url):

    payloads = [
        "'",
        "\"",
        "' OR '1'='1",
        "\" OR \"1\"=\"1"
    ]

    sql_errors = [
        "sql syntax",
        "mysql",
        "syntax error",
        "warning",
        "unclosed quotation mark",
        "sqlite",
        "postgresql",
        "oracle",
        "you have an error in your sql syntax",
        "odbc",
        "jdbc",
        "fatal error",
        "database error",
        "sqlstate"
    ]

    parsed = urlparse(url)

    if not parsed.query:
        return []

    params = parse_qs(parsed.query)

    findings = []

    for parameter in params:

        for payload in payloads:

            test_params = params.copy()
            test_params[parameter] = [params[parameter][0] + payload]

            test_query = urlencode(test_params, doseq=True)

            test_url = urlunparse((
                parsed.scheme,
                parsed.netloc,
                parsed.path,
                parsed.params,
                test_query,
                parsed.fragment
            ))

            try:

                response = session.get(test_url, timeout=10)

                body = response.text.lower()

                for error in sql_errors:

                    if error in body:

                        findings.append({
                            "parameter": parameter,
                            "url": test_url,
                            "error": error
                        })

                        break

            except Exception:
                continue

    return findings


# ------------------------------------
# Reflected XSS
# ------------------------------------

def check_xss(session, url):

    payload = "<script>alert('XSS')</script>"

    findings = []

    try:

        response = session.get(url, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        forms = soup.find_all("form")

        for form in forms:

            action = form.get("action")

            method = form.get("method", "get").lower()

            target = requests.compat.urljoin(url, action) if action else url

            data = {}

            for field in form.find_all("input"):

                name = field.get("name")

                if not name:
                    continue

                input_type = field.get("type", "text").lower()

                if input_type in ["submit", "button", "hidden"]:
                    data[name] = field.get("value", "")
                else:
                    data[name] = payload

            try:

                if method == "post":
                    r = session.post(target, data=data, timeout=10)
                else:
                    r = session.get(target, params=data, timeout=10)

                if payload in r.text:

                    findings.append({
                        "url": target,
                        "payload": payload
                    })

            except Exception:
                continue

    except Exception as e:
        print(f"[!] Error checking XSS: {e}")

    return findings


# ------------------------------------
# Exposed Server Information
# ------------------------------------

def check_server_information(session, url):

    findings = []

    try:

        response = session.get(url, timeout=10)

        headers = response.headers

        if "Server" in headers:

            findings.append({
                "header": "Server",
                "value": headers["Server"]
            })

        if "X-Powered-By" in headers:

            findings.append({
                "header": "X-Powered-By",
                "value": headers["X-Powered-By"]
            })

    except Exception as e:

        print(f"[!] Error checking server information: {e}")

    return findings