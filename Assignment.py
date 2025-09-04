#Assignment one
class Smartphone:
    def __init__(self, model, brand,audio, camera):
        self.speakers = audio  # Instance variable
        self.camera = camera   # Instance variable
        self.model = model     # Instance variable
        self.brand = brand     # Instance variable

my_phone = Smartphone("Samsung", "S25 Ultra", 2, "200MP")
print(f"My phone is a {my_phone.brand} {my_phone.model} with {my_phone.camera} camera and {my_phone.speakers} speakers.")
