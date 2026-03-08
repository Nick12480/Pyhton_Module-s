def ft_plant_age():
    a = int(input("Enter plant age in days:"))
    if a > 59 :
        print("Plant is ready to harvest!")
    if a < 60:
        print("Plant needs more time to grow.")
