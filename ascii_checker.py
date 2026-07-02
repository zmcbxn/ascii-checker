import tkinter as tk
from tkinter import messagebox


def check():
    text = entry.get().strip()
    if not text.isdigit() or len(text) > 8:
        result_var.set("8자리 이하 숫자만 입력하세요.")
        return

    num = int(text)
    hex_bytes = []
    temp = num
    while temp > 0:
        hex_bytes.insert(0, temp & 0xFF)
        temp >>= 8
    if not hex_bytes:
        hex_bytes = [0]

    hex_str = " ".join(f"{b:02X}" for b in hex_bytes)
    extended = [f"{b:02X}({b})" for b in hex_bytes if b > 127]

    if extended:
        result_var.set(f"HEX: {hex_str}\n확장 ASCII 포함: {', '.join(extended)}")
    else:
        result_var.set(f"HEX: {hex_str}\n확장 ASCII 없음 (모두 0~127)")

    entry.select_range(0, tk.END)
    entry.focus()


root = tk.Tk()
root.title("ASCII Checker")
root.resizable(False, False)

frame = tk.Frame(root, padx=20, pady=20)
frame.pack()

tk.Label(frame, text="숫자 입력 (최대 8자리):").pack(anchor="w")

entry = tk.Entry(frame, width=20, font=("Helvetica", 14))
entry.pack(pady=(4, 8))
entry.focus()

tk.Button(frame, text="확인", command=check, width=10).pack()

result_var = tk.StringVar()
tk.Label(frame, textvariable=result_var, font=("Helvetica", 12), justify="left", fg="#333").pack(pady=(12, 0))

root.bind("<Return>", lambda e: check())

root.mainloop()
