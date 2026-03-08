
class plant:
    def __init__(self,name,age,age_unit,hite,hite_unit):
        self.name = name
        self.age = age
        self.age_unit = age_unit
        self.hite = hite
        self.hite_unit = hite_unit

Plant1 = plant("Rose:",60,"Days old",30,"cm,")
Plant2 = plant("Sonnflower:",356,"Days old",2,"m,")
Plant3 = plant("Dill:",10,"Days old",5,"cm,")

print(Plant1.name,Plant1.hite,Plant1.hite_unit,Plant1.age,Plant1.age_unit,"\n",Plant2.name,Plant2.hite,Plant2.hite_unit,Plant2.age,Plant2.age_unit,"\n",Plant3.name,Plant3.hite,Plant3.hite_unit,Plant3.age,Plant3.age_unit)
# print(Plant2.name,Plant2.hite,Plant2.hite_unit,Plant2.age,Plant2.age_unit)
# print(Plant3.name,Plant3.hite,Plant3.hite_unit,Plant3.age,Plant3.age_unit)
