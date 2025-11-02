from collections import UserDict
from datetime import datetime, timedelta


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not self.validate(value):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)

    @staticmethod
    def validate(value):
        return value.isdigit() and len(value) == 10


class Birthday(Field):
    def __init__(self, value):
        try:
            date_obj = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
        super().__init__(date_obj)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone_number):
        phone = Phone(phone_number)
        self.phones.append(phone)

    def remove_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                self.phones.remove(phone)
                return True
        return False

    def edit_phone(self, old_number, new_number):
        for phone in self.phones:
            if phone.value == old_number:
                if not Phone.validate(new_number):
                    raise ValueError("New phone number must contain exactly 10 digits.")
                phone.value = new_number
                return True
        raise ValueError("Phone number not found.")

    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def add_birthday(self, birthday_str):
        self.birthday = Birthday(birthday_str)

    def __str__(self):
        phones_str = "; ".join(p.value for p in self.phones)
        birthday_str = self.birthday.value.strftime("%d.%m.%Y") if self.birthday else "N/A"
        return f"Contact name: {self.name.value}, phones: {phones_str}, birthday: {birthday_str}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
            return True
        return False

    def get_upcoming_birthdays(self):
        today = datetime.today().date()
        upcoming = []

        for record in self.data.values():
            if record.birthday:
                birthday_date = record.birthday.value
                next_birthday = birthday_date.replace(year=today.year)

                # Якщо вже минув цього року — переносимо на наступний
                if next_birthday < today:
                    next_birthday = birthday_date.replace(year=today.year + 1)

                # Якщо день народження на вихідних — переносимо на понеділок
                if next_birthday.weekday() >= 5:
                    days_to_monday = 7 - next_birthday.weekday()
                    next_birthday += timedelta(days=days_to_monday)

                delta_days = (next_birthday - today).days
                if 0 <= delta_days <= 7:
                    upcoming.append({
                        "name": record.name.value,
                        "birthday": next_birthday.strftime("%d.%m.%Y")
                    })

        return upcoming
    

if __name__ == "__main__":
    book = AddressBook()

    john = Record("John")
    john.add_phone("1234567890")
    john.add_birthday("20.10.1990")

    jane = Record("Jane")
    jane.add_phone("9876543210")
    jane.add_birthday("22.10.1985")

    alex = Record("Alex")
    alex.add_phone("5555555555")
    # без дня народження

    book.add_record(john)
    book.add_record(jane)
    book.add_record(alex)

    print("=== Address Book ===")
    for name, record in book.data.items():
        print(record)

    print("\n=== Upcoming Birthdays ===")
    for b in book.get_upcoming_birthdays():
        print(f"{b['name']} -> {b['birthday']}")