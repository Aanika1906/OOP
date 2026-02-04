class Mobile():
    camera=True
    screen=1
    buttons=True
    cpu=1
    shape="rectangle"
    
    def call(self):
        print("ring ring")
    def watch(self):
        print("i can watch a video")
    
iphone=Mobile()
samsung=Mobile()
google=Mobile()
nokia=Mobile()
moto=Mobile()

print("The shape of the phone is a ",iphone.shape)
google.call()
moto.watch()
