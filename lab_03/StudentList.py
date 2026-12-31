"""A sorted list of Student objects."""

from Student import Student


class StudentList:
    def __init__(self):
        self.students = []

    def add(self, student):
        """Insert a Student in name order."""
        if not isinstance(student, Student):
            raise TypeError("Only Student objects can be added")

        position = 0
        for other in self.students:
            if student.name.casefold() < other.name.casefold():
                break
            position += 1
        self.students.insert(position, student)

    def find_index(self, name):
        """Accept a selected object or an unambiguous name."""
        if isinstance(name, Student):
            return self.students.index(name) if name in self.students else None
        matches = self.find_all(name)
        return self.students.index(matches[0]) if len(matches) == 1 else None

    def find_all(self, name):
        return [s for s in self.students if s.name.casefold() == name.casefold()]

    def delete(self, name):
        index = self.find_index(name)
        if index is None:
            return False
        del self.students[index]
        return True

    def update(self, old_name, updated_student):
        if not isinstance(updated_student, Student):
            raise TypeError("An updated record must be a Student object")

        index = self.find_index(old_name)
        if index is None:
            return False

        del self.students[index]
        self.add(updated_student)
        return True
