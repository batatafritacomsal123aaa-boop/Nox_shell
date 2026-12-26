# 🟢 Nox Shell

> An interactive Python shell built to be a command-line Swiss Army knife: file manipulation, system utilities, networking, QR code generation, terminal animations, and even C compilation — all in one place.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📸 Preview

<img width="979" height="512" alt="image" src="https://github.com/user-attachments/assets/d198cc74-2afc-493e-96bc-b6e369a49335" />
<img width="979" height="512" alt="image" src="https://github.com/user-attachments/assets/43e617f0-f196-41c9-881c-982658863701" />
<img width="979" height="512" alt="image" src="https://github.com/user-attachments/assets/c61ee920-2db6-4e71-8d82-e198bf898371" />


this images are a preview of the version 1.4 (rm command, ls, cd, anim and touch already exists)
Please ignore the .docx files


## ⚠️ Important warnings ⚠️

- The `pendrive` / `boot` command erases ALL data on a USB drive of YOUR choice, but it will not format your hard drive; only `removable` devices are listed.
- Compilation/execution editing commands or other commands are Windows-oriented and may not work on Linux/macOS (I intend to adapt it and get it working on Linux and macOS in the future).
- The port scanner is restricted to `127.0.0.1` / `localhost` for safety.
- Some commands require an internet connection.
- Any bug who causes data loss it is/was not on purpose, so if it happens, I’m sorry

---

## What is Nox?

Nox is not just another terminal. It was built to be a **command-line Swiss Army knife**, with tools ranging from file manipulation to terminal animations and C code compilation.

### System & Files
File and directory navigation and manipulation, system information, local network details, command history, and username/title customization.

### Utilities & Productivity
Calculator, internal variables, text manipulation, SHA-256 hashing, Base64, quick translation, and a password generator and strength checker.

### Visual & Fun
System ASCII art (Windows, Linux, macOS), terminal animations, and color customization.

### Advanced & Networking
C code compilation and execution, external program execution, OS-aware package installation, local port scanning, QR code generation, URL opening, update checking, and security/USB utilities.

---
## About Me

Hi! I'm **Lucas**, a amateur open-source developer from **Brazil**

## Installation

### Option 1: Download the executable (Windows)
1. Go to the [Releases](../../releases) page.
2. Download the latest `.exe` file.
3. Run it — no Python installation required.


### Requirements
- Python 3.10 or higher
- Dependencies: `psutil`, `requests`, `qrcode`

### Option 2: Step by step
### Requirements
- Python 3.10 or higher
- Dependencies: `psutil`, `requests`, `qrcode`
```bash
git clone https://github.com/batatafritacomsal123aaa-boop/Nox_shell.git
cd Nox_shell/1.2
pip install psutil requests qrcode
python Nox1.2.py
