from db import init_db
from app import Splash

def main():
    init_db()
    splash = Splash()
    splash.mainloop()

if __name__ == "__main__":
    main()
