class person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def show_details(self):
        return f"The person name is {self.name} and age is {self.age}"


class students(person):
    def __init__(self, name: str, age: int, roll_no: int, branch: str, email_id: str):
        super().__init__(name, age)  # parent class init constructor calling
        self.roll_no = roll_no
        self.branch = branch
        self.email_id = email_id

    def show_details(self):
        print(super().show_details())
        return f"The student roll no is {self.roll_no} and branch is {self.branch}"


class employees(person):
    def __init__(self, name: str, age: int, dept: str, emp_id: int, subject: list[str], salary: int, email: str):
        super().__init__(name, age)
        self.dept = dept
        self.emp_id = emp_id
        self.subject = subject
        self._salary = salary
        self.email = email  # ✅ added missing attribute

    def show_details(self):
        print(super().show_details())
        return f"The employee belongs to {self.dept} and teaches {self.subject}"


class university:
    std_table = dict()  # class attribute
    emp_table = dict()  # class attribute

    def __init__(self, university_name, courses):
        self.university_name = university_name
        self.courses = courses

    def add_students(self, std_obj: students):
        if std_obj.roll_no not in university.std_table:
            university.std_table[std_obj.roll_no] = [
                std_obj.name,
                std_obj.age,
                std_obj.branch,
                std_obj.email_id,
            ]
        else:
            return f"Student roll_no already exists"

    def add_employees(self, emp_obj: employees):
        if emp_obj.emp_id not in university.emp_table:
            university.emp_table[emp_obj.emp_id] = [
                emp_obj.name,
                emp_obj.age,
                emp_obj.dept,
                emp_obj.email,
            ]
        else:
            return f"Employee already exists"

    def total_students(self, branch: str = None):
        if branch:
            for item in university.std_table.items():
                if item[1][2] == branch:
                    print(item)
        else:
            for item in university.std_table.items():
                print(f"{item[0]} - {item[1]}")

    def total_employees(self, dept: str = None, subject: str = None):
        for item in university.emp_table.items():
            print(item)

    def add_new_courses(self, new_course):
        if new_course not in self.courses:
            self.courses.append(new_course)
            return f"{new_course} added successfully"
        return f"{new_course} already exists"


# main_program
if __name__ == "__main__":
    uni = university("Codegnan University", ["PFS", "DS", "DA", "JFS"])
    s1 = students("Dharma", 22, 6756, "DS", "sai@gmail.com")
    uni.add_students(s1)
    uni.total_students()


        
    