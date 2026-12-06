# 🏧 IIT Patna ATM Transaction Simulator

A desktop ATM simulator built with **Python + Tkinter**, with a full **Hindi + English** interface (हिंदी + English). Built as a college project at **IIT Patna**.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-teal)
![License](https://img.shields.io/badge/License-MIT-green)
![Languages](https://img.shields.io/badge/Language-Hindi%20%2B%20English-orange)

> 🇮🇳 यह प्रोजेक्ट एक पूरी तरह काम करने वाला एटीएम सिमुलेटर है, जिसमें हिंदी और अंग्रेज़ी दोनों भाषाएँ हैं।

## 📸 Screenshots

| Login | Menu | Hindi mode |
|-------|------|------------|
| ![Login](screenshots/login.png) | ![Menu](screenshots/menu.png) | ![Hindi](screenshots/hindi.png) |

## ✨ Features

- 🔐 4-digit **PIN login** with on-screen keypad (physical keyboard works too)
- 🚫 **ATM locks** after 3 wrong PIN attempts
- 🌐 **One-click language toggle**: English ⇄ हिंदी
- 💰 **Check balance** (hidden until you ask for it)
- ➕ **Deposit** money (max Rs. 50,000)
- ➖ **Withdraw** money (max Rs. 20,000, multiples of Rs. 100, balance check)
- 🧾 **Mini statement** with last 5 transactions (date, type, amount, balance)
- 🔑 **Change PIN** in 3 steps (current, new, confirm) with security logout on repeated failure
- 👥 Multiple accounts

## 🚀 How to run

Requires **Python 3.8+** (Tkinter comes bundled with Python).

```bash
git clone https://github.com/<your-username>/iit-patna-atm-simulator.git
cd iit-patna-atm-simulator
python atm.py
```

> On Linux, if Tkinter is missing: `sudo apt install python3-tk`

## 🔑 Demo accounts

| Holder | PIN |
|--------|-----|
| Vijay Kumar | `1234` |
| Sachin Kumar | `1111` |
| Sumit Kumar | `2222` |
| Saurav Kumar | `3333` |

Each account starts with Rs. 10,000. These are fake demo accounts for testing only.

## 🧱 Tech stack

- Python 3
- Tkinter (GUI)
- Single-file, no external libraries

## 📦 Build a standalone .exe (optional)

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole atm.py
```

The executable will appear in the `dist/` folder.

## 🗺️ Ideas for future improvements

- Save accounts permanently (SQLite / JSON)
- PIN hashing
- Transfer money between accounts
- Receipt printing / PDF export

## 👨‍💻 Author

**Vijay Kumar**, B.Tech (Hybrid UG, Computer Science & Data Analytics), IIT Patna

If you like this project, please give it a ⭐, it really helps!

## 📄 License

Released under the [MIT License](LICENSE).
