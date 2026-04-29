class Plane:
    def __init__(self, name, location, color, model, size, speed, passengers):
        self.name = name
        self.location = location
        self.color = color
        self.model = model
        self.size = size
        self.speed = speed
        self.passengers = passengers
plane1 = Plane('Fighter jet','China','White', '2026' , 'smaller', 1500, 2)        
plane2 = Plane('Boeing 373' , 'United States', 'Black', '2026', 'large', 600,230)
plane3 = Plane('Private jet','Canada','Green', '2025','small', 500, 19)
plane4 = Plane('Cargo', 'UAE', 'Black', '2026' , 'larger', 500, 2)

class House:
    def __init__(self, name, location , owner, size, paint_color, number_rooms, roof_type, ):
        self.name = name
        self.location = location
        self.owner = owner
        self.size = size
        self.paint_color = paint_color
        self.number_rooms = number_rooms
        self.roof_type = roof_type
house1 = House('Bungalow' , 'Kampala','Belinda', 200 , 'Pink', 5, 'Gable' )
house2 = House('Cottage', 'Mukono', 'Irene', 120, 'Green', 6, 'Thatched')
house3 = House('Villa', 'Gayaza','Anitah', 500, 'Blue', 15, 'Flat')
house4 = House ('Townhouse','Wakiso','Peter', 180, 'Violet', 10, 'Low-pitched')

class Fruit:
    def __init__(self, name, color, shape, vitamin, taste, weight, number_of_seeds):
        self.name = name
        self.color = color
        self.shape = shape
        self.vitamin = vitamin
        self.taste = taste 
        self.weight = weight
        self.number_of_seeds = number_of_seeds
fruit1 = Fruit('Apple', 'Green', 'Spherical', 'C', 'Sweet', 250, 5)
fruit2 = Fruit('Orange', 'Orange', 'Spherical', 'C', 'Sweet and slightly sour', 200, 10)
fruit3 = Fruit('Lemon', 'Green', 'Oval', 'C', 'Very sour', 700, 8)
fruit4 = Fruit('Mango', 'Yellow', 'Oval', 'A', ' Sweet', 120, 1)

class Plant:
    def __init__(self, name, height, weight, root_type, leaf_type, stem_type ,flower_color):
        self.name = name
        self.height = height
        self.weight = weight
        self.root_type = root_type
        self.leaf_type = leaf_type
        self.stem_type = stem_type
        self.flower_color = flower_color
plant1 = Plant('Mango', 30, 2000, 'Tap', 'Simple', 'Woody', 'White to yellowish')
plant2 = Plant ('Maize', 7, 60, 'Fibrous', 'Large', 'Soft', 'Purple / reddish')
plant3 = Plant('Rose', 2, 1, 'Tap', 'Compound', 'Wood', 'pink')
plant4 = Plant ('Banana', 3, 2, 'Fibrous', 'Long', 'herbaceous', 'green')

class Forest:
    def __init__(self, name, location, inhabitants,size, soil, climate, topography):
        self.name = name
        self.location = location
        self.inhabitants = inhabitants
        self.size = size
        self.soil = soil
        self.climate = climate
        self.topography = topography
forest1 = Forest('Mabira', 'Buikwe', 'Monkeys', 300, 'red loamy', 'Warm tropical', 'gentle hills')
forest2 = Forest('Kibale', 'Western Uganda', 'Chimpanzees', 766, 'Fertile volcanic', 'Warm and wet', 'flat')
forest3 = Forest('Budongo', 'Northwestern Uganda', 'baboons', 825, 'loamy soil', 'Tropical', 'Flat to gently rolling land')
forest4 = Forest('Kalinzu','Western Uganda', 'monkeys', 147, 'Fertile', 'Tropical', 'Hilly')

class Country:
    def __init__(self,name,president,population_size,capital_city,currency,location,official_language):
        self.name = name
        self.president = president
        self.population_size = population_size
        self.capital_city = capital_city
        self.currency = currency
        self.location = location
        self.official_language = official_language
country1 = Country('Uganda', 'Yoweri Museveni' , '48M','Kampala', 'Ugandan Shilling', 'East Africa', 'English')
country2 = Country('Kenya', 'William Ruto', '55M', 'Nairobi', 'Kenyan Shilling', 'East Africa', 'Swahili')
country3 = Country('Tanzania', 'Samia Suluhu Hassan', '65M', 'Dodoma', 'Tanzanian Shilling', 'East Africa', 'Swahili')
country4 = Country('Congo', 'Félix Tshisekedi', '100M', 'Kinshasa', 'Congolese Franc', 'Central Africa', 'French')

class Trouser:
    def __init__(self, name,color,size,material,style,pockets_number,fit):
        self.name = name
        self.color = color
        self.size = size
        self.material = material
        self.style = style
        self.pockets_number = pockets_number
        self.fit = fit 
trouser1 = Trouser("Jean", "Blue", "M", "Denim", "Casual", 4, "Slim fit")
trouser2 = Trouser("Formal", "Black", "L", "Wool", "Formal", 2, "Regular fit")
trouser3 = Trouser("Khaki Chinos", "Khaki", "M", "Cotton", "Smart Casual", 4, "Slim fit")
trouser4 = Trouser("Jogger Pants", "Grey", "S", "Polyester", "Sport", 2, "Loose fit")