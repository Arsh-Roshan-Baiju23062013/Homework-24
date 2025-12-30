class Dog:
    species = "Mammal"

    def __init__(self, breed, name):
        self.breed = breed
        self.name = name

    def display_details(self):
        print(f"Dog Name: {self.name}")
        print(f"Breed: {self.breed}")
        print(f"Species: {self.species}")
        

dog1 = Dog("Golden Retriever", "Buddy")
dog2 = Dog("German Shepherd", "Max")

print(" Dog Details:")
dog1.display_details()
dog2.display_details()