
import glfw
from OpenGL.GL import *
import numpy as np
from datapoints import createDatapoints

data = np.array(createDatapoints(), dtype=np.float32)

weights = data[:, 2]
max_weight = np.max(weights)
min_weight = np.min(weights)
weights = (weights - min_weight) / (max_weight - min_weight)
scaled_sizes = weights * 2.0 + 0.5 

sorted_indices = np.argsort(weights)
data = data[sorted_indices]
scaled_sizes = scaled_sizes[sorted_indices]


def coordinate(width, height):
    x_min = np.min(data[:, 0])
    x_max = np.max(data[:, 0])
    y_min = np.min(data[:, 1])
    y_max = np.max(data[:, 1])
    x_range = x_max - x_min
    y_range = y_max - y_min
    scale_factor = 2.0 / max(x_range, y_range)
    x_center, y_center = (x_min + x_max) / 2, (y_min + y_max) / 2

    glViewport(0, 0, width, height)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glScalef(scale_factor, scale_factor, 1.0)
    glTranslatef(-x_center, -y_center, 0.0)


def draw_circle(center, radius, color, thickness=0.3):
    glColor3f(*color)
    glBegin(GL_TRIANGLE_STRIP)
    for angle in np.linspace(0, 2 * np.pi, 36):
        x = center[0] + radius * np.cos(angle)
        y = center[1] + radius * np.sin(angle)
        glVertex2f(x, y)
        glVertex2f(x + thickness, y)
    glEnd()

def render():
    for i in range(len(data)):
        x, y = data[i, :2]
        size = scaled_sizes[i]
        weight = weights[i]
        color = (weight, weight, weight)
        draw_circle((x, y), size, color)
        draw_circle((x, y), size * 0.1, (0.0, 0.0, 0.0))
                                       
def main():
    if not glfw.init():
        return
    window = glfw.create_window(800, 600, "Data Visualization", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)
    width, height = glfw.get_framebuffer_size(window)
    coordinate(width, height)


    glfw.set_framebuffer_size_callback(
        window, lambda window, width, height: coordinate(width, height)

    )

    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)
        glClearColor(0.0, 0.0, 0.0, 1.0)  # Black background

        render()  

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()
