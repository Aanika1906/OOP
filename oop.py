class Dog():
    #properties/attributes
   legs=4
   ears=2
   tail=1
   canfly=False
   eyes=2
   #functions/methods
   def bark(self):
      print("woof woof") 
   def run(self):
      print("the dog runs very fast")
#creating the objects/instances
labrador=Dog()
pug=labrador=Dog()
husky=Dog()
german_sheperd=Dog()

print(labrador.legs)
print(husky.tail)
print(german_sheperd.eyes)

labrador.bark()
pug.run()