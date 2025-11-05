#!/usr/bin/env python3
import os
import sqlite3
import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "gym.db")

def get_conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    schema = """
    PRAGMA foreign_keys = ON;
    CREATE TABLE IF NOT EXISTS Member (
        Member_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        First_Name TEXT NOT NULL,
        Last_Name TEXT NOT NULL,
        Gender TEXT,
        Date_of_Birth TEXT,
        Contact_Number TEXT,
        Email TEXT,
        Address TEXT,
        Join_Date TEXT DEFAULT (DATE('now')),
        Membership_Type TEXT,
        Membership_Status TEXT,
        Emergency_Contact_Name TEXT,
        Emergency_Contact_Number TEXT
    );
    CREATE TABLE IF NOT EXISTS Membership_Plan (
        Plan_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Plan_Name TEXT NOT NULL,
        Duration_Months INTEGER,
        Fee REAL,
        Description TEXT
    );
    CREATE TABLE IF NOT EXISTS Payment (
        Payment_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Member_ID INTEGER,
        Plan_ID INTEGER,
        Payment_Date TEXT DEFAULT (DATE('now')),
        Amount REAL,
        Payment_Mode TEXT,
        Transaction_ID TEXT,
        Payment_Status TEXT,
        FOREIGN KEY (Member_ID) REFERENCES Member(Member_ID) ON DELETE SET NULL,
        FOREIGN KEY (Plan_ID) REFERENCES Membership_Plan(Plan_ID) ON DELETE SET NULL
    );
    CREATE TABLE IF NOT EXISTS Trainer (
        Trainer_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        First_Name TEXT NOT NULL,
        Last_Name TEXT NOT NULL,
        Gender TEXT,
        Contact_Number TEXT,
        Email TEXT,
        Specialization TEXT,
        Salary REAL,
        Hire_Date TEXT,
        Availability_Status TEXT
    );
    CREATE TABLE IF NOT EXISTS Training_Session (
        Session_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Trainer_ID INTEGER,
        Session_Name TEXT,
        Session_Type TEXT,
        Schedule_Date TEXT,
        Start_Time TEXT,
        End_Time TEXT,
        Location TEXT,
        Max_Participants INTEGER,
        FOREIGN KEY (Trainer_ID) REFERENCES Trainer(Trainer_ID) ON DELETE SET NULL
    );
    CREATE TABLE IF NOT EXISTS Attendance (
        Attendance_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Member_ID INTEGER,
        Session_ID INTEGER,
        Check_In_Time TEXT,
        Check_Out_Time TEXT,
        Attendance_Date TEXT,
        FOREIGN KEY (Member_ID) REFERENCES Member(Member_ID) ON DELETE CASCADE,
        FOREIGN KEY (Session_ID) REFERENCES Training_Session(Session_ID) ON DELETE SET NULL
    );
    CREATE TABLE IF NOT EXISTS Equipment (
        Equipment_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Equipment_Name TEXT,
        Category TEXT,
        Purchase_Date TEXT,
        Condition_Status TEXT,
        Last_Maintenance_Date TEXT
    );
    CREATE TABLE IF NOT EXISTS Maintenance_Record (
        Maintenance_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Equipment_ID INTEGER,
        Maintenance_Date TEXT,
        Description TEXT,
        Technician_Name TEXT,
        Cost REAL,
        FOREIGN KEY (Equipment_ID) REFERENCES Equipment(Equipment_ID) ON DELETE CASCADE
    );
    CREATE TABLE IF NOT EXISTS Staff (
        Staff_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        First_Name TEXT,
        Last_Name TEXT,
        Role TEXT,
        Contact_Number TEXT,
        Email TEXT,
        Salary REAL,
        Hire_Date TEXT,
        Shift_Timing TEXT
    );
    CREATE TABLE IF NOT EXISTS Feedback (
        Feedback_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Member_ID INTEGER,
        Trainer_ID INTEGER,
        Feedback_Date TEXT DEFAULT (DATE('now')),
        Rating INTEGER,
        Comments TEXT,
        FOREIGN KEY (Member_ID) REFERENCES Member(Member_ID) ON DELETE SET NULL,
        FOREIGN KEY (Trainer_ID) REFERENCES Trainer(Trainer_ID) ON DELETE SET NULL
    );
    """
    conn = get_conn()
    cur = conn.cursor()
    cur.executescript(schema)
    conn.commit()

    # Seed Membership Plans (if empty)
    cur.execute("SELECT COUNT(*) FROM Membership_Plan")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO Membership_Plan (Plan_Name, Duration_Months, Fee, Description) VALUES (?,?,?,?)",
            [
                ("Basic", 1, 2000.00, "Monthly: access to equipment"),
                ("Premium", 12, 18000.00, "Yearly: classes + full access"),
                ("Student", 6, 6000.00, "6 months student plan"),
                ("Couple", 12, 30000.00, "Yearly couple plan"),
                ("Family", 12, 45000.00, "Yearly family plan (up to 4)")
            ]
        )

    # Seed Members (25+)
    cur.execute("SELECT COUNT(*) FROM Member")
    if cur.fetchone()[0] == 0:
        members = [
            ("Aisha", "Khan", "F", "1995-04-12", "+919876543210", "aisha@example.in", "Mumbai, India", (datetime.date.today()-datetime.timedelta(days=45)).isoformat(), "Monthly", "Active", "Sara Khan", "+919812345678"),
            ("Omar", "Ali", "M", "1990-09-20", "+919812345679", "omar@example.in", "Delhi, India", (datetime.date.today()-datetime.timedelta(days=200)).isoformat(), "Yearly", "Active", "Hassan Ali", "+919876543211"),
            ("Fatima", "Z.", "F", "2000-01-15", "+919700000001", "fatima@example.in", "Bengaluru, India", (datetime.date.today()-datetime.timedelta(days=10)).isoformat(), "Student", "Active", "Laila", "+919700000002"),
            ("Raj", "Mehta", "M", "1988-05-05", "+919900110033", "raj.mehta@example.in", "Pune, India", (datetime.date.today()-datetime.timedelta(days=60)).isoformat(), "Monthly", "Active", "Sunil Mehta", "+919900110044"),
            ("Neha", "Sharma", "F", "1992-07-12", "+919900110055", "neha.sharma@example.in", "Noida, India", (datetime.date.today()-datetime.timedelta(days=20)).isoformat(), "Premium", "Active", "Priya Sharma", "+919900110066"),
            ("Vikram", "Singh", "M", "1985-11-03", "+919900110077", "vikram.singh@example.in", "Hyderabad, India", (datetime.date.today()-datetime.timedelta(days=400)).isoformat(), "Yearly", "Active", "Amit Singh", "+919900110088"),
            ("Sonal", "Patel", "F", "1998-02-18", "+919900110099", "sonal.patel@example.in", "Ahmedabad, India", (datetime.date.today()-datetime.timedelta(days=12)).isoformat(), "Student", "Active", "Rekha Patel", "+919900110100"),
            ("Manish", "Rao", "M", "1991-03-22", "+919900110111", "manish.rao@example.in", "Chennai, India", (datetime.date.today()-datetime.timedelta(days=180)).isoformat(), "Monthly", "Active", "Rao Senior", "+919900110122"),
            ("Kavita", "Gupta", "F", "1987-09-09", "+919900110133", "kavita.gupta@example.in", "Kolkata, India", (datetime.date.today()-datetime.timedelta(days=300)).isoformat(), "Premium", "Active", "Maya Gupta", "+919900110144"),
            ("Rohit", "Desai", "M", "1996-12-30", "+919900110155", "rohit.desai@example.in", "Surat, India", (datetime.date.today()-datetime.timedelta(days=7)).isoformat(), "Monthly", "Active", "Anil Desai", "+919900110166"),
            ("Pooja", "Iyer", "F", "1993-08-16", "+919900110177", "pooja.iyer@example.in", "Coimbatore, India", (datetime.date.today()-datetime.timedelta(days=90)).isoformat(), "Yearly", "Active", "Suresh Iyer", "+919900110188"),
            ("Amit", "Verma", "M", "1989-06-01", "+919900110199", "amit.verma@example.in", "Lucknow, India", (datetime.date.today()-datetime.timedelta(days=250)).isoformat(), "Monthly", "Active", "Ramesh Verma", "+919900110200"),
            ("Deepa", "Khan", "F", "1997-10-10", "+919900110211", "deepa.khan@example.in", "Jaipur, India", (datetime.date.today()-datetime.timedelta(days=15)).isoformat(), "Student", "Active", "Zubair Khan", "+919900110222"),
            ("Suresh", "Nair", "M", "1982-04-04", "+919900110233", "suresh.nair@example.in", "Thiruvananthapuram, India", (datetime.date.today()-datetime.timedelta(days=500)).isoformat(), "Yearly", "Active", "Latha Nair", "+919900110244"),
            ("Laxmi", "Das", "F", "1994-01-01", "+919900110255", "laxmi.das@example.in", "Bhubaneswar, India", (datetime.date.today()-datetime.timedelta(days=33)).isoformat(), "Monthly", "Active", "Rita Das", "+919900110266"),
            ("Arjun", "Kapoor", "M", "1995-02-02", "+919900110277", "arjun.kapoor@example.in", "Gurgaon, India", (datetime.date.today()-datetime.timedelta(days=5)).isoformat(), "Monthly", "Active", "Vijay Kapoor", "+919900110288"),
            ("Isha", "Malhotra", "F", "1999-03-12", "+919900110299", "isha.malhotra@example.in", "Faridabad, India", (datetime.date.today()-datetime.timedelta(days=14)).isoformat(), "Student", "Active", "Meera Malhotra", "+919900110300"),
            ("Karan", "Ahuja", "M", "1986-07-07", "+919900110311", "karan.ahuja@example.in", "Indore, India", (datetime.date.today()-datetime.timedelta(days=210)).isoformat(), "Premium", "Active", "Ritu Ahuja", "+919900110322"),
            ("Meera", "Chopra", "F", "1994-11-11", "+919900110333", "meera.chopra@example.in", "Bangalore, India", (datetime.date.today()-datetime.timedelta(days=27)).isoformat(), "Monthly", "Active", "Nisha Chopra", "+919900110344"),
            ("Dev", "Bhatt", "M", "1992-06-06", "+919900110355", "dev.bhatt@example.in", "Patna, India", (datetime.date.today()-datetime.timedelta(days=77)).isoformat(), "Monthly", "Active", "Rakesh Bhatt", "+919900110366"),
            ("Nidhi", "Saxena", "F", "1990-10-20", "+919900110377", "nidhi.saxena@example.in", "Vadodara, India", (datetime.date.today()-datetime.timedelta(days=95)).isoformat(), "Premium", "Active", "Sunita Saxena", "+919900110388"),
            ("Ritesh", "Kumar", "M", "1984-08-08", "+919900110399", "ritesh.kumar@example.in", "Lucknow, India", (datetime.date.today()-datetime.timedelta(days=420)).isoformat(), "Yearly", "Active", "Mahesh Kumar", "+919900110400"),
            ("Gauri", "Mishra", "F", "1996-05-25", "+919900110411", "gauri.mishra@example.in", "Bhopal, India", (datetime.date.today()-datetime.timedelta(days=11)).isoformat(), "Student", "Active", "Sudha Mishra", "+919900110422"),
            ("Sahil", "Khurana", "M", "1993-12-12", "+919900110433", "sahil.khurana@example.in", "Ranchi, India", (datetime.date.today()-datetime.timedelta(days=66)).isoformat(), "Monthly", "Active", "Asha Khurana", "+919900110444"),
            ("Rima", "Bedi", "F", "1991-09-30", "+919900110455", "rima.bedi@example.in", "Mysore, India", (datetime.date.today()-datetime.timedelta(days=40)).isoformat(), "Monthly", "Active", "Sunita Bedi", "+919900110466"),
            ("Anil", "Shah", "M", "1980-01-15", "+919900110477", "anil.shah@example.in", "Nagpur, India", (datetime.date.today()-datetime.timedelta(days=810)).isoformat(), "Yearly", "Active", "Bharti Shah", "+919900110488")
        ]
        cur.executemany(
            "INSERT INTO Member (First_Name, Last_Name, Gender, Date_of_Birth, Contact_Number, Email, Address, Join_Date, Membership_Type, Membership_Status, Emergency_Contact_Name, Emergency_Contact_Number) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            members
        )

    # Seed Trainers
    cur.execute("SELECT COUNT(*) FROM Trainer")
    if cur.fetchone()[0] == 0:
        trainers = [
            ("Lina", "Hassan", "F", "+919900110011", "lina.trainer@example.in", "Yoga", 25000.00, (datetime.date.today()-datetime.timedelta(days=400)).isoformat(), "Available"),
            ("Khalid", "Saad", "M", "+919900110022", "khalid.trainer@example.in", "Strength", 28000.00, (datetime.date.today()-datetime.timedelta(days=300)).isoformat(), "Available"),
            ("Ritika", "Bose", "F", "+919900110033", "ritika.bose@example.in", "Pilates", 24000.00, (datetime.date.today()-datetime.timedelta(days=150)).isoformat(), "Available"),
            ("Aditya", "Roy", "M", "+919900110044", "aditya.roy@example.in", "Cardio", 26000.00, (datetime.date.today()-datetime.timedelta(days=220)).isoformat(), "Available")
        ]
        cur.executemany(
            "INSERT INTO Trainer (First_Name, Last_Name, Gender, Contact_Number, Email, Specialization, Salary, Hire_Date, Availability_Status) VALUES (?,?,?,?,?,?,?,?,?)",
            trainers
        )

    # Sessions, Equipment, Maintenance, Staff, Payments, Feedback, Attendance -- same as original
    # (for brevity the rest of seeding uses the same data as in the original monolithic script)
    cur.execute("SELECT COUNT(*) FROM Training_Session")
    if cur.fetchone()[0] == 0:
        sessions = [
            (1, "Morning Yoga", "Group", (datetime.date.today()+datetime.timedelta(days=1)).isoformat(), "07:00", "08:00", "Studio A", 25),
            (2, "Strength Basics", "Group", (datetime.date.today()+datetime.timedelta(days=2)).isoformat(), "18:00", "19:00", "Main Hall", 25),
            (3, "Pilates Core", "Group", (datetime.date.today()+datetime.timedelta(days=3)).isoformat(), "08:00", "09:00", "Studio B", 20),
            (4, "HIIT Blast", "Group", (datetime.date.today()+datetime.timedelta(days=4)).isoformat(), "19:00", "19:45", "Main Hall", 30),
            (1, "Sunrise Flow", "Group", (datetime.date.today()+datetime.timedelta(days=5)).isoformat(), "06:00", "07:00", "Studio A", 20),
            (2, "Evening Strength", "Group", (datetime.date.today()+datetime.timedelta(days=6)).isoformat(), "17:00", "18:00", "Main Hall", 25)
        ]
        cur.executemany(
            "INSERT INTO Training_Session (Trainer_ID, Session_Name, Session_Type, Schedule_Date, Start_Time, End_Time, Location, Max_Participants) VALUES (?,?,?,?,?,?,?,?)",
            sessions
        )

    cur.execute("SELECT COUNT(*) FROM Equipment")
    if cur.fetchone()[0] == 0:
        equipment = [
            ("Treadmill Pro X", "Cardio", (datetime.date.today()-datetime.timedelta(days=1000)).isoformat(), "Good", (datetime.date.today()-datetime.timedelta(days=30)).isoformat()),
            ("Olympic Bench", "Strength", (datetime.date.today()-datetime.timedelta(days=800)).isoformat(), "Good", (datetime.date.today()-datetime.timedelta(days=60)).isoformat()),
            ("Rowing Machine R200", "Cardio", (datetime.date.today()-datetime.timedelta(days=600)).isoformat(), "Good", (datetime.date.today()-datetime.timedelta(days=120)).isoformat()),
            ("Dumbbell Set 5-50kg", "Strength", (datetime.date.today()-datetime.timedelta(days=900)).isoformat(), "Good", (datetime.date.today()-datetime.timedelta(days=90)).isoformat()),
            ("Spin Bike SB100", "Cardio", (datetime.date.today()-datetime.timedelta(days=300)).isoformat(), "Good", (datetime.date.today()-datetime.timedelta(days=15)).isoformat())
        ]
        cur.executemany(
            "INSERT INTO Equipment (Equipment_Name, Category, Purchase_Date, Condition_Status, Last_Maintenance_Date) VALUES (?,?,?,?,?)",
            equipment
        )

    cur.execute("SELECT COUNT(*) FROM Maintenance_Record")
    if cur.fetchone()[0] == 0:
        maintenance = [
            (1, (datetime.date.today()-datetime.timedelta(days=30)).isoformat(), "Belt lubrication and safety check", "Amit", 1500.00),
            (2, (datetime.date.today()-datetime.timedelta(days=60)).isoformat(), "Bolt replacement and safety check", "Suresh", 2500.00),
            (3, (datetime.date.today()-datetime.timedelta(days=120)).isoformat(), "Flywheel inspection", "Rajan", 1800.00),
            (4, (datetime.date.today()-datetime.timedelta(days=90)).isoformat(), "Replace worn rubber", "Kumar", 1200.00),
            (5, (datetime.date.today()-datetime.timedelta(days=15)).isoformat(), "Chain tension and lubrication", "Vikrant", 1000.00)
        ]
        cur.executemany(
            "INSERT INTO Maintenance_Record (Equipment_ID, Maintenance_Date, Description, Technician_Name, Cost) VALUES (?,?,?,?,?)",
            maintenance
        )

    cur.execute("SELECT COUNT(*) FROM Staff")
    if cur.fetchone()[0] == 0:
        staff = [
            ("Sara", "Reception", "Receptionist", "+919811223344", "sara@gym.in", 18000.00, (datetime.date.today()-datetime.timedelta(days=100)).isoformat(), "Morning"),
            ("Rashid", "Cleaner", "Cleaner", "+919811223355", "rashid@gym.in", 12000.00, (datetime.date.today()-datetime.timedelta(days=200)).isoformat(), "Evening"),
            ("Neel", "Security", "Security Guard", "+919811223366", "neel@gym.in", 15000.00, (datetime.date.today()-datetime.timedelta(days=250)).isoformat(), "Night"),
            ("Ananya", "Manager", "Manager", "+919811223377", "ananya@gym.in", 45000.00, (datetime.date.today()-datetime.timedelta(days=400)).isoformat(), "Day")
        ]
        cur.executemany(
            "INSERT INTO Staff (First_Name, Last_Name, Role, Contact_Number, Email, Salary, Hire_Date, Shift_Timing) VALUES (?,?,?,?,?,?,?,?)",
            staff
        )

    cur.execute("SELECT COUNT(*) FROM Payment")
    if cur.fetchone()[0] == 0:
        payments = [
            (1, 1, (datetime.date.today()-datetime.timedelta(days=45)).isoformat(), 2000.00, "Card", "TXNIN001", "Completed"),
            (2, 2, (datetime.date.today()-datetime.timedelta(days=200)).isoformat(), 18000.00, "Online", "TXNIN002", "Completed"),
            (3, 3, (datetime.date.today()-datetime.timedelta(days=10)).isoformat(), 6000.00, "Cash", "TXNIN003", "Completed"),
            (4, 1, (datetime.date.today()-datetime.timedelta(days=60)).isoformat(), 2000.00, "Card", "TXNIN004", "Completed"),
            (5, 4, (datetime.date.today()-datetime.timedelta(days=12)).isoformat(), 30000.00, "Online", "TXNIN005", "Completed"),
            (6, 1, (datetime.date.today()-datetime.timedelta(days=7)).isoformat(), 2000.00, "Cash", "TXNIN006", "Completed"),
            (7, 2, (datetime.date.today()-datetime.timedelta(days=90)).isoformat(), 18000.00, "Card", "TXNIN007", "Completed"),
            (8, 1, (datetime.date.today()-datetime.timedelta(days=33)).isoformat(), 2000.00, "Card", "TXNIN008", "Completed"),
            (9, 3, (datetime.date.today()-datetime.timedelta(days=5)).isoformat(), 6000.00, "Online", "TXNIN009", "Completed"),
            (10, 5, (datetime.date.today()-datetime.timedelta(days=2)).isoformat(), 45000.00, "Online", "TXNIN010", "Completed")
        ]
        cur.executemany(
            "INSERT INTO Payment (Member_ID, Plan_ID, Payment_Date, Amount, Payment_Mode, Transaction_ID, Payment_Status) VALUES (?,?,?,?,?,?,?)",
            payments
        )

    cur.execute("SELECT COUNT(*) FROM Feedback")
    if cur.fetchone()[0] == 0:
        feedbacks = [
            (1, 1, 5, "Excellent yoga classes, very calming."),
            (2, 2, 4, "Trainer pushes you but keeps form in check."),
            (3, 3, 5, "Pilates sessions helped my posture."),
            (4, 2, 4, "Good strength training."),
            (5, 4, 5, "HIIT is intense and effective."),
            (6, 1, 4, "Great trainer and timing."),
            (7, 3, 5, "Pilates improved my core strength."),
            (8, 2, 4, "Friendly trainers, neat facility.")
        ]
        cur.executemany(
            "INSERT INTO Feedback (Member_ID, Trainer_ID, Rating, Comments) VALUES (?,?,?,?)",
            feedbacks
        )

    cur.execute("SELECT COUNT(*) FROM Attendance")
    if cur.fetchone()[0] == 0:
        attendance = [
            (1, 1, (datetime.datetime.now()-datetime.timedelta(days=1)).isoformat(), (datetime.datetime.now()-datetime.timedelta(days=1)+datetime.timedelta(hours=1)).isoformat(), (datetime.date.today()-datetime.timedelta(days=1)).isoformat()),
            (2, 2, (datetime.datetime.now()-datetime.timedelta(days=2)).isoformat(), (datetime.datetime.now()-datetime.timedelta(days=2)+datetime.timedelta(hours=1)).isoformat(), (datetime.date.today()-datetime.timedelta(days=2)).isoformat()),
            (3, 3, (datetime.datetime.now()-datetime.timedelta(days=3)).isoformat(), (datetime.datetime.now()-datetime.timedelta(days=3)+datetime.timedelta(hours=1)).isoformat(), (datetime.date.today()-datetime.timedelta(days=3)).isoformat()),
            (4, 4, (datetime.datetime.now()-datetime.timedelta(days=4)).isoformat(), (datetime.datetime.now()-datetime.timedelta(days=4)+datetime.timedelta(hours=1)).isoformat(), (datetime.date.today()-datetime.timedelta(days=4)).isoformat()),
            (5, 5, (datetime.datetime.now()-datetime.timedelta(days=5)).isoformat(), (datetime.datetime.now()-datetime.timedelta(days=5)+datetime.timedelta(hours=1)).isoformat(), (datetime.date.today()-datetime.timedelta(days=5)).isoformat()),
            (6, 6, (datetime.datetime.now()-datetime.timedelta(days=6)).isoformat(), (datetime.datetime.now()-datetime.timedelta(days=6)+datetime.timedelta(hours=1)).isoformat(), (datetime.date.today()-datetime.timedelta(days=6)).isoformat()),
            (7, 1, (datetime.datetime.now()-datetime.timedelta(days=7)).isoformat(), (datetime.datetime.now()-datetime.timedelta(days=7)+datetime.timedelta(hours=1)).isoformat(), (datetime.date.today()-datetime.timedelta(days=7)).isoformat()),
            (8, 2, (datetime.datetime.now()-datetime.timedelta(days=8)).isoformat(), (datetime.datetime.now()-datetime.timedelta(days=8)+datetime.timedelta(hours=1)).isoformat(), (datetime.date.today()-datetime.timedelta(days=8)).isoformat())
        ]
        cur.executemany(
            "INSERT INTO Attendance (Member_ID, Session_ID, Check_In_Time, Check_Out_Time, Attendance_Date) VALUES (?,?,?,?,?)",
            attendance
        )

    conn.commit()
    conn.close()

# Basic helpers (re-exported for app imports)
def query_all(table, cols="*", where=None, params=()):
    conn = get_conn(); cur = conn.cursor()
    sql = "SELECT {} FROM {}".format(cols, table)
    if where:
        sql += " WHERE " + where
    cur.execute(sql, params)
    rows = cur.fetchall()
    conn.close()
    return rows

def query_one(sql, params=()):
    conn = get_conn(); cur = conn.cursor()
    cur.execute(sql, params)
    row = cur.fetchone()
    conn.close()
    return row

def execute(sql, params=()):
    conn = get_conn(); cur = conn.cursor()
    cur.execute(sql, params)
    conn.commit()
    last = cur.lastrowid
    conn.close()
    return last
