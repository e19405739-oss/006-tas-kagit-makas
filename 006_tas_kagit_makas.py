import random, tkinter as tk

root = tk.Tk()
root.title("006 - Taş Kağıt Makas")
root.geometry("320x240")
lbl = tk.Label(root, text="Seçiminizi yapın!", font=("Arial", 12)); lbl.pack(pady=15)

def oyna(secim):
    pc = random.choice(["Taş", "Kağıt", "Makas"])
    res = "Berabere!" if secim == pc else "Kazandınız!" if (secim, pc) in [("Taş","Makas"),("Kağıt","Taş"),("Makas","Kağıt")] else "PC Kazandı!"
    lbl.config(text=f"Siz: {secim} | PC: {pc}
{res}")

for s in ["Taş", "Kağıt", "Makas"]:
    tk.Button(root, text=s, width=12, command=lambda x=s: oyna(x)).pack(pady=3)
root.mainloop()