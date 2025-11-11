from manimlib import *

class Histogram(InteractiveScene):
    def construct(self):
        ## Draw Circle
        circle = Circle()
        square = Square()
        text = Text("Hello World!")
        text.to_edge(UP)
        # self.add(circle)
        self.add(square)
        self.play(Write(text),run_time=3)
        self.play(Transform(text[0], circle, run_time=5))
        # self.play(ShowCreation(circle))
        # self.add(ThreeDAxes())

        ## Create a number plane
        # NumberPlane creates both axes and a grid. Configure spacing and style here:
        plane = NumberPlane(
            x_range=[0, 5, 1],      # start, end, step for ticks
            y_range=[-3, 3, 1],
            background_line_style={
                "stroke_color": GREY_A,
                "stroke_width": 1,
                "stroke_opacity": 0.8,
            },
            axis_config={
                "stroke_color": WHITE,
                "stroke_width": 2,
            }
        )
        self.add(plane)