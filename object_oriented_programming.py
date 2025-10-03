# Object-Oriented Programming Example: Smartphone
# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage_gb, camera_mp):
        self.brand = brand                  # Brand of the phone (e.g., Apple)
        self.model = model                  # Model of the phone (e.g., iPhone 13)
        self.storage_gb = storage_gb        # Storage capacity in GB
        self.camera_mp = camera_mp          # Camera resolution in megapixels

    def phone_info(self):
        return (f"{self.brand} {self.model} with {self.storage_gb}GB storage "
                f"and {self.camera_mp}MP camera")

    def take_photo(self):
        return "Click! Photo taken."

# Derived class: SmartphonePro inherits from Smartphone
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, storage_gb, camera_mp, face_id_enabled):
        super().__init__(brand, model, storage_gb, camera_mp)  # Initialize base attributes
        self.__face_id_enabled = face_id_enabled               # Encapsulated attribute (private)

    # Method overriding to add Face ID info
    def phone_info(self):
        base_info = super().phone_info()  # Call base class method
        face_id_status = "with Face ID enabled" if self.__face_id_enabled else "without Face ID"
        return f"{base_info} {face_id_status}"

    # Encapsulation: getter method to access face_id feature
    def is_face_id_enabled(self):
        return self.__face_id_enabled

# Creating objects
phone1 = Smartphone("Apple", "iPhone 13", 128, 12)
phone2 = SmartphonePro("Apple", "iPhone 13 Pro", 256, 12, True)

# Using methods
print(phone1.phone_info())       # Output: Apple iPhone 13 with 128GB storage and 12MP camera
print(phone1.take_photo())       # Output: Click! Photo taken.

print(phone2.phone_info())       # Output: Apple iPhone 13 Pro with 256GB storage and 12MP camera with Face ID enabled
print(phone2.is_face_id_enabled())  # Output: True
