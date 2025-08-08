# 🔍 Python TCP Port Scanner

A simple command-line TCP port scanner written in Python using the `socket` module.

---

## ✅ Features

- Scans TCP ports 1 to 1024 on a target host
- Displays open ports in real-time
- Gracefully handles user interruptions and errors
- Uses a 1-second timeout to avoid long delays

---

## ⚙️ Usage

Run the script:

```bash
python3 port_scanner.py
You’ll be prompted to enter the target IP:

Enter the target IP: 192.168.1.1
If ports are open, it will display:


[+]port 22 is open
[+]port 80 is open
🧪 Example Output

Enter the target IP: 127.0.0.1
[+]port 22 is open
[+]port 80 is open
🚧 Error Handling
KeyboardInterrupt: Graceful exit on Ctrl+C

socket.gaierror: Invalid hostname

socket.error: Cannot connect to host

⚠️ Limitations
Only scans TCP ports 1 to 1024

No custom port range support

No threading — scanning can be slow

May miss open ports due to firewalls or timeouts

📈 Planned Improvements
Custom port range input

Threading for speed

Banner grabbing

UDP scan support

⚠️ Disclaimer
This tool is for educational purposes only.
Do not scan targets without explicit permission.

## 🧠 Author

Crafted by [0xchinmaya](https://github.com/0xchinmaya) 
