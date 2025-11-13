from manimlib import *

# from rotation_utils import *
def polar_to_cartesian(r, theta):
    """
    the output is in 3d cartesian
    """
    return np.array([r*math.cos(theta), 
                     r*math.sin(theta),
                     0.0])

class Robot:
    def __init__(self, size=2.0):
        head_radius = size/(3*2)
        body_length = size/3
        wheel_radius = size/24
        self.head = Circle(radius=head_radius)
        self.head.set_fill(color=WHITE, opacity=1)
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
        ## Create a 1D grid

        oned_grid = []
        grid_labels = []
        no_of_grids = 10
        side_l = 2.0
        move_l = 0.0
        initial_l = 0.1
        for i  in range(no_of_grids):
            oned_grid.append(Square(side_length=initial_l))
        full_grid = VGroup(oned_grid)
        for i in range(no_of_grids):
            oned_grid[i].shift(RIGHT*(move_l+side_l/2) + UP*side_l/2)
            move_l += side_l
            # self.play(ShowCreation(oned_grid[i]), run_time=0.4)
        # self.play(ShowCreation(full_grid), run_time=4)
        scene_time = 30
        fade_time = scene_time / no_of_grids
        # full_grid.scale(0.7)
        # for i in range(no_of_grids):
        #     # Animate enlargement and fade-in
        #     self.play(
        #         oned_grid[i].animate.scale(1),
        #         run_time=fade_time,
        #         rate_func=smooth
        #     )
        scale = side_l/initial_l
        full_grid.set_stroke(opacity=0)
        self.play(
            LaggedStart(
                *[sq.animate.scale(scale).set_stroke(opacity=1) for sq in full_grid],
                lag_ratio=0.15,
                run_time=fade_time
            )
        )


        ## add indices
        scene_time = 3
        time_per_anim = scene_time/no_of_grids
        for i in range(no_of_grids):
            
            grid_labels.append(Text(f"{i}"))
            grid_labels[i].move_to(oned_grid[i].get_center())
            self.play(Write(grid_labels[i]), run_time=0.1)
            self.play( LaggedStart(
                    ApplyMethod(grid_labels[i].shift, UP * side_l),
                    lag_ratio=1.0,   # delay of 1 second between animations
                    run_time=time_per_anim      # total animation time
                )
            )
        grid_labels = VGroup(grid_labels)


        ## Create doors

        doors = [2,4,7]
        for door in doors:
            self.play(oned_grid[door].animate.set_fill(color=RED_E, opacity=1))
            # addruntime
            # self.wait(0.01)

        ## Create a robot
        robot = Robot(size=2).spawn()
        head, body, wheel1, wheel2 = robot
        # self.add(robot)
        ground = Line(end=(no_of_grids*side_l*1.2,0,0))
        edge_point = wheel1.point_at_angle(3*PI/2)
        ground.move_to(edge_point + LEFT, aligned_edge=LEFT)
        self.play(ShowCreation(ground))
        ground_label = Text("Ground").move_to(ground,aligned_edge=RIGHT).shift(DOWN*0.5)
        self.play(Write(ground_label))
        # self.add(Circle())
        # self.add(ThreeDAxes())
        robot.set_opacity(0)
        self.play(robot.animate.set_opacity(1))

        ## Move the robot
        self.play(ApplyMethod(robot.shift,RIGHT*side_l/2))
        glow = AnimatedBoundary(
            oned_grid[0],
            colors=[YELLOW, MAROON],  # colors cycle between these
            cycle_rate=0.5        # speed of glow movement
        )
        self.add(glow)
        for i in range(no_of_grids):
            self.remove(glow)
            glow = AnimatedBoundary(
            oned_grid[i],
            colors=[YELLOW, MAROON],  # colors cycle between these
            cycle_rate=5         # speed of glow movement
        )
            self.add(glow)
            
            self.play(ApplyMethod(robot.shift,RIGHT*side_l))
        
        self.remove(glow)
            
            # self.play(AnimatedBoundary)


        ## Create a circle
        
        rad1 = no_of_grids*side_l/(2*PI)
        rad2 = rad1 + side_l
        # circle1 = Circle(stroke_color=WHITE, radius=rad1)
        # circle1.move_to(oned_grid[4]).shift(RIGHT*side_l/2 + UP*(side_l/2+ rad1))
        # circle2 = Circle(stroke_color=WHITE, radius=rad2)
        # circle2.move_to(circle1)
        # self.add(circle1)
        # self.add(circle2)
        grid_to_seg = {x: (x+3) % 10 for x in range(10)}
        seg_to_grid = {grid_to_seg[y]:y for y in grid_to_seg}

        # for filling doors
        doors_in_seg = [grid_to_seg[i] for i in doors]

        seg_thetas = np.linspace(0, 2*PI, no_of_grids+1)
        theta_diff = seg_thetas[1]-seg_thetas[0]
        segments = []
        for i in range(no_of_grids):
            segment = AnnularSector(angle= theta_diff,
            start_angle=   seg_thetas[i],
            inner_radius=   rad1,
            outer_radius=  rad2,
            arc_center= ORIGIN)
            # segment.set_fill(BLACK)
            segment.set_opacity(0.0)
            # make the doors segments red
            if i in doors_in_seg:
                segment.set_opacity(1.0)
                segment.set_fill(color=RED_D)
            segment.set_stroke(color=WHITE, opacity=1.0, width=5.0)
            segments.append(segment)
        # for i in range(no_of_grids):
        #     self.add(segments[i])
        segments = VGroup(segments)
        segments.move_to(oned_grid[4]).shift(RIGHT*side_l/2 + UP*(side_l/2+ rad1))
        new_center = segments.get_center()
        # self.add(Circle(radius=1).move_to(new_center))
        # self.add(segments)
        # self.play(Transform(full_grid, segments))
        scene_time=5
        # for i in range(no_of_grids//2 - 1,-1, -1):
        #     pairs = [i, no_of_grids - i - 1]
        #     self.remove(oned_grid[i])
        #     self.remove(oned_grid[no_of_grids - i - 1])
        #     # self.remove(oned_grid[i])
        #     # self.remove(oned_grid[no_of_grids - i])
        #     anims = [TransformFromCopy(oned_grid[k], segments[grid_to_seg[k]]) for k in pairs]
        #     self.play(*anims,
        #               run_time= 0.35)# scene_time/no_of_grids*2)
        #     # self.play(TransformFromCopy(oned_grid[i], segments[grid_to_seg[i]]),
        #             #   run_time=scene_time/no_of_grids)

        # test 2
        all_anims = []
        for i in range(no_of_grids // 2 - 1, -1, -1):
            pairs = [i, no_of_grids - i - 1]
            self.remove(oned_grid[i], oned_grid[no_of_grids - i - 1])
            all_anims += [TransformFromCopy(oned_grid[k], segments[grid_to_seg[k]]) for k in pairs]

        seg_label_loc = [(polar_to_cartesian(rad1 - 1, x + theta_diff/2) + new_center) for x in seg_thetas[:10]]
        all_anims.extend([grid_labels[i].animate.move_to(seg_label_loc[grid_to_seg[i]]) for i in range(no_of_grids)])
        self.play(AnimationGroup(*all_anims, lag_ratio=0, run_time=scene_time))

        ## Bring back the squares
        # scene_time=4
        # for i in range(no_of_grids):
        #     self.play(Transform(segments[i], oned_grid[i]),
        #               run_time=scene_time/no_of_grids)
        anims = [Transform(segments[seg_to_grid[i]], oned_grid[i]) for i in range(no_of_grids)]
        self.play(*anims, run_time=1)


        # add lines

    
        ## add normal distribution graph

        # Create axes
        axes = Axes(
            x_range=[-no_of_grids*side_l/2, no_of_grids*side_l/2, 1],
            y_range=[0, 0.5, 0.1],
            width=no_of_grids*side_l,
            height=4,
            axis_config={"color": GREY_A}
        )
        # self.add(axes)

        # Define the normal distribution function
        def normal_dist(x, mu=0, sigma=1):
            return (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)

        # Create the bell curve
        curve = axes.get_graph(lambda x: normal_dist(x, 0, 1), color=BLUE)# , step_size=0.01)
        curve.move_to(oned_grid[0], aligned_edge=LEFT)
        curve.shift(DOWN*5)

        # Add label
        label = Text("Normal Distribution", color=WHITE).move_to(curve, aligned_edge=LEFT).shift(DOWN*0.5)

        # Animate appearance
        self.play(ShowCreation(curve), FadeIn(label))
        self.wait(2)
