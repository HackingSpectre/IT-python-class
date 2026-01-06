class Nascom:
    def __init__(self, name, department, age, education, address, phoneNumber):
        self.name = name
        self.deprtment = department
        self.age = age
        self.eduLevel = education
        self.address= address
        self.phoneNumber = phoneNumber

        def register(self, courseName):
            print(f"{self.name} Registered a course {courseName}")
            return {self.name: courseName}
        
        def payment(self, amount, courseName):
            pass







class Staff:
    def __init__(self, office, name, department, age, eduLevel, address, phoneNumber):
        Nascom.__init__(self, name, department, age, eduLevel, address, phoneNumber)
        self.office = office
        

class Students:
    def __init__(self, school, course, name, department, age, eduLevel, underGradLevel, address, phoneNumber):
        Nascom.__init__(self, name, department, age, eduLevel, address, phoneNumber)
        self.course = course
        self.underGradLevel = underGradLevel
        self.school = school
    

class Kids:
    def __init__(self, course, name, department, age, eduLevel, address, phoneNumber):
        Nascom.__init__(self, name, department, age, eduLevel, address, phoneNumber)
        self.course = course


# joe = Kids(age=10,)