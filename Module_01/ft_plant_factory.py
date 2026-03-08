class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age
    
    def display(self):
        print("  Name: ",self.name)
        print("  Height: ",self.height," cm")
        print("  Age: ",self.age," years")
        print()


if __name__ == "__main__":
    # Create 5 different plants with varying characteristics
    plant1 = Plant("Monstera Deliciosa", 85.5, 3)
    plant2 = Plant("Snake Plant", 45.0, 2)
    plant3 = Plant("Fiddle Leaf Fig", 120.0, 5)
    plant4 = Plant("Pothos", 30.5, 1)
    plant5 = Plant("Peace Lily", 60.0, 4)
    
    # Store plants in a list for easy management
    plants = [plant1, plant2, plant3, plant4, plant5]
    
    # Display all plants in an organized format
    print("=" * 40)
    print("      PLANT COLLECTION")
    print("=" * 40)
    print()
    
    for i, plant in enumerate(plants, 1):
        print("Plant #",i,":")
        plant.display()
    
    print("=" * 40)
    print("Total Plants: {len(plants)}")
    print("=" * 40)