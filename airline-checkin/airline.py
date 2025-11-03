import threading
import random


class User:
    def __init__(self, name, mobile, email):
        self.name = name
        self.mobile = mobile
        self.email = email


class Airplane:
    def __init__(self, seats, airline=None):
        self.seats = seats
        self.airline = airline
        self.seats_left = seats
        self.locks = [threading.RLock() for _ in range(seats)]
        self.seats_assigned = [False for _ in range(seats)]
        self.lock = threading.RLock()
        self.pnr = []

    def book_seats(self):
        with self.lock:
            if self.seats_left == 0:
                return "no seats are left"
            self.seats_left -= 1
            pnr = random.randint(100000, 999999)
            self.pnr.append(pnr)
            return pnr

    def web_checkin(self, seat, pnr):
        """
        we can also add to which user this seat is assigned so we can create a dict or another list which stores
        the user for that particular seats which is initialized by none
        [None for _ in range(seats)]
        :param pnr:
        :param seat:
        :return:
        """
        if pnr not in self.pnr:
            return "please book a seat first"
        for user_seat in self.seats_assigned:
            if user_seat == pnr:
                return "your seat is already allocated so cant get another seat"
        with self.locks[seat]:
            if not self.seats_assigned[seat]:
                self.seats_assigned[seat] = pnr
                return "your seat is booked"
            return "this seat is already booked please choose any other seat"

    def get_free_seats_count(self):
        return self.seats_left

    def get_not_assigned_seats(self):
        ans = []
        for i in range(len(self.seats_assigned)):
            ans.append({
                'number': i,
                'assigned': self.seats_assigned[i]
            })
