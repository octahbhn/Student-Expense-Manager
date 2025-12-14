import tkinter as tk
from tkinter import ttk, messagebox
import datetime

# fungsi buat format angka pake titik ribuan
def format_rp(n):
    return "Rp" + f"{n:,.0f}".replace(",", ".")

# ==========================================
# CLASS TRANSACTION
# ==========================================
class Transaction:
    def __init__(self, id, amount, date, note):
        self.__id = id
        self.__amount = amount
        self.__date = date
        self.__note = note

    def get_id(self):
        return self.__id

    def get_amount(self):
        return self.__amount

    def get_date(self):
        return self.__date

    def get_note(self):
        return self.__note


# ==========================================
# CLASS EXPENSE
# ==========================================
class Expense(Transaction):
    def __init__(self, id, amount, date, note, category):
        super().__init__(id, amount, date, note)
        self.__category = category

    def get_category(self):
        return self.__category


# ==========================================
# CLASS INCOME
# ==========================================
class Income(Transaction):
    def __init__(self, id, amount, date, note, source):
        super().__init__(id, amount, date, note)
        self.__source = source

    def get_source(self):
        return self.__source


# ==========================================
# MANAGER
# ==========================================
class ExpenseManager:
    def __init__(self):
        self.transactions = []

    def add(self, trx):
        self.transactions.append(trx)

    def remove(self, id):
        before = len(self.transactions)
        self.transactions = [t for t in self.transactions if t.get_id() != id]
        return len(self.transactions) != before

    def clear_all(self):
        self.transactions.clear()

    def total_income(self):
        return sum(t.get_amount() for t in self.transactions if isinstance(t, Income))

    def total_expense(self):
        return sum(t.get_amount() for t in self.transactions if isinstance(t, Expense))

    def all(self):
        return self.transactions


# ==========================================
# GUI
# ==========================================
class App:
    def __init__(self, root):
        self.manager = ExpenseManager()
        self.counter = 1

        bg_main = "#FBD9E5"
        bg_card = "#FBD9E5"
        bg_button = "#C43670"

        root.title("Student Expense Manager ♡")
        root.geometry("900x560")
        root.configure(bg=bg_main)

        title = tk.Label(
            root,
            text="📘 Student Expense Manager",
            bg=bg_main,
            fg="#C43670",
            font=("Poppins", 20, "bold")
        )
        title.pack(pady=10)

        container = tk.Frame(root, bg=bg_main)
        container.pack(fill="both", expand=True, padx=20)

        # PANEL KIRI
        left = tk.Frame(container, bg=bg_card)
        left.pack(side="left", fill="y")

        def label(text, row):
            tk.Label(left, text=text, bg=bg_card, fg="#C43670",
                     font=("Poppins", 10)).grid(
                row=row, column=0, sticky="w", padx=12, pady=4
            )

        def entry(row, width=18):
            e = tk.Entry(left, width=width, relief="flat",
                         bg="#ffffff", fg="#C43670",
                         font=("Poppins", 10))
            e.grid(row=row, column=1, padx=8, pady=4, sticky="w")
            return e

        label("Jumlah (Rp)", 0)
        self.amount = entry(0)

        label("Tanggal", 1)
        self.date = entry(1)
        self.date.insert(0, datetime.date.today().isoformat())

        label("Catatan", 2)
        self.note = entry(2)

        label("Kategori/Sumber", 3)
        self.category = entry(3)

        # tombol tambah
        btn_expense = tk.Button(
            left, text="Pengeluaran", command=self.add_expense,
            bg=bg_button, fg="#FFFFFF", relief="flat",
            width=11, pady=4, font=("Poppins", 9, "bold"), cursor="hand2"
        )
        btn_expense.grid(row=4, column=0, padx=12, pady=6, sticky="w")

        btn_income = tk.Button(
            left, text="Pemasukan", command=self.add_income,
            bg=bg_button, fg="#FFFFFF", relief="flat",
            width=11, pady=4, font=("Poppins", 9, "bold"), cursor="hand2"
        )
        btn_income.grid(row=4, column=1, padx=8, pady=6, sticky="e")

        # tombol hapus
        label("Hapus ID", 5)
        self.delete_id = entry(5)

        btn_del = tk.Button(
            left, text="Hapus", command=self.delete,
            bg="#C43670", fg="#FFFFFF", relief="flat",
            width=11, pady=4, font=("Poppins", 9, "bold"), cursor="hand2"
        )
        btn_del.grid(row=6, column=0, padx=12, pady=6, sticky="w")

        btn_del_all = tk.Button(
            left, text="Hapus Semua", command=self.delete_all,
            bg="#C43670", fg="#FFFFFF", relief="flat",
            width=11, pady=4, font=("Poppins", 9, "bold"), cursor="hand2"
        )
        btn_del_all.grid(row=6, column=1, padx=8, pady=6, sticky="e")

        # summary card
        summary_frame = tk.Frame(left, bg="#FFFFFF",
                                 highlightthickness=1, highlightbackground="#C43670")
        summary_frame.grid(row=8, column=0, columnspan=2, padx=12, pady=(25, 5), sticky="we")

        title_sum = tk.Label(summary_frame, text="Ringkasan Keuangan",
                             bg="#FFFFFF", fg="#C43670", font=("Poppins", 10, "bold"))
        title_sum.pack(pady=(8, 4))

        self.sum_income = tk.Label(summary_frame, text="Pemasukan: Rp0",
                                   bg="#FFFFFF", fg="#C43670", font=("Poppins", 9))
        self.sum_income.pack(anchor="w", padx=12)

        self.sum_expense = tk.Label(summary_frame, text="Pengeluaran: Rp0",
                                    bg="#FFFFFF", fg="#C43670", font=("Poppins", 9))
        self.sum_expense.pack(anchor="w", padx=12, pady=(0, 8))

        # ==========================================
        # HIASAN KAWAII EMOTICON
        # ==========================================
        kawaii = tk.Frame(left, bg=bg_card)
        kawaii.grid(row=12, column=0, columnspan=2, pady=(25, 5))

        # garis tipis pink
        tk.Frame(kawaii, bg="#C43670", height=2, width=180).pack(pady=(0, 8))

        # emoticon kawaii
        cute_face = tk.Label(
            kawaii,
            text="(｡> ‿ <｡) ♡",
            bg=bg_card,
            fg="#C43670",
            font=("Poppins", 14, "bold")
        )
        cute_face.pack()

        # text cute
        cute_txt = tk.Label(
            kawaii,
            text="manage ur money pelan pelan ya bub ♡",
            bg=bg_card,
            fg="#C43670",
            font=("Poppins", 9, "italic")
        )
        cute_txt.pack(pady=(5, 5))


        # tabel kanan
        right = tk.Frame(container, bg=bg_main)
        right.pack(side="right", fill="both", expand=True, padx=(20, 0))

        style = ttk.Style()
        style.configure("Treeview",
                        background="#FFFFFF",
                        foreground="#000000",
                        rowheight=28,
                        fieldbackground="#FFFFFF",
                        font=("Poppins", 10))

        style.configure("Treeview.Heading",
                        background="#D9CFF0",
                        foreground="#000000",
                        font=("Poppins", 10, "bold"))

        columns = ("ID", "Tipe", "Jumlah", "Tanggal", "Catatan", "Kategori/Sumber")
        self.tree = ttk.Treeview(right, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")

        self.tree.pack(fill="both", expand=True)

        bottom = tk.Frame(root, bg=bg_main)
        bottom.pack(fill="x", pady=10)

        self.total_label = tk.Label(
            bottom,
            text="Total: Rp0",
            bg=bg_main,
            fg="#C43670",
            font=("Poppins", 12, "bold")
        )
        self.total_label.pack(anchor="e", padx=20)

        self._load_sample_data()

    # fungsi tambah
    def add_expense(self):
        try:
            raw = self.amount.get()
            raw = raw.replace(".", "")     # hapus titik ribuan biar bisa diproses
            amount = int(raw)

        except:
            messagebox.showerror("Error", "Jumlah harus angka")
            return

        trx = Expense(self.counter, amount, self.date.get(),
                      self.note.get(), self.category.get())
        self.manager.add(trx)
        self.counter += 1
        self.refresh()

    def add_income(self):
        try:
            amount = int(self.amount.get())
        except:
            messagebox.showerror("Error", "Jumlah harus angka")
            return

        trx = Income(self.counter, amount, self.date.get(),
                     self.note.get(), self.category.get())
        self.manager.add(trx)
        self.counter += 1
        self.refresh()

    # hapus
    def delete(self):
        try:
            id = int(self.delete_id.get())
        except:
            messagebox.showerror("Error", "ID harus angka")
            return

        success = self.manager.remove(id)
        if not success:
            messagebox.showinfo("Info", "ID tidak ditemukan")

        if len(self.manager.all()) == 0:
            self.counter = 1

        self.refresh()

    # hapus semua
    def delete_all(self):
        confirm = messagebox.askyesno("Konfirmasi", "Yakin hapus semua data?")
        if not confirm:
            return

        self.manager.clear_all()
        self.counter = 1
        self.refresh()

    # refresh table
    def refresh(self):
        for child in self.tree.get_children():
            self.tree.delete(child)

        for t in self.manager.all():
            tipe = "Pengeluaran" if isinstance(t, Expense) else "Pemasukan"
            kategori = t.get_category() if isinstance(t, Expense) else t.get_source()

            self.tree.insert("", "end", values=(
                t.get_id(),
                tipe,
                format_rp(t.get_amount()),
                t.get_date(),
                t.get_note(),
                kategori
            ))

        total = self.manager.total_income() - self.manager.total_expense()
        self.total_label.config(text=f"Total: {format_rp(total)}")

        self.sum_income.config(text=f"Pemasukan: {format_rp(self.manager.total_income())}")
        self.sum_expense.config(text=f"Pengeluaran: {format_rp(self.manager.total_expense())}")

    # sample data
    def _load_sample_data(self):
        samp1 = Income(self.counter, 1500000, "2025 10 01", "Beasiswa", "Beasiswa")
        self.counter += 1

        samp2 = Expense(self.counter, 25000, "2025 10 02", "Makan Siang", "Makan")
        self.counter += 1

        self.manager.add(samp1)
        self.manager.add(samp2)
        self.refresh()

# run
if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()