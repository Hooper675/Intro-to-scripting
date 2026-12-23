class WeekDayError(Exception):
    pass

class Weeker:
    __days_week = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

    def __init__(self, day):
        if day not in Weeker.__days_week:
            raise WeekDayError
        self.__day = day

    def __str__(self):
        stored_day = self.__day
        return stored_day

    def add_days(self, n):
        update_day = (Weeker.__days_week.index(self.__day)+n)%7
        self.__day = Weeker.__days_week[update_day]

    def subtract_days(self, n):
        update_day = (Weeker.__days_week.index(self.__day)- n)%7
        self.__day = Weeker.__days_week[update_day]


try:
    weekday = Weeker('Mon')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Monday')
except WeekDayError:
    print("Sorry, I can't serve your request.")