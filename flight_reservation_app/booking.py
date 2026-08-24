import tkinter as tk
from tkinter import messagebox
from database import create_reservation

class BookingPage(tk.Frame):
    def __init__(self, app, reservation=None):
        super().__init__(app, bg="#f4f6f8")
        self.app = app
        self.reservation = reservation

        title = "Edit Reservation" if reservation else "Book a Flight"
        tk.Label(
            self, text=title, font=("Arial", 24, "bold"),
            bg="#f4f6f8", fg="#17324d"
        ).pack(pady=(30, 20))

        form = tk.Frame(self, bg="white", padx=35, pady=25)
        form.pack(padx=30, pady=10)

        self.entries = {}
        fields = [
            ("name", "Passenger Name"),
            ("flight_number", "Flight Number"),
            ("departure", "Departure"),
            ("destination", "Destination"),
            ("date", "Date (YYYY-MM-DD)"),
            ("seat_number", "Seat Number")
        ]

        for row, (key, label) in enumerate(fields):
            tk.Label(
                form, text=label, font=("Arial", 11, "bold"),
                bg="white", fg="#344054"
            ).grid(row=row, column=0, sticky="w", padx=10, pady=8)

            entry = tk.Entry(form, width=42, font=("Arial", 11))
            entry.grid(row=row, column=1, padx=10, pady=8)
            self.entries[key] = entry

        if reservation:
            values = {
                "name": reservation[1],
                "flight_number": reservation[2],
                "departure": reservation[3],
                "destination": reservation[4],
                "date": reservation[5],
                "seat_number": reservation[6],
            }
            for key, value in values.items():
                self.entries[key].insert(0, value)

        actions = tk.Frame(self, bg="#f4f6f8")
        actions.pack(pady=15)

        tk.Button(
            actions, text="Save Reservation" if not reservation else "Update Reservation",
            command=self.save, width=20, height=2,
            font=("Arial", 11, "bold"), bg="#1f6feb", fg="white", relief="flat"
        ).grid(row=0, column=0, padx=8)

        tk.Button(
            actions, text="Back", command=app.show_reservations,
            width=14, height=2, font=("Arial", 11),
            bg="#e9ecef", fg="#222", relief="flat"
        ).grid(row=0, column=1, padx=8)

    def save(self):
        data = [self.entries[key].get().strip() for key in self.entries]
        if any(not value for value in data):
            messagebox.showwarning("Missing Data", "Please fill in all fields.")
            return

        if self.reservation:
            from database import update_reservation
            update_reservation(self.reservation[0], *data)
            messagebox.showinfo("Success", "Reservation updated successfully.")
        else:
            create_reservation(*data)
            messagebox.showinfo("Success", "Flight booked successfully.")

        self.app.show_reservations()
