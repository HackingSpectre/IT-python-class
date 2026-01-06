class Gender:
    print("Class Gender is running...")
    def myGender():
        print("select you gender: ")
    

class Male(Gender):
    print("Class Gender is running...")
    def myGender():
        print("select you gender: ")

    def man():
        print("I am a man")


class Female(Male):
    def myGender():
        print("select you gender: ")

    def woman():
        print("I am a woman")

class Unavailable(Femals):
    def myGender():
        print("select you gender: ")

    def none():
        print("I dont exist")


