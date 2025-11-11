from manimlib import *

class Robot:
    def __init__(self, size=2.0):
        self.head = Circle(radius=size/6.0)
        self.head.set_fill(color=WHITE, opacity=1.0)
        self.body = Square(side_length=size/3.0, stroke_color=RED)
        self.body.set_fill(color=RED, opacity=1.0)
        self.wheel1 = Circle(radius = size/24.0)
        self.wheel2 = Circle(radius = size/24.0)
        self.head.shift(UP*size/6.0)
        self.wheel1.shift(DOWN*(size/6.0 + size/24) + LEFT*size/12.0)
        self.wheel1.set_fill(color=BLACK, opacity=1.0)
        self.wheel2.shift(DOWN*(size/6.0 + size/24) + RIGHT * size/12.0)
        self.wheel2.set_fill(color=BLACK, opacity=1.0)
    def spawn(self):
        robot = VGroup(self.head, self.body, self.wheel1, self.wheel2)
        return robot

class HistProj(InteractiveScene):
    def construct(self):
        ## Create a 1-D grid
        # plane = NumberPlane(
        #     x_range=[0,5,1],
        #     y_range=[0,1,1],
        #     background_line_style={"stroke_opacity":0.5}
        # )
        # self.add(plane)

        ## Create a Square

        oned_grid = []
        no_of_grids = 10
        side_l = 2.0
        move_l = 0.0
        for i  in range(no_of_grids):
            oned_grid.append(Square(side_length=side_l))
        for i in range(no_of_grids):
            oned_grid[i].shift(RIGHT*(move_l+side_l/2) + UP*side_l/2)
            move_l += side_l
            self.add(oned_grid[i])

        ## Create a robot
        robot = Robot(size=2).spawn()
        self.add(robot)
        # self.add(Circle())
        # self.add(ThreeDAxes())
