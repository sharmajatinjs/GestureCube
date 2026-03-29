from ursina import *

app = Ursina()

# The Grid Array
cubies = []

# Build the 3x3x3 Rubik's layout
for x in range(-1, 2):
    for y in range(-1, 2):
        for z in range(-1, 2):
            if x == 0 and y == 0 and z == 0:
                continue # The invisible core
            
            cubie = Entity(model='cube', color=color.dark_gray, position=(x, y, z), scale=(0.95, 0.95, 0.95))
            
            # Attach colored faces
            if x == 1: Entity(model='cube', color=color.red, scale=(0.1, 0.9, 0.9), position=(0.5, 0, 0), parent=cubie)
            if x == -1: Entity(model='cube', color=color.orange, scale=(0.1, 0.9, 0.9), position=(-0.5, 0, 0), parent=cubie)
            if y == 1: Entity(model='cube', color=color.white, scale=(0.9, 0.1, 0.9), position=(0, 0.5, 0), parent=cubie)
            if y == -1: Entity(model='cube', color=color.yellow, scale=(0.9, 0.1, 0.9), position=(0, -0.5, 0), parent=cubie)
            if z == -1: Entity(model='cube', color=color.green, scale=(0.9, 0.9, 0.1), position=(0, 0, -0.5), parent=cubie)
            if z == 1: Entity(model='cube', color=color.blue, scale=(0.9, 0.9, 0.1), position=(0, 0, 0.5), parent=cubie)

            cubies.append(cubie)

# The invisible core that handles the math for rotations
pivot = Entity()

def input(key):
    if key == 'r':
        # 1. Grab all 9 cubies currently on the right face
        for c in cubies:
            if c.world_x > 0.5:
                c.parent = pivot
        
        # 2. Animate the rotation of the pivot
        pivot.animate_rotation_x(pivot.rotation_x + 90, duration=0.4)
        
        # 3. Detach them after animation finishes so the grid stays stable
        invoke(release_cubies, delay=0.45)

def release_cubies():
    for c in cubies:
        if c.parent == pivot:
            world_pos = c.world_position
            world_rot = c.world_rotation
            c.parent = scene
            c.world_position = world_pos
            c.world_rotation = world_rot
    pivot.rotation = (0,0,0)

# Allows you to click and drag the background to look around the cube
EditorCamera()

app.run()