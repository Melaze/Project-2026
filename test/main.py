from game import Game
from config import *
from player import Player
from locations.menu import Menu
from locations.play_rooms import PlayRooms
from locations.city import City
from locations.base_interior import BaseInterior
from locations.tech_room import TechRoom
from locations.forest import Forest
from locations.ufo import UFO
from locations.ufo_control import UFOControl
from locations.how_to import HowTo

if __name__ == "__main__":
    Game().run()