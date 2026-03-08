i = 100
n = i - 1
g = i + 20
h = i - 5
class plant:
    def __init__(self,name,age,age_unit,hite,hite_unit):
        self.name = name
        self.age = age
        self.age_unit = age_unit
        self.hite = hite
        self.hite_unit = hite_unit

Plant1 = plant("Rose:",60,"Days old",30,"cm,")
Plant2 = plant("Sonnflower:",356,"Days old",200,"cm,")
Plant3 = plant("Dill:",10,"Days old",5,"cm,")

Plant1i = plant("Rose:",60 + n,"Days old",30 + n,"cm,")
Plant2i = plant("Sonnflower:",356 + n,"Days old",200 + g,"cm,")
Plant3i = plant("Dill:",10 + n,"Days old",5 + h,"cm,")

print("=== Day 1 ===")
print(Plant1.name,Plant1.hite,Plant1.hite_unit,Plant1.age,Plant1.age_unit)
print(Plant2.name,Plant2.hite,Plant2.hite_unit,Plant2.age,Plant2.age_unit)
print(Plant3.name,Plant3.hite,Plant3.hite_unit,Plant3.age,Plant3.age_unit)
print("=== Day",i,"===")
print(Plant1.name,Plant1i.hite,Plant1i.hite_unit,Plant1i.age,Plant1i.age_unit)
print(Plant2.name,Plant2i.hite,Plant2i.hite_unit,Plant2i.age,Plant2i.age_unit)
print(Plant3.name,Plant3i.hite,Plant3i.hite_unit,Plant3i.age,Plant3i.age_unit)
print("==============")
print("Growth in the last",i,"Days(in cm):\n",Plant1i.name,"+",n,"\n",Plant2i.name,"+",g,"\n",Plant3i.name,"+",h)