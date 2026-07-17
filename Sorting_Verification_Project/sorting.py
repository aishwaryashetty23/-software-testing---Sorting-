class StudentSorting:

    def __init__(self, students):
        self.students = students

    def ascending(self):
        return sorted(self.students)

    def descending(self):
        return sorted(self.students, reverse=True)