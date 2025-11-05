import tkinter as tk
from tkinter import ttk, messagebox
import datetime
from db import get_conn, query_all, query_one, execute
from utils import format_currency
from dialogs import AddEntityDialog, UpdateEntityDialog

class GymApp(tk.Tk):
    def __init__(self):
        super(GymApp, self).__init__()
        self.title("Gym Manager")
        self.geometry("1100x660")
        self.create_ui()
        self.populate_all()

    def create_ui(self):
        top = ttk.Frame(self, padding=8); top.pack(side="top", fill="x")
        ttk.Label(top, text="Gym Manager", font=("Helvetica", 16, "bold")).pack(side="left")
        ttk.Button(top, text="Refresh", command=self.populate_all).pack(side="right")

        self.nb = ttk.Notebook(self); self.nb.pack(fill="both", expand=True, padx=6, pady=6)
        tabs = ["Members","Plans","Payments","Trainers","Sessions","Attendance","Equipment","Maintenance","Staff","Feedback"]
        self.tabs = {}
        for t in tabs:
            f = ttk.Frame(self.nb); self.nb.add(f, text=t); self.tabs[t] = f

        self._setup_members(); self._setup_plans(); self._setup_payments()
        self._setup_trainers(); self._setup_sessions(); self._setup_attendance()
        self._setup_equipment(); self._setup_maintenance(); self._setup_staff(); self._setup_feedback()

    def _list_view(self, parent, columns, headings):
        frame = ttk.Frame(parent); frame.pack(fill="both", expand=True)
        top = ttk.Frame(frame); top.pack(side="top", fill="x")
        btnframe = ttk.Frame(top); btnframe.pack(side="left")
        tree = ttk.Treeview(frame, columns=columns, show="headings", selectmode="browse")
        for col, hd in zip(columns, headings):
            tree.heading(col, text=hd); tree.column(col, width=130, anchor="w")
        vs = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vs.set)
        tree.pack(side="left", fill="both", expand=True)
        vs.pack(side="right", fill="y")
        return tree, btnframe

    def _setup_members(self):
        cols = ("Member_ID","First_Name","Last_Name","Phone","Email","Membership","Status")
        tree, btnf = self._list_view(self.tabs["Members"], cols, ("ID","First","Last","Phone","Email","Plan","Status"))
        ttk.Button(btnf, text="Add", command=self._add_member).pack(side="left", padx=3)
        ttk.Button(btnf, text="View", command=lambda: self._view_selected(tree, "Member")).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Member", "Member_ID", [("First Name","First_Name"),("Last Name","Last_Name"),("Gender","Gender"),("Date of Birth","Date_of_Birth"),("Contact Number","Contact_Number"),("Email","Email"),("Address","Address"),("Membership Type","Membership_Type"),("Membership Status","Membership_Status"),("Emergency Contact Name","Emergency_Contact_Name"),("Emergency Contact Number","Emergency_Contact_Number")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Member", "Member_ID")).pack(side="left", padx=3)
        tree.bind("<Double-1>", lambda e: self._view_selected(tree, "Member"))
        self.members_tree = tree

    def _setup_plans(self):
        cols = ("Plan_ID","Plan_Name","Duration","Fee")
        tree, btnf = self._list_view(self.tabs["Plans"], cols, ("ID","Name","Months","Fee (INR)"))
        ttk.Button(btnf, text="Add", command=self._add_plan).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Membership_Plan", "Plan_ID", [("Plan Name","Plan_Name"),("Duration Months","Duration_Months"),("Fee","Fee"),("Description","Description")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Membership_Plan", "Plan_ID")).pack(side="left", padx=3)
        self.plans_tree = tree

    def _setup_payments(self):
        cols = ("Payment_ID","Member","Plan","Date","Amount","Mode","Status")
        tree, btnf = self._list_view(self.tabs["Payments"], cols, ("ID","Member","Plan","Date","Amount (INR)","Mode","Status"))
        ttk.Button(btnf, text="Add", command=self._add_payment).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Payment", "Payment_ID", [("Member ID","Member_ID"),("Plan ID","Plan_ID"),("Payment Date","Payment_Date"),("Amount","Amount"),("Payment Mode","Payment_Mode"),("Transaction ID","Transaction_ID"),("Payment Status","Payment_Status")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Payment", "Payment_ID")).pack(side="left", padx=3)
        self.payments_tree = tree

    def _setup_trainers(self):
        cols = ("Trainer_ID","First_Name","Last_Name","Specialization","Phone","Email","Salary","Status")
        tree, btnf = self._list_view(self.tabs["Trainers"], cols, ("ID","First","Last","Spec","Phone","Email","Salary (INR)","Status"))
        ttk.Button(btnf, text="Add", command=self._add_trainer).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Trainer", "Trainer_ID", [("First Name","First_Name"),("Last Name","Last_Name"),("Gender","Gender"),("Contact Number","Contact_Number"),("Email","Email"),("Specialization","Specialization"),("Salary","Salary"),("Availability Status","Availability_Status")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Trainer", "Trainer_ID")).pack(side="left", padx=3)
        self.trainers_tree = tree

    def _setup_sessions(self):
        cols = ("Session_ID","Name","Trainer","Type","Date","Start","End","Location")
        tree, btnf = self._list_view(self.tabs["Sessions"], cols, ("ID","Name","Trainer","Type","Date","Start","End","Location"))
        ttk.Button(btnf, text="Add", command=self._add_session).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Training_Session", "Session_ID", [("Trainer ID","Trainer_ID"),("Session Name","Session_Name"),("Session Type","Session_Type"),("Schedule Date","Schedule_Date"),("Start Time","Start_Time"),("End Time","End_Time"),("Location","Location"),("Max Participants","Max_Participants")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Training_Session", "Session_ID")).pack(side="left", padx=3)
        self.sessions_tree = tree

    def _setup_attendance(self):
        cols = ("Attendance_ID","Member","Session","Check_In","Check_Out","Date")
        tree, btnf = self._list_view(self.tabs["Attendance"], cols, ("ID","Member","Session","In","Out","Date"))
        ttk.Button(btnf, text="Add", command=self._add_attendance).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Attendance", "Attendance_ID", [("Member ID","Member_ID"),("Session ID","Session_ID"),("Check In Time","Check_In_Time"),("Check Out Time","Check_Out_Time"),("Attendance Date","Attendance_Date")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Attendance", "Attendance_ID")).pack(side="left", padx=3)
        self.attendance_tree = tree

    def _setup_equipment(self):
        cols = ("Equipment_ID","Name","Category","Purchase","Condition","Last_Maint")
        tree, btnf = self._list_view(self.tabs["Equipment"], cols, ("ID","Name","Category","Purchase","Condition","Last Maint"))
        ttk.Button(btnf, text="Add", command=self._add_equipment).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Equipment", "Equipment_ID", [("Name","Equipment_Name"),("Category","Category"),("Purchase Date","Purchase_Date"),("Condition Status","Condition_Status"),("Last Maintenance Date","Last_Maintenance_Date")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Equipment", "Equipment_ID")).pack(side="left", padx=3)
        self.equipment_tree = tree

    def _setup_maintenance(self):
        cols = ("Maintenance_ID","Equipment","Date","Desc","Technician","Cost")
        tree, btnf = self._list_view(self.tabs["Maintenance"], cols, ("ID","Equipment","Date","Description","Technician","Cost (INR)"))
        ttk.Button(btnf, text="Add", command=self._add_maintenance).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Maintenance_Record", "Maintenance_ID", [("Equipment ID","Equipment_ID"),("Maintenance Date","Maintenance_Date"),("Description","Description"),("Technician Name","Technician_Name"),("Cost","Cost")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Maintenance_Record", "Maintenance_ID")).pack(side="left", padx=3)
        self.maintenance_tree = tree

    def _setup_staff(self):
        cols = ("Staff_ID","First","Last","Role","Phone","Email","Salary","Shift")
        tree, btnf = self._list_view(self.tabs["Staff"], cols, ("ID","First","Last","Role","Phone","Email","Salary (INR)","Shift"))
        ttk.Button(btnf, text="Add", command=self._add_staff).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Staff", "Staff_ID", [("First Name","First_Name"),("Last Name","Last_Name"),("Role","Role"),("Contact Number","Contact_Number"),("Email","Email"),("Salary","Salary"),("Shift Timing","Shift_Timing")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Staff", "Staff_ID")).pack(side="left", padx=3)
        self.staff_tree = tree

    def _setup_feedback(self):
        cols = ("Feedback_ID","Member","Trainer","Date","Rating","Comments")
        tree, btnf = self._list_view(self.tabs["Feedback"], cols, ("ID","Member","Trainer","Date","Rating","Comments"))
        ttk.Button(btnf, text="Add", command=self._add_feedback).pack(side="left", padx=3)
        ttk.Button(btnf, text="Edit", command=lambda: self._update_selected(tree, "Feedback", "Feedback_ID", [("Member ID","Member_ID"),("Trainer ID","Trainer_ID"),("Feedback Date","Feedback_Date"),("Rating","Rating"),("Comments","Comments")])).pack(side="left", padx=3)
        ttk.Button(btnf, text="Delete", command=lambda: self._delete_selected(tree, "Feedback", "Feedback_ID")).pack(side="left", padx=3)
        self.feedback_tree = tree

    def populate_all(self):
        self._populate_members(); self._populate_plans(); self._populate_payments()
        self._populate_trainers(); self._populate_sessions(); self._populate_attendance()
        self._populate_equipment(); self._populate_maintenance(); self._populate_staff(); self._populate_feedback()

    def _populate_tree(self, tree, rows):
        tree.delete(*tree.get_children())
        for r in rows:
            tree.insert("", "end", values=r)

    def _populate_members(self):
        rows = query_all("Member", cols="Member_ID, First_Name, Last_Name, Contact_Number, Email, Membership_Type, Membership_Status")
        self._populate_tree(self.members_tree, rows)

    def _populate_plans(self):
        rows = query_all("Membership_Plan", cols="Plan_ID, Plan_Name, Duration_Months, Fee")
        formatted = []
        for r in rows:
            fee = r[3]
            r2 = (r[0], r[1], r[2], format_currency(fee))
            formatted.append(r2)
        self._populate_tree(self.plans_tree, formatted)

    def _populate_payments(self):
        sql = ("SELECT p.Payment_ID, coalesce(m.First_Name||' '||m.Last_Name,'(unknown)') as member, coalesce(pl.Plan_Name,'(none)') as plan, p.Payment_Date, p.Amount, p.Payment_Mode, p.Payment_Status "
               "FROM Payment p LEFT JOIN Member m ON p.Member_ID = m.Member_ID LEFT JOIN Membership_Plan pl ON p.Plan_ID = pl.Plan_ID ORDER BY p.Payment_ID")
        conn = get_conn(); cur = conn.cursor(); cur.execute(sql); rows = cur.fetchall(); conn.close()
        formatted = []
        for r in rows:
            amt = r[4]
            r2 = (r[0], r[1], r[2], r[3], format_currency(amt), r[5], r[6])
            formatted.append(r2)
        self._populate_tree(self.payments_tree, formatted)

    def _populate_trainers(self):
        rows = query_all("Trainer", cols="Trainer_ID, First_Name, Last_Name, Specialization, Contact_Number, Email, Salary, Availability_Status")
        formatted = []
        for r in rows:
            sal = r[6]
            r2 = (r[0], r[1], r[2], r[3], r[4], r[5], format_currency(sal), r[7])
            formatted.append(r2)
        self._populate_tree(self.trainers_tree, formatted)

    def _populate_sessions(self):
        sql = ("SELECT s.Session_ID, s.Session_Name, coalesce(t.First_Name||' '||t.Last_Name,'(unassigned)') as trainer, s.Session_Type, s.Schedule_Date, s.Start_Time, s.End_Time, s.Location "
               "FROM Training_Session s LEFT JOIN Trainer t ON s.Trainer_ID = t.Trainer_ID ORDER BY s.Schedule_Date DESC")
        conn = get_conn(); cur = conn.cursor(); cur.execute(sql); rows = cur.fetchall(); conn.close()
        self._populate_tree(self.sessions_tree, rows)

    def _populate_attendance(self):
        sql = ("SELECT a.Attendance_ID, coalesce(m.First_Name||' '||m.Last_Name,'(unknown)') as member, coalesce(s.Session_Name,'(unknown)') as session, a.Check_In_Time, a.Check_Out_Time, a.Attendance_Date "
               "FROM Attendance a LEFT JOIN Member m ON a.Member_ID = m.Member_ID LEFT JOIN Training_Session s ON a.Session_ID = s.Session_ID ORDER BY a.Attendance_Date DESC")
        conn = get_conn(); cur = conn.cursor(); cur.execute(sql); rows = cur.fetchall(); conn.close()
        self._populate_tree(self.attendance_tree, rows)

    def _populate_equipment(self):
        rows = query_all("Equipment", cols="Equipment_ID, Equipment_Name, Category, Purchase_Date, Condition_Status, Last_Maintenance_Date")
        self._populate_tree(self.equipment_tree, rows)

    def _populate_maintenance(self):
        sql = ("SELECT m.Maintenance_ID, coalesce(e.Equipment_Name,'(unknown)') as equipment, m.Maintenance_Date, m.Description, m.Technician_Name, m.Cost "
               "FROM Maintenance_Record m LEFT JOIN Equipment e ON m.Equipment_ID = e.Equipment_ID ORDER BY m.Maintenance_Date DESC")
        conn = get_conn(); cur = conn.cursor(); cur.execute(sql); rows = cur.fetchall(); conn.close()
        formatted = []
        for r in rows:
            cost = r[5]
            r2 = (r[0], r[1], r[2], r[3], r[4], format_currency(cost))
            formatted.append(r2)
        self._populate_tree(self.maintenance_tree, formatted)

    def _populate_staff(self):
        rows = query_all("Staff", cols="Staff_ID, First_Name, Last_Name, Role, Contact_Number, Email, Salary, Shift_Timing")
        formatted = []
        for r in rows:
            sal = r[6]
            r2 = (r[0], r[1], r[2], r[3], r[4], r[5], format_currency(sal), r[7])
            formatted.append(r2)
        self._populate_tree(self.staff_tree, formatted)

    def _populate_feedback(self):
        sql = ("SELECT f.Feedback_ID, coalesce(m.First_Name||' '||m.Last_Name,'(unknown)') as member, coalesce(t.First_Name||' '||t.Last_Name,'(none)') as trainer, f.Feedback_Date, f.Rating, f.Comments "
               "FROM Feedback f LEFT JOIN Member m ON f.Member_ID = m.Member_ID LEFT JOIN Trainer t ON f.Trainer_ID = t.Trainer_ID ORDER BY f.Feedback_Date DESC")
        conn = get_conn(); cur = conn.cursor(); cur.execute(sql); rows = cur.fetchall(); conn.close()
        self._populate_tree(self.feedback_tree, rows)

    def _view_selected(self, tree, entity):
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a row to view.")
            return
        item = tree.item(sel[0])["values"]
        pk = item[0]
        if entity == "Member":
            row = query_one("SELECT * FROM Member WHERE Member_ID = ?", (pk,))
            if not row:
                messagebox.showinfo("Not found", "Record not found")
                return
            labels = ["Member_ID","First_Name","Last_Name","Gender","Date_of_Birth","Contact_Number","Email","Address","Join_Date","Membership_Type","Membership_Status","Emergency_Contact_Name","Emergency_Contact_Number"]
            txt = []
            i = 0
            for k in labels:
                txt.append("{}: {}".format(k, row[i]))
                i += 1
            messagebox.showinfo("Member Details", "\n".join(txt))
        else:
            messagebox.showinfo("View", "View not available for this entity.")

    def _delete_selected(self, tree, table, pk_col):
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a row to delete.")
            return
# (file continues — trimmed here for brevity in this cell)
        item = tree.item(sel[0])["values"]
        pk_val = item[0]
        if not messagebox.askyesno("Confirm", "Delete ID {0} from {1}?".format(pk_val, table)):
            return
        try:
            execute("DELETE FROM {} WHERE {} = ?".format(table, pk_col), (pk_val,))
            self.populate_all()
            messagebox.showinfo("Deleted", "Record deleted.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _update_selected(self, tree, table, pk_col, fields):
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a row to update.")
            return
        item = tree.item(sel[0])["values"]
        pk_val = item[0]
        def on_update(data):
            set_parts = []; params = []
            for col, val in data.items():
                set_parts.append("{} = ?".format(col))
                params.append(val if val != "" else None)
            params.append(pk_val)
            sql = "UPDATE {} SET {} WHERE {} = ?".format(table, ", ".join(set_parts), pk_col)
            execute(sql, tuple(params))
            self.populate_all()
        UpdateEntityDialog(self, "Update {0}".format(table), table, pk_col, pk_val, fields, on_update, query_one)

    # ---------- Add flows ----------
    def _add_member(self):
        fields = [("First Name",""),("Last Name",""),("Gender",""),("Date of Birth (YYYY-MM-DD)",""),("Phone","+91"),("Email",""),("Address",""),("Membership Type","Monthly"),("Emergency Name",""),("Emergency Phone","+91")]
        def on_save(d):
            if not d["First Name"] or not d["Last Name"]:
                raise ValueError("First and Last required")
            execute("INSERT INTO Member (First_Name, Last_Name, Gender, Date_of_Birth, Contact_Number, Email, Address, Join_Date, Membership_Type, Membership_Status, Emergency_Contact_Name, Emergency_Contact_Number) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                    (d["First Name"], d["Last Name"], d["Gender"], d["Date of Birth (YYYY-MM-DD)"] or None, d["Phone"], d["Email"], d["Address"], datetime.date.today().isoformat(), d["Membership Type"], "Active", d["Emergency Name"], d["Emergency Phone"]))
            self._populate_members()
        AddEntityDialog(self, "Add Member", fields, on_save)

    def _add_plan(self):
        fields = [("Plan Name",""),("Duration Months","1"),("Fee (INR)","0.0"),("Description","")]
        def on_save(d):
            execute("INSERT INTO Membership_Plan (Plan_Name, Duration_Months, Fee, Description) VALUES (?,?,?,?)", (d["Plan Name"], int(d["Duration Months"] or 0), float(d["Fee (INR)"] or 0.0), d["Description"]))
            self._populate_plans()
        AddEntityDialog(self, "Add Plan", fields, on_save)

    def _add_payment(self):
        fields = [("Member ID",""),("Plan ID",""),("Amount (INR)","0.0"),("Payment Mode","Cash"),("Transaction ID",""),("Payment Status","Completed")]
        def on_save(d):
            execute("INSERT INTO Payment (Member_ID, Plan_ID, Payment_Date, Amount, Payment_Mode, Transaction_ID, Payment_Status) VALUES (?,?,?,?,?,?,?)",
                    (int(d["Member ID"]) if d["Member ID"] else None, int(d["Plan ID"]) if d["Plan ID"] else None, datetime.date.today().isoformat(), float(d["Amount (INR)"] or 0.0), d["Payment Mode"], d["Transaction ID"], d["Payment Status"]))
            self._populate_payments()
        AddEntityDialog(self, "Add Payment", fields, on_save)

    def _add_trainer(self):
        fields = [("First Name",""),("Last Name",""),("Gender",""),("Phone","+91"),("Email",""),("Specialization",""),("Salary (INR)","20000.0"),("Availability","Available")]
        def on_save(d):
            execute("INSERT INTO Trainer (First_Name, Last_Name, Gender, Contact_Number, Email, Specialization, Salary, Hire_Date, Availability_Status) VALUES (?,?,?,?,?,?,?,?,?)",
                    (d["First Name"], d["Last Name"], d["Gender"], d["Phone"], d["Email"], d["Specialization"], float(d["Salary (INR)"] or 0.0), datetime.date.today().isoformat(), d["Availability"]))
            self._populate_trainers()
        AddEntityDialog(self, "Add Trainer", fields, on_save)

    def _add_session(self):
        fields = [("Session Name",""),("Trainer ID",""),("Type","Group"),("Date (YYYY-MM-DD)",(datetime.date.today()+datetime.timedelta(days=1)).isoformat()),("Start Time","07:00"),("End Time","08:00"),("Location","Studio A"),("Max Participants","20")]
        def on_save(d):
            execute("INSERT INTO Training_Session (Trainer_ID, Session_Name, Session_Type, Schedule_Date, Start_Time, End_Time, Location, Max_Participants) VALUES (?,?,?,?,?,?,?,?)",
                    (int(d["Trainer ID"]) if d["Trainer ID"] else None, d["Session Name"], d["Type"], d["Date (YYYY-MM-DD)"], d["Start Time"], d["End Time"], d["Location"], int(d["Max Participants"] or 0)))
            self._populate_sessions()
        AddEntityDialog(self, "Add Session", fields, on_save)

    def _add_attendance(self):
        fields = [("Member ID",""),("Session ID",""),("Check-In (ISO)",""),("Check-Out (ISO)",""),("Date (YYYY-MM-DD)",datetime.date.today().isoformat())]
        def on_save(d):
            execute("INSERT INTO Attendance (Member_ID, Session_ID, Check_In_Time, Check_Out_Time, Attendance_Date) VALUES (?,?,?,?,?)",
                    (int(d["Member ID"]) if d["Member ID"] else None, int(d["Session ID"]) if d["Session ID"] else None, d["Check-In (ISO)"] or None, d["Check-Out (ISO)"] or None, d["Date (YYYY-MM-DD)"]))
            self._populate_attendance()
        AddEntityDialog(self, "Add Attendance", fields, on_save)

    def _add_equipment(self):
        fields = [("Name",""),("Category","Cardio"),("Purchase Date (YYYY-MM-DD)", datetime.date.today().isoformat()),("Condition","Good"),("Last Maintenance (YYYY-MM-DD)","")]
        def on_save(d):
            execute("INSERT INTO Equipment (Equipment_Name, Category, Purchase_Date, Condition_Status, Last_Maintenance_Date) VALUES (?,?,?,?,?)",
                    (d["Name"], d["Category"], d["Purchase Date (YYYY-MM-DD)"] or None, d["Condition"], d["Last Maintenance (YYYY-MM-DD)"] or None))
            self._populate_equipment()
        AddEntityDialog(self, "Add Equipment", fields, on_save)

    def _add_maintenance(self):
        fields = [("Equipment ID",""),("Maintenance Date (YYYY-MM-DD)", datetime.date.today().isoformat()),("Description",""),("Technician",""),("Cost (INR)","0.0")]
        def on_save(d):
            execute("INSERT INTO Maintenance_Record (Equipment_ID, Maintenance_Date, Description, Technician_Name, Cost) VALUES (?,?,?,?,?)",
                    (int(d["Equipment ID"]) if d["Equipment ID"] else None, d["Maintenance Date (YYYY-MM-DD)"], d["Description"], d["Technician"], float(d["Cost (INR)"] or 0.0)))
            self._populate_maintenance()
        AddEntityDialog(self, "Add Maintenance", fields, on_save)

    def _add_staff(self):
        fields = [("First Name",""),("Last Name",""),("Role",""),("Phone","+91"),("Email",""),("Salary (INR)","12000.0"),("Shift","Morning")]
        def on_save(d):
            execute("INSERT INTO Staff (First_Name, Last_Name, Role, Contact_Number, Email, Salary, Hire_Date, Shift_Timing) VALUES (?,?,?,?,?,?,?,?)",
                    (d["First Name"], d["Last Name"], d["Role"], d["Phone"], d["Email"], float(d["Salary (INR)"] or 0.0), datetime.date.today().isoformat(), d["Shift"]))
            self._populate_staff()
        AddEntityDialog(self, "Add Staff", fields, on_save)

    def _add_feedback(self):
        fields = [("Member ID",""),("Trainer ID (optional)",""),("Rating (1-5)","5"),("Comments","")]
        def on_save(d):
            execute("INSERT INTO Feedback (Member_ID, Trainer_ID, Feedback_Date, Rating, Comments) VALUES (?,?,?,?,?)",
                    (int(d["Member ID"]) if d["Member ID"] else None, int(d["Trainer ID (optional)"]) if d["Trainer ID (optional)"] else None, datetime.date.today().isoformat(), int(d["Rating (1-5)"] or 0), d["Comments"]))
            self._populate_feedback()
        AddEntityDialog(self, "Add Feedback", fields, on_save)

class Splash(tk.Tk):
    def __init__(self):
        super(Splash, self).__init__()
        self.title("Welcome to Gym Manager")
        self.geometry("640x360")
        self.configure(bg="#1f4068")
        frm = ttk.Frame(self, padding=20); frm.place(relx=0.5, rely=0.5, anchor="center")
        lbl = tk.Label(frm, text="Welcome to Gym Manager", font=("Helvetica", 28, "bold"), fg="#fff", bg="#1f4068")
        lbl.pack(pady=(0,8))
        sub = tk.Label(frm, text="Organize members, trainers, sessions and payments with ease — your fitness studio's digital companion.", font=("Helvetica", 11), fg="#dbe7ff", bg="#1f4068", wraplength=520, justify="center")
        sub.pack(pady=(0,18))
        btn_enter = tk.Button(frm, text="Enter App", width=20, bg="#f6c85f", font=("Helvetica", 12, "bold"), command=self.enter)
        btn_enter.pack(pady=6)
        btn_quit = tk.Button(frm, text="Quit", width=20, command=self.quit)
        btn_quit.pack(pady=6)
        self.update_idletasks()
        w = self.winfo_width(); h = self.winfo_height(); ws = self.winfo_screenwidth(); hs = self.winfo_screenheight()
        x = (ws/2) - (w/2); y = (hs/2) - (h/2)
        self.geometry('+{}+{}'.format(int(x), int(y)))

    def enter(self):
        self.destroy()
        app = GymApp()
        app.mainloop()
