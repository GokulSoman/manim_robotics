from manimlib import *

class Robot:
    def __init__(self, size=2.0):
        head_radius = size/(3*2)
        body_length = size/3
        wheel_radius = size/24
        self.head = Circle(radius=head_radius)
        self.head.set_fill(color=WHITE, opacity=1.0)
        self.body = Square(side_length=body_length, stroke_color=RED)
        self.body.set_fill(color=RED, opacity=1.0)
        self.wheel1 = Circle(radius = wheel_radius)
        self.wheel2 = Circle(radius = wheel_radius)
        self.head.shift(UP*body_length/2)
        self.wheel1.shift(DOWN*(body_length/2 + wheel_radius) + LEFT*body_length/4)
        self.wheel1.set_fill(color=BLACK, opacity=1.0)
        self.wheel2.shift(DOWN*(body_length/2 + wheel_radius) + RIGHT * body_length/4)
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

        ## Create a 1D grid

        oned_grid = []
        no_of_grids = 10
        side_l = 2.0
        move_l = 0.0
        for i  in range(no_of_grids):
            oned_grid.append(Square(side_length=side_l))
        for i in range(no_of_grids):
            oned_grid[i].shift(RIGHT*(move_l+side_l/2) + UP*side_l/2)
            move_l += side_l
            self.play(ShowCreation(oned_grid[i]), run_time=0.4)


        ## Create obstacles

        doors = [2,4,7]
        for door in doors:
            self.play(oned_grid[door].animate.set_fill(color=RED, opacity=1))
            # addruntime
            # self.wait(0.01)

        ## Create a robot
        robot = Robot(size=2).spawn()
        head, body, wheel1, wheel2 = robot
        self.add(robot)
        ground = Line(end=(no_of_grids*side_l*2,0,0))
        edge_point = wheel1.point_at_angle(3*PI/2)
        ground.move_to(edge_point + LEFT, aligned_edge=LEFT)
        self.play(ShowCreation(ground))
        # self.add(Circle())
        # self.add(ThreeDAxes())
