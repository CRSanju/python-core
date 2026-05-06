class Mentor:
    def __init__(self, name, tech, age):
        self.name = name;
        self.tech = tech;
        self.age = age;

    def teach(self):
        print(f"{self.name} teaches us")

    def groom(self):
        print(f"{self.name} groom the students")    

java = Mentor("Sanju", "Java", 23);
python = Mentor("Aryan", "Python", 22);

print(f"{java.name}, {java.tech}, {java.age}")
java.teach();
java.groom();

print();

print(f"{python.name}, {python.tech}, {python.age}")
python.teach();
python.groom();