import tkinter as tk
from home import HomePage

class FlightReservationApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Reservation System")
        self.geometry("900x600")
        self.minsize(800, 550)
        self.configure(bg="#f4f6f8")
        self.current_page = None
        self.show_home()

    def clear_page(self):
        if self.current_page is not None:
            self.current_page.destroy()

    def show_home(self):
        self.clear_page()
        self.current_page = HomePage(self)
        self.current_page.pack(fill="both", expand=True)

    def show_booking(self):
        from booking import BookingPage
        self.clear_page()
        self.current_page = BookingPage(self)
        self.current_page.pack(fill="both", expand=True)

    def show_reservations(self):
        from reservations import ReservationsPage
        self.clear_page()
        self.current_page = ReservationsPage(self)
        self.current_page.pack(fill="both", expand=True)

if __name__ == "__main__":
    FlightReservationApp().mainloop()
