"""One student in the group phone directory."""


class Student:
    CSV_FIELDS = ("name", "surname", "phone", "email")

    def __init__(self, name, surname, phone, email):
        self.name = name.strip()
        self.surname = surname.strip()
        self.phone = phone.strip()
        self.email = email.strip()
        if not self.name or not self.phone:
            raise ValueError("Name and phone are required")

    def to_dict(self):
        """Return the four values needed for a CSV row."""
        return {
            "name": self.name,
            "surname": self.surname,
            "phone": self.phone,
            "email": self.email,
        }
