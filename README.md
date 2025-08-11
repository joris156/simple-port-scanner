# simple-port-scanner
A Python tool for scanning a target host (IP address or domain name) to detect open ports.  
This project is designed to be **simple, fast, and easily customizable**.

---

## Features
- Scan a **single port** or a **range of ports**.
- Works with **IP addresses** or **domain names**.
- **Timeout handling** to avoid slow scans.
- Simple and easily extendable Python code.

---

## Installation

**Clone the repository**
```bash
git clone https://github.com/your-username/simple-port-scanner.git
cd simple-port-scanner
```
**(Optional) Create a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate   # On Linux / macOS
venv\Scripts\activate      # On Windows
```
**Install dependencies**
```bash
pip install -r requirements.txt
```
---

## Usage
```bash
python3 scanner.py <target> [-p PORTS]
```

**Exemples**

Scan the default range (ports 1–1024): 
```bash
python3 scanner.py 192.168.1.10
```

Scan a custom range of ports: 
```bash
python3 scanner.py scanme.nmap.org -p 20-80
```

Scan a single port: 
```bash
python3 scanner.py scanme.nmap.org -p 443
```
