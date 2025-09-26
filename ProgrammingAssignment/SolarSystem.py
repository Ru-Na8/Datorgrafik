import glfw
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import numpy as np
from sphere import generateSphere as generate_sphere_data

# planets
planet_orbits = [5.0, 8.0, 11.0, 14.0]  
planet_sizes = [0.5, 0.6, 0.8, 1.0]    
planet_speeds = [0.01, 0.02, 0.015, 0.01]  

planet_colors = [(0.5, 0.5, 0.5),
                (1.0, 0.5, 0.0), 
                (0.0, 1.0, 0.0), 
                (1.0, 0.0, 0.0)]  

# moon
moon_orbit = 2.0  
moon_size = 0.2   
moon_speed = 0.05

# sun
sun_size = 3.0
sun_color = (1.0, 1.0, 0.0)
sun_speed = 0.0
sun_position = [0.0, 0.0, 0.0]


# camera 
camera_distance = 50.0
camera_angle = [20.0, 0.0]  
mouse_last_pos = None
mouse_dragging = False


def lighting():
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)

    light_pos = [0.0, 0.0, 0.0, 1.0] 
    ambient = [0.2, 0.2, 0.2, 1.0]
    diffuse= [1.0, 1.0, 1.0, 1.0]

    glLightfv(GL_LIGHT0, GL_POSITION, light_pos)
    glLightfv(GL_LIGHT0, GL_AMBIENT, ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, diffuse)

def material(color, shininess):
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, color)
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, shininess)

def camera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, 1.0, 1.0, 100.0)

    x = camera_distance * np.cos(np.radians(camera_angle[0])) * np.sin(np.radians(camera_angle[1]))
    y = camera_distance * np.sin(np.radians(camera_angle[0]))
    z = camera_distance * np.cos(np.radians(camera_angle[0])) * np.cos(np.radians(camera_angle[1]))
    
    gluLookAt(x, y, z, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def sun():
    glPushMatrix()
    glMaterialfv(GL_FRONT_AND_BACK, GL_EMISSION, [1.0, 1.0, 0.0, 1.0])  
    glutSolidSphere(sun_size, 50, 50) 
    glPopMatrix()

def planet(i, t):
    angle = planet_speeds[i] * t
    x = planet_orbits[i] * np.cos(angle)
    z = planet_orbits[i] * np.sin(angle)
    material(list(planet_colors[i]) + [1.0], 50.0)
    glPushMatrix()
    glTranslatef(x, 0.0, z)
    glutSolidSphere(planet_sizes[i], 30, 30)
    glPopMatrix()
    return x, z

def moon(t, planet_pos):
    angle = moon_speed * t
    x = planet_pos[0] + moon_orbit * np.cos(angle)
    z = planet_pos[1] + moon_orbit * np.sin(angle)
    material([0.5, 0.5, 0.5, 1.0], 10.0)  
    glPushMatrix()
    glTranslatef(x, 0.0, z)
    glutSolidSphere(moon_size, 20, 20)
    glPopMatrix()

def key_callback(window, key, scancode, action, mods):
    global camera_angle, camera_distance

    if action == glfw.PRESS or action == glfw.REPEAT:
        if key == glfw.KEY_UP:
            camera_angle[0] = min(camera_angle[0] + 5, 89)  
        elif key == glfw.KEY_DOWN:
            camera_angle[0] = max(camera_angle[0] - 5, -89)
        elif key == glfw.KEY_LEFT:
            camera_angle[1] -= 5
        elif key == glfw.KEY_RIGHT:
            camera_angle[1] += 5
        elif key == glfw.KEY_W:
            camera_distance = max(camera_distance - 2, 5)  
        elif key == glfw.KEY_S:
            camera_distance = min(camera_distance + 2, 100)  

def mouse_button_callback(window, button, action, mods):
    global mouse_x, mouse_y
    if button == glfw.MOUSE_BUTTON_LEFT:
        if action == glfw.PRESS:
            mouse_x = True
            mouse_y = glfw.get_cursor_pos(window)
        elif action == glfw.RELEASE:
            mouse_x = False
            mouse_y = None


def cursor_position_callback(window, xpos, ypos):
    global mouse_last_pos, mouse_dragging

    if mouse_dragging and mouse_last_pos is not None:
        dx = xpos - mouse_last_pos[0]
        dy = ypos - mouse_last_pos[1]

        camera_angle[1] += dx * 0.2  
        camera_angle[0] -= dy * 0.2  

        camera_angle[0] = max(min(camera_angle[0], 89), -89)

        mouse_last_pos = (xpos, ypos)  

def main():
    if not glfw.init():
        return

    window = glfw.create_window(800, 600, "Solar System", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)
    glfw.set_key_callback(window, key_callback)
    glfw.set_mouse_button_callback(window, mouse_button_callback)
    glfw.set_cursor_pos_callback(window, cursor_position_callback)
    glutInit()

    glEnable(GL_DEPTH_TEST)

    t = 0
    
    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glClearColor(0.0, 0.0, 0.0, 1.0)  
        
        glLoadIdentity()
        camera()
        lighting()

        sun()
        glMaterialfv(GL_FRONT_AND_BACK, GL_EMISSION, [0.0, 0.0, 0.0, 1.0])  

        planet_positions = []
        for i in range(len(planet_orbits)):
            pos = planet(i, t)
            planet_positions.append(pos)

        moon(t, planet_positions[2])

        glfw.swap_buffers(window)
        glfw.poll_events()

        t += 1  

    glfw.terminate()

if __name__ == "__main__":
    main()
