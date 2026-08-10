class Box:
    def get_volume(self):
       return  self.width* self.height *self.depth
objBox1=Box()
objBox1.width=4
objBox1.height=5
objBox1.depth=6  
objBox2=Box()
objBox2.width=2
objBox2.height=3
objBox2.depth=4
print(f"Volume of box1:",objBox1.get_volume()) 
print(f"Volumeof box2:",objBox2.get_volume())

    
    