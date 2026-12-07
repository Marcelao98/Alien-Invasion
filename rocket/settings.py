class Settings():
    ##A class to store all settings for Alien Invasion.
    def __init__(self):
        #Initialize the game settings
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        #self.bg_color = (230,230,230)
        #Now this is just a variation for exercise one of the book, where they ask to make the screen blue :D
        self.bg_color = (0,0,250)

        # Rocket settings
        self.rocket_speed_factor = 1.5
        