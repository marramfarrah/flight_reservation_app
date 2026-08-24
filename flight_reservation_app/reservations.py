import tkinter as tk
from tkinter import ttk, messagebox
from database import get_reservations, delete_reservation, get_reservation

class ReservationsPage(tk.Frame):
    def __init__(self, app):
        super().__init__(app, bg="#f4f6f8")
        self.app = app

        tk.Label(
            self, text="Reservations",
            font=("Arial", 24, "bold"), bg="#f4f6f8", fg="#17324d"
        ).pack(pady=(25, 15))

        toolbar = tk.Frame(self, bg="#f4f6f8")
        toolbar.pack(fill="x", padx=25, pady=5)

        tk.Button(
            toolbar, text="Book New Flight", command=app.show_booking,
            font=("Arial", 10, "bold"), bg="#1f6feb", fg="white",
            relief="flat", padx=12, pady=7
        ).pack(side="left")

        tk.Button(
            toolbar, text="Home", command=app.show_home,
            font=("Arial", 10), bg="#e9ecef", fg="#222",
            relief="flat", padx=12, pady=7
        ).pack(side="right")

        table_frame = tk.Frame(self, bg="white")
        table_frame.pack(fill="both", expand=True, padx=25, pady=15)

        columns = ("id", "name", "flight", "departure", "destination", "date", "seat")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=14)

        headings = {
            "id": "ID", "name": "Passenger", "flight": "Flight",
            "departure": "Departure", "destination": "Destination",
            "date": "Date", "seat": "Seat"
        }

        widths = {
            "id": 50, "name": 150, "flight": 90, "departure": 120,
            "destination": 120, "date": 110, "seat": 70
        }

        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        actions = tk.Frame(self, bg="#f4f6f8")
        actions.pack(pady=(0, 20))

        tk.Button(
            actions, text="Edit Selected", command=self.edit_selected,
            width=16, font=("Arial", 10, "bold"),
            bg="#f0ad4e", fg="white", relief="flat", pady=7
        ).grid(row=0, column=0, padx=6)

        tk.Button(
            actions, text="Delete Selected", command=self.delete_selected,
            width=16, font=("Arial", 10, "bold"),
            bg="#d73a49", fg="white", relief="flat", pady=7
        ).grid(row=0, column=1, padx=6)

        self.load_data()

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for row in get_reservations():
            self.tree.insert("", "end", values=row)

    def selected_id(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a reservation first.")
            return None
        return int(self.tree.item(selected[0], "values")[0])

    def edit_selected(self):
        reservation_id = self.selected_id()
        if reservation_id is None:
            return

        reservation = get_reservation(reservation_id)
        from booking import BookingPage
        self.app.clear_page()
        self.app.current_page = BookingPage(self.app, reservation)
        self.app.current_page.pack(fill="both", expand=True)

    def delete_selected(self):
        reservation_id = self.selected_id()
        if reservation_id is None:
            return

        if messagebox.askyesno("Confirm Delete", "Delete this reservation?"):
            delete_reservation(reservation_id)
            self.load_data()
            messagebox.showinfo("Deleted", "Reservation deleted successfully.")
