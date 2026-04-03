import socket, threading, requests, time, hashlib

# THREAD CONTROL
MAX_THREADS = 100

# ------------------ PORT SCANNER ------------------
def port_scan(target):
    open_ports = []
    lock = threading.Lock()

    def scan(port):
        try:
            s = socket.socket()
            s.settimeout(0.3)
            s.connect((target, port))
            with lock:
                open_ports.append(port)
            s.close()
        except:
            pass

    threads = []
    for port in range(1, 1025):
        t = threading.Thread(target=scan, args=(port,))
        threads.append(t)
        t.start()

        if len(threads) >= MAX_THREADS:
            for t in threads:
                t.join()
            threads = []

    return sorted(open_ports)

# ------------------ WEB SCANNER ------------------
def web_scan(url):
    try:
        r = requests.get(url, timeout=5)
        issues = []

        if "X-Frame-Options" not in r.headers:
            issues.append("Clickjacking protection missing")
        if "Content-Security-Policy" not in r.headers:
            issues.append("CSP missing (XSS risk)")
        if "Strict-Transport-Security" not in r.headers:
            issues.append("HSTS missing")

        # basic injection detection
        if "sql" in r.text.lower():
            issues.append("Possible SQL error leakage")

        return {"status": r.status_code, "issues": issues}
    except:
        return {"error": "Scan failed"}

# ------------------ SUBDOMAIN FINDER ------------------
def subdomain_scan(domain):
    subs = ["www", "api", "dev", "admin", "test"]
    found = []

    for sub in subs:
        url = f"{sub}.{domain}"
        try:
            socket.gethostbyname(url)
            found.append(url)
        except:
            pass

    return found

# ------------------ USERNAME OSINT ------------------
def username_check(user):
    sites = {
        "GitHub": f"https://github.com/{user}",
        "Instagram": f"https://instagram.com/{user}",
        "Twitter": f"https://twitter.com/{user}",
        "Reddit": f"https://reddit.com/user/{user}"
    }

    found = []
    for name, url in sites.items():
        try:
            if requests.get(url).status_code == 200:
                found.append(url)
        except:
            pass

    return found

# ------------------ EMAIL OSINT ------------------
def email_check(email):
    hash_email = hashlib.md5(email.strip().lower().encode()).hexdigest()
    url = f"https://www.gravatar.com/avatar/{hash_email}"
    r = requests.get(url)
    return "Exists" if r.status_code == 200 else "Not Found"

# ------------------ SMART SCAN ------------------
def smart_scan(target):
    result = {}
    ip = socket.gethostbyname(target)

    result["ip"] = ip
    result["ports"] = port_scan(ip)
    result["subdomains"] = subdomain_scan(target)
    result["web"] = web_scan("http://" + target)

    return result
