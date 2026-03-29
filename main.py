import cv2
import time
from ursina import *
from vision import HandTracker

app = Ursina()

# --- THE CINEMATIC SETUP ---
window.title = "SPECTRE Cube Controller"
window.borderless = False
window.show_ursina_splash = True
Sky(texture='sky_sunset') # Atmospheric background

# High-End Lighting
sun = DirectionalLight()
sun.look_at(Vec3(1, -1, 1))
AmbientLight(color=color.rgba(120, 120, 120, 255))

tracker = HandTracker()
cap = cv2.VideoCapture(0)

# Build the Cube with "High-Gloss" materials
cubies = []
for x in range(-1, 2):
    for y in range(-1, 2):
        for z in range(-1, 2):
            if x == 0 and y == 0 and z == 0: continue
            
            # Use 'white_cube' texture to allow specular highlights (shiny spots)
            cubie = Entity(model='cube', color=color.black, position=(x, y, z), 
                           scale=(0.98, 0.98, 0.98), texture='white_cube')
            
            # Thick stickers for 3D realism
            def add_face(pos, col, sca):
                Entity(model='cube', color=col, scale=sca, position=pos, parent=cubie, texture='white_cube')

            if x == 1: add_face((0.5, 0, 0), color.red, (0.02, 0.8, 0.8))
            if x == -1: add_face((-0.5, 0, 0), color.orange, (0.02, 0.8, 0.8))
            if y == 1: add_face((0, 0.5, 0), color.white, (0.8, 0.02, 0.8))
            if y == -1: add_face((0, -0.5, 0), color.yellow, (0.8, 0.02, 0.8))
            if z == -1: add_face((0, 0, -0.5), color.green, (0.8, 0.8, 0.02))
            if z == 1: add_face((0, 0, 0.5), color.blue, (0.8, 0.8, 0.02))
            cubies.append(cubie)

cube_pivot = Entity()
for c in cubies:
    c.parent = cube_pivot

# Target variables for smoothing
target_rot = Vec3(25, 35, 0)
velocity = Vec3(0,0,0)

def update():
    global target_rot
    success, frame = cap.read()
    if not success: return
    
    frame, landmarks = tracker.process_frame(frame)
    
    # LERP: This is the secret to "Smoothness"
    # The cube 'chases' the target rotation instead of snapping to it
    cube_pivot.rotation = lerp(cube_pivot.rotation, target_rot, time.dt * 8)
    
    if landmarks:
        hand = landmarks[0]
        # Using palm center (landmark 9) for more stable rotation than finger tips
        palm = hand[9] 
        thumb = hand[4]
        index = hand[8]
        
        # Pinch distance
        dist = ((thumb.x - index.x)**2 + (thumb.y - index.y)**2)**0.5
        
        if dist < 0.05:
            # Map palm movement to rotation speed
            # Moving hand left/right rotates Y, Up/Down rotates X
            target_rot.y += (palm.x - 0.5) * -10
            target_rot.x += (palm.y - 0.5) * 10

    cv2.imshow("Vision Processing", frame)

EditorCamera()
app.run()