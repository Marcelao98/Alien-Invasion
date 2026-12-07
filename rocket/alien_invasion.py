import sys

import pygame

from settings import Settings
from rocket import Rocket
import game_functions as gf



def run_game():
    # Initialize pygame, settings, and screen object.
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption("Alien Invasion")
    # Set the background color.

    # Make a rocket
    rocket = Rocket(ai_settings, screen)

    #Start the main loop for the game.

    while True:

        gf.check_events(rocket)
        rocket.update()
        gf.update_screen(ai_settings,screen,rocket)


        
        

run_game()                


#Oh nice babies we opened the screen of the game, ain't that cool, it doesnt really do anything just yet just that is one for the books hahaha

