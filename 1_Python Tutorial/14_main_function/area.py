# def calculate_triangle_area(base, height):
#     print("value of __name__:", __name__)
#     return (base * height) / 2
#
# if __name__ == "__main__":
#     print("Area:", calculate_triangle_area(10, 5))

class Pet:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        print(self.sound)

my_pet = Pet("Buster", "Woof")
my_pet.speak()