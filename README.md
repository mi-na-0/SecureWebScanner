# 🛡️ Web Application Vulnerability Scanner

A Python-based **Web Application Vulnerability Scanner** developed to identify common web security issues. The scanner crawls web pages, analyzes HTTP security headers, detects **Error-Based SQL Injection (SQLi)**, identifies **Reflected Cross-Site Scripting (XSS)**, and reveals exposed server information.

This project was tested on both **DVWA (Damn Vulnerable Web Application)** and **Altoro Mutual (TestFire Demo Application)**.

---

# ✨ Features

- 🔍 Crawl web pages and extract links & forms
- 💉 Detect Error-Based SQL Injection (SQLi)
- ⚠️ Detect Reflected Cross-Site Scripting (XSS)
- 🔒 Check Missing HTTP Security Headers
- 🖥️ Detect Exposed Server Information
- 🔑 Automatic DVWA Authentication
- 🌐 Supports scanning both DVWA and other web applications

---

# 🛠️ Technologies Used

- Python 3
- Requests
- BeautifulSoup4
- Colorama

---

# 📂 Project Structure

```text
Web-Vulnerability-Scanner/
│
├── scanner.py
├── authentication.py
├── crawler.py
├── vulnerabilities.py
├── requirements.txt
└── README.md
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/mi-na-0/Web-Vulnerability-Scanner.git
```

Move to the project directory.

```bash
cd Web-Vulnerability-Scanner
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install required packages.

```bash
pip install -r requirements.txt
```

---

# ▶️ Usage

## Scan DVWA Home Page

```bash
python scanner.py http://10.247.65.204
```

---

## Scan DVWA SQL Injection Page

```bash
python scanner.py "http://10.247.65.204/vulnerabilities/sqli/?id=1&Submit=Submit"
```

---

## Scan DVWA Reflected XSS Page

```bash
python scanner.py "http://10.247.65.204/vulnerabilities/xss_r/?name=test#"
```

---

## Scan Altoro Mutual (Live Demo Website)

```bash
python scanner.py http://testfire.net
```

---

## Scan Any Website

```bash
python scanner.py https://example.com
```

> **Note:** Scan only websites that you own or have permission to test. This scanner was developed for educational and authorized security testing purposes.

---

# 📸 Screenshots

## 🔐 DVWA Login

## DVWA Login

*(Paste DVWA Login Screenshot Here)*

---

## 🚀 Scanner Running

*(Paste Scanner Running Screenshot Here)*

---

## 💉 SQL Injection Detection (DVWA)

*(Paste SQL Injection Screenshot Here)*

---

## ⚠️ Reflected XSS Detection (DVWA)

*(Paste XSS Screenshot Here)*

---

## 🌐 Altoro Mutual (TestFire) Scan

*(Paste TestFire Output Screenshot Here)*

---

## 🔒 Security Headers Detection

*(Paste Security Headers Screenshot Here)*

---

## 📝 Sample Output (DVWA)

```text
========== Security Headers ==========
[-] Missing: Content-Security-Policy
[-] Missing: X-Frame-Options
[-] Missing: Strict-Transport-Security
[-] Missing: X-Content-Type-Options

========== SQL Injection ==========
[!] Possible SQL Injection Detected
    Parameter : id

========== Reflected XSS ==========
[!] Possible Reflected XSS Detected
    Payload : <script>alert('XSS')</script>

========== Server Information ==========
[!] Server: Apache/2.4.25 (Debian)
```

---

## 📝 Sample Output (Altoro Mutual)

```text
========== Security Headers ==========
[-] Missing: Content-Security-Policy
[-] Missing: X-Frame-Options
[-] Missing: Strict-Transport-Security
[-] Missing: X-Content-Type-Options

========== SQL Injection ==========
[✓] No SQL Injection detected.

========== Reflected XSS ==========
[!] Possible Reflected XSS Detected
    URL     : http://testfire.net/search.jsp
    Payload : <script>alert('XSS')</script>

========== Server Information ==========
[!] Server: Apache-Coyote/1.1

==========================================
        Scan Completed Successfully
==========================================
```

---

# 🚧 Future Improvements

- HTML Report Generation
- PDF Report Export
- JavaScript Crawling Support
- Multi-threaded Scanning
- Additional Vulnerability Checks (CSRF, File Inclusion, Command Injection)

---

# 👩‍💻 Developed By

**Mina Fatima**

BS Cyber Security & Digital Forensics

GitHub: https://github.com/mi-na-0