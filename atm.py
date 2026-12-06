# IIT PATNA ATM TRANSACTION SIMULATOR (Hindi + English)
# Written by: Vijay Kumar | Group: 24 | Roll: US2603CDH70

import tkinter as tk
import tkinter.font as tkfont
from tkinter import messagebox
from datetime import datetime

MAX_DEP, MAX_WD, MULT = 50000, 20000, 100
LIM = {"max_dep": MAX_DEP, "max_wd": MAX_WD, "mult": MULT}
BG, P, G, R, GREY = "#F1F8F6", "#00695C", "#43A047", "#D84315", "#546E7A"

# ---------- TEXT: key -> (English, Hindi) ----------
T = {
    "title": ("IIT PATNA ATM", "आईआईटी पटना एटीएम"),
    "welcome": ("Welcome to IIT Patna ATM", "आईआईटी पटना एटीएम में स्वागत है"),
    "enter_pin": ("Enter 4-Digit PIN", "4 अंकों का पिन दर्ज करें"),
    "locked": ("ATM LOCKED\nContact the bank.", "एटीएम लॉक हो गया\nकृपया बैंक से संपर्क करें।"),
    "enter": ("ENTER", "दर्ज करें"), "ok": ("CONFIRM", "पुष्टि करें"),
    "next": ("NEXT", "आगे बढ़ें"), "back": ("BACK", "वापस"),
    "exit": ("EXIT", "बाहर निकलें"), "exit_ask": ("Close ATM?", "एटीएम बंद करें?"),
    "lang": ("LANGUAGE: हिंदी", "भाषा: English"), "success": ("Success", "सफल"),
    "wrong_pin": ("Wrong PIN! {n} attempts left.", "गलत पिन! {n} प्रयास बाकी हैं।"),
    "need4": ("Enter exactly 4 digits.", "ठीक 4 अंक दर्ज करें।"),
    "welcome_user": ("Welcome, {name}", "स्वागत है, {name}"),
    "select": ("Please select a transaction", "कृपया लेनदेन चुनें"),
    "bal": ("CHECK BALANCE", "बैलेंस देखें"), "dep": ("DEPOSIT MONEY", "पैसे जमा करें"),
    "wd": ("WITHDRAW MONEY", "पैसे निकालें"), "stmt": ("MINI STATEMENT", "मिनी स्टेटमेंट"),
    "chpin": ("CHANGE PIN", "पिन बदलें"), "logout": ("LOGOUT", "लॉगआउट"),
    "logged_out": ("Successfully logged out.", "सफलतापूर्वक लॉगआउट हो गया।"),
    "bal_msg": ("Available Balance", "उपलब्ध बैलेंस"),
    "amount": ("Enter amount (Rs.)", "राशि दर्ज करें (Rs.)"),
    "bad_amt": ("Enter a valid amount.", "सही राशि दर्ज करें।"),
    "max_dep": ("Maximum deposit is Rs. {n}.", "अधिकतम जमा राशि Rs. {n} है।"),
    "max_wd": ("Maximum withdrawal is Rs. {n}.", "अधिकतम निकासी Rs. {n} है।"),
    "mult": ("Use multiples of Rs. {n}.", "राशि Rs. {n} के गुणज में दर्ज करें।"),
    "insuf": ("Insufficient balance.", "बैलेंस पर्याप्त नहीं है।"),
    "done_dep": ("Rs. {v} deposited successfully.", "Rs. {v} सफलतापूर्वक जमा हुए।"),
    "done_wd": ("Rs. {v} withdrawn successfully.", "Rs. {v} सफलतापूर्वक निकाले गए।"),
    "none": ("No transactions available.", "कोई लेनदेन उपलब्ध नहीं है।"),
    "stmt_bal": ("Balance: Rs. {v}", "बैलेंस: Rs. {v}"),
    "a_dep": ("Deposit", "जमा"), "a_wd": ("Withdraw", "निकासी"),
    "cp_old": ("Enter current PIN", "वर्तमान पिन दर्ज करें"),
    "cp_new": ("Enter new 4-digit PIN", "नया 4 अंकों का पिन दर्ज करें"),
    "cp_conf": ("Re-enter new PIN", "नया पिन दोबारा दर्ज करें"),
    "cp_wrong": ("Wrong PIN! {n} attempts left.", "गलत पिन! {n} प्रयास बाकी हैं।"),
    "cp_out": ("Too many wrong attempts.\nLogged out for security.", "बहुत बार गलत पिन।\nसुरक्षा के लिए लॉगआउट किया गया।"),
    "cp_same": ("New PIN must differ from current PIN.", "नया पिन वर्तमान पिन से अलग होना चाहिए।"),
    "cp_taken": ("This PIN is not available.", "यह पिन उपलब्ध नहीं है।"),
    "cp_mismatch": ("PINs do not match. Try again.", "पिन मेल नहीं खाते। फिर से कोशिश करें।"),
    "cp_ok": ("PIN changed successfully!", "पिन सफलतापूर्वक बदल गया!"),
}
lang = 0  # 0 = English, 1 = Hindi


def t(key, **kw):
    return T[key][lang].format(**kw)


# ---------- DATA ----------
accounts = [dict(pin=p, holder=h, balance=10000, history=[]) for p, h in [
    ("1234", "Vijay Kumar"), ("1111", "Sachin Kumar"), ("2222", "Sumit Kumar"),
    ("3333", "Saurav Kumar"), ("4444", "Sachin Kumar")]]
cur, wrong, locked, max_len, ok_action = None, 0, False, 4, None


def find(pin):
    return next((a for a in accounts if a["pin"] == pin), None)


def log(key, amount=None):
    h = cur["history"]
    h.append((datetime.now().strftime("%d-%m-%Y %H:%M:%S"), key, amount, cur["balance"]))
    del h[:-5]  # keep last 5


# ---------- GUI HELPERS ----------
root = tk.Tk()
root.title("IIT Patna ATM")
scale = root.winfo_fpixels("1i") / 96  # display scaling (100% = 1.0, 125% = 1.25 ...)
root.geometry(f"{int(420 * scale)}x{min(int(720 * scale), root.winfo_screenheight() - 80)}")
root.resizable(False, False)
root.configure(bg=BG)
FAMS = set(tkfont.families())


def F(size, bold=True, text=""):
    """Arial for English; a Devanagari-capable font for Hindi (or any Hindi text)."""
    name = "Arial"
    if lang or any("\u0900" <= c <= "\u097f" for c in text):
        name = next((n for n in ("Nirmala UI", "Mangal", "Noto Sans Devanagari",
                                 "Lohit Devanagari") if n in FAMS), "Arial")
    return (name, size, "bold" if bold else "normal")


header = tk.Label(root, text=t("title"), bg=P, fg="white", font=F(20), pady=18)
header.pack(fill="x")
frame = tk.Frame(root, bg=BG)
frame.pack(pady=10, fill="both", expand=True)
entry_var = tk.StringVar()


def clear():
    global ok_action
    ok_action = None
    for w in frame.winfo_children():
        w.destroy()
    entry_var.set("")


def label(text, size=12, color=P):
    tk.Label(frame, text=text, bg=BG, fg=color, font=F(size, text=text)).pack(pady=5)


def button(text, cmd, color=P, parent=None, width=24):
    b = tk.Button(parent or frame, text=text, command=cmd, bg=color, fg="white",
                  activebackground=color, activeforeground="white", font=F(11, text=text),
                  width=width, height=2, relief="flat", cursor="hand2")
    if parent is None:
        b.pack(pady=4)
    return b


def toggle(redraw):
    global lang
    lang = 1 - lang
    header.config(text=t("title"), font=F(20))
    redraw()


def press(key):
    v = entry_var.get()
    if key == "C":
        entry_var.set("")
    elif key == "<":
        entry_var.set(v[:-1])
    elif len(v) < max_len:
        entry_var.set(v + key)


def keypad():
    pad = tk.Frame(frame, bg=BG)
    pad.pack(pady=6)
    for i, k in enumerate("123456789C0<"):
        tk.Button(pad, text=k, width=6, height=2, bg="white", fg=P, relief="groove",
                  font=("Arial", 12, "bold"), command=lambda k=k: press(k)).grid(
                      row=i // 3, column=i % 3, padx=4, pady=3)


def on_key(e):
    """Physical keyboard: digits, Backspace, Enter (only on entry screens)."""
    if not ok_action:
        return
    if e.char.isascii() and e.char.isdigit():
        press(e.char)
    elif e.keysym == "BackSpace":
        press("<")
    elif e.keysym in ("Return", "KP_Enter"):
        ok_action()


def entry_screen(title, prompt, ok_cmd, back_cmd=None, secret=False, limit=4, msg="", btn="enter"):
    """One reusable screen: title + prompt + keypad entry + OK (+ Back) button."""
    global max_len, ok_action
    max_len = limit
    clear()
    ok_action = ok_cmd  # Enter key runs this
    label(t(title), 15)
    label(t(prompt), 11)
    tk.Entry(frame, textvariable=entry_var, show="*" if secret else "", state="readonly",
             font=("Arial", 20), width=12, justify="center").pack(pady=8)
    label(msg, 10, "red")
    keypad()
    button(t(btn), ok_cmd, G)
    if back_cmd:
        button(t("back"), back_cmd, GREY)


# ---------- LOGIN ----------
def pin_screen(msg=""):
    if locked:
        clear()
        label(t("locked"), 16, "red")
        return button(t("exit"), root.destroy, R)
    entry_screen("welcome", "enter_pin", check_pin, secret=True, msg=msg)
    button(t("lang"), lambda: toggle(pin_screen), GREY)
    button(t("exit"), quit_app, R)


def check_pin():
    global cur, wrong, locked
    pin = entry_var.get()
    if len(pin) != 4:
        return pin_screen(t("need4"))
    cur = find(pin)
    if cur:
        wrong = 0
        return menu()
    wrong += 1
    if wrong >= 3:
        locked = True
        messagebox.showerror(t("title"), t("locked"))
        pin_screen()
    else:
        pin_screen(t("wrong_pin", n=3 - wrong))


def logout(msg="logged_out"):
    global cur
    cur = None
    pin_screen(t(msg))


def quit_app():
    if messagebox.askyesno(t("exit"), t("exit_ask")):
        root.destroy()


# ---------- MENU (balance hidden) ----------
def menu():
    clear()
    label(t("welcome_user", name=cur["holder"]), 16)
    label(t("select"), 11)
    items = [("bal", show_balance, P), ("dep", lambda: amount_screen("dep"), P),
             ("wd", lambda: amount_screen("wd"), P), ("stmt", statement, P),
             ("chpin", change_pin, P), ("lang", lambda: toggle(menu), GREY),
             ("logout", logout, R)]
    grid = tk.Frame(frame, bg=BG)  # buttons in 2 columns
    grid.pack(pady=8)
    for i, (key, cmd, color) in enumerate(items):
        last = i == len(items) - 1 and i % 2 == 0  # lone last button spans both columns
        button(t(key), cmd, color, grid, 16).grid(
            row=i // 2, column=i % 2, columnspan=2 if last else 1, sticky="ew", padx=5, pady=5)


def show_balance():
    clear()
    label(t("bal"), 17)
    label(t("bal_msg"), 11)
    label(f"Rs. {cur['balance']:,.2f}", 26, G)
    button(t("back"), menu, GREY)


# ---------- DEPOSIT / WITHDRAW ----------
def amount_screen(kind, msg=""):
    entry_screen(kind, "amount", lambda: confirm(kind), menu, limit=6, msg=msg, btn="ok")


def confirm(kind):
    v = entry_var.get()
    a = int(v) if v else 0
    err = ("bad_amt" if a <= 0 else
           "max_dep" if kind == "dep" and a > MAX_DEP else
           "max_wd" if kind == "wd" and a > MAX_WD else
           "mult" if kind == "wd" and a % MULT else
           "insuf" if kind == "wd" and a > cur["balance"] else None)
    if err:
        return amount_screen(kind, t(err, n=LIM.get(err)))
    cur["balance"] += a if kind == "dep" else -a
    log("a_" + kind, a)
    messagebox.showinfo(t("success"), t("done_" + kind, v=a))
    menu()


# ---------- CHANGE PIN (step 1: old, 2: new, 3: confirm) ----------
def change_pin(step=1, new="", msg="", tries=0):
    back = menu if step == 1 else (lambda: change_pin(step - 1))
    entry_screen("chpin", ("cp_old", "cp_new", "cp_conf")[step - 1],
                 lambda: pin_step(step, new, tries), back, True, 4, msg,
                 "next" if step < 3 else "ok")


def pin_step(step, new, tries):
    v = entry_var.get()
    if len(v) != 4:
        return change_pin(step, new, t("need4"), tries)
    if step == 1:
        if v == cur["pin"]:
            return change_pin(2)
        if tries + 1 >= 3:
            return logout("cp_out")
        return change_pin(1, "", t("cp_wrong", n=2 - tries), tries + 1)
    if step == 2:
        if v == cur["pin"]:
            return change_pin(2, "", t("cp_same"))
        if find(v):
            return change_pin(2, "", t("cp_taken"))
        return change_pin(3, v)
    if v != new:
        return change_pin(2, "", t("cp_mismatch"))
    cur["pin"] = v  # <-- new PIN is stored here
    messagebox.showinfo(t("success"), t("cp_ok"))
    menu()


# ---------- MINI STATEMENT ----------
def statement():
    clear()
    label(t("stmt"), 17)
    if not cur["history"]:
        label(t("none"))
    for date, key, amount, bal in reversed(cur["history"]):
        action = t(key) + (f": Rs. {amount}" if amount else "")
        bal_text = t("stmt_bal", v=f"{bal:,.2f}")
        tk.Label(frame, text=f"{date}\n{action}\n{bal_text}", bg="white", fg=P,
                 font=F(9, False), justify="left", anchor="w", padx=8, pady=5).pack(
                     fill="x", padx=15, pady=3)
    button(t("back"), menu, GREY)


root.bind("<Key>", on_key)
root.protocol("WM_DELETE_WINDOW", quit_app)
pin_screen()
root.mainloop()