import tkinter as tk
from tkinter import ttk, messagebox

class AddEntityDialog(tk.Toplevel):
    def __init__(self, parent, title, fields, on_save):
        super(AddEntityDialog, self).__init__(parent)
        self.title(title)
        self.on_save = on_save
        self.vars = {}
        frm = ttk.Frame(self, padding=10); frm.pack(fill="both", expand=True)
        for label, default in fields:
            ttk.Label(frm, text=label).pack(anchor="w", pady=(6,0))
            v = tk.StringVar(value=(default if default is not None else ""))
            ttk.Entry(frm, textvariable=v).pack(fill="x", pady=2)
            self.vars[label] = v
        ttk.Button(frm, text="Save", command=self._save).pack(pady=8)

    def _save(self):
        data = {}
        for label, var in self.vars.items():
            data[label] = var.get().strip()
        try:
            self.on_save(data)
            messagebox.showinfo("Saved", "Record saved.")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", str(e))

class UpdateEntityDialog(tk.Toplevel):
    def __init__(self, parent, title, table, pk_col, pk_value, fields, on_update, query_one_func):
        super(UpdateEntityDialog, self).__init__(parent)
        self.title(title)
        self.on_update = on_update
        self.vars = {}
        frm = ttk.Frame(self, padding=10); frm.pack(fill="both", expand=True)
        cols = ",".join([col for (label, col) in fields])
        sql = "SELECT {} FROM {} WHERE {} = ?".format(cols, table, pk_col)
        row = query_one_func(sql, (pk_value,))
        i = 0
        for (label, col) in fields:
            curval = ""
            if row is not None and i < len(row):
                curval = row[i]
            ttk.Label(frm, text=label).pack(anchor="w", pady=(6,0))
            v = tk.StringVar(value=(curval if curval is not None else ""))
            ttk.Entry(frm, textvariable=v).pack(fill="x", pady=2)
            self.vars[col] = v
            i += 1
        ttk.Button(frm, text="Update", command=self._update).pack(pady=8)

    def _update(self):
        data = {}
        for col, var in self.vars.items():
            data[col] = var.get().strip()
        try:
            self.on_update(data)
            messagebox.showinfo("Updated", "Record updated.")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", str(e))
