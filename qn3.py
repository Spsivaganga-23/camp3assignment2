class Box:
    
    def __init__(self,width,height,depth):
        self.width=width
        self.height=height
        self.depth=depth
    def get_volume(self):
        volume=self.width* self.height*self.depth
        return volume
objBox1=Box(4,5,6)   
objBox2=Box(2,3,4)
print(f"Volume of box1:",objBox1.get_volume()) 
print(f"Volumeof box2:",objBox2.get_volume())
