import customtkinter as ctk
from expense_tracking.main_app import ExpenseTrackingApp

def main():
    ctk.set_appearance_mode("light")      
    ctk.set_default_color_theme("blue")  

    root = ctk.CTk()
    app = ExpenseTrackingApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()