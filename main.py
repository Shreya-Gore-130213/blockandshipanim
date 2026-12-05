import random
import pgzrun
import itertools

WIDTH = 500
HEIGHT = 500

#block coordinates

#block_coords = [(-450,450),(450,450),(450,-450),(-450,-450)]
#block_positions = itertools.cycle(block_coords)

block = Actor('block',center=(50,50))
ship = Actor('ship',center=(250,250))

def calldraw():
    block.draw()
    ship.draw()

pgzrun.go()







































































































