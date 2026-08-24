import tkinter as tk

class HomePage(tk.Frame):
    def __init__(self, app):
        super().__init__(app, bg="#f4f6f8")
        self.app = app

        tk.Label(
            self, text="Flight Reservation System",
            font=("Arial", 28, "bold"), bg="#f4f6f8", fg="#17324d"
        ).pack(pady=(90, 15))

        tk.Label(
            self,
            text="Book, view, update, and delete flight reservations",
            font=("Arial", 13), bg="#f4f6f8", fg="#566573"
        ).pack(pady=(0, 45))

        buttons = tk.Frame(self, bg="#f4f6f8")
        buttons.pack()

        tk.Button(
            buttons, text="Book Flight", command=app.show_booking,
            width=22, height=2, font=("Arial", 13, "bold"),
            bg="#1f6feb", fg="white", relief="flat", cursor="hand2"
        ).grid(row=0, column=0, padx=12, pady=10)

        tk.Button(
            buttons, text="View Reservations", command=app.show_reservations,
            width=22, height=2, font=("Arial", 13, "bold"),
            bg="#2da44e", fg="white", relief="flat", cursor="hand2"
        ).grid(row=1, column=0, padx=12, pady=10)
