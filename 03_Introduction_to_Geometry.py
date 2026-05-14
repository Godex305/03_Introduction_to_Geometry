from manim import *
import numpy as np
import random
config.pixel_height=1080
config.pixel_width=1920
config.frame_height=9
config.frame_width=16

class Slide_1_Intro(Scene):
    def construct(self):
        Intro = Text("Hello Learners")

        Intro.move_to(ORIGIN)

        Intro.scale(2)

        self.play(Write(Intro),run_time=2)

        self.wait()

        self.play(FadeOut(Intro))

class Slide_2_Title(Scene):
    def construct(self):

        lecture_01 = Text("Lecture - 03")

        lecture_01.to_edge(LEFT).shift(RIGHT*0.7+UP*1.2)

        self.play(Write(lecture_01))

        Intro_to_Geo = Text("Introduction to Geometry").scale(2).set_color_by_gradient("#00C9FF", "#92FE9D", "#6A5ACD")

        self.play(Write(Intro_to_Geo))

        Intro_to_Geo.set_z_index(3)

        num_rays = 12

        length = 2.5

        center = np.array([6, 0, 0])

        circle = Circle(radius=1.5,color=BLACK,fill_opacity=1).move_to([6,0,0])

        circle.set_z_index(2)

        rays1 = VGroup()
        for i in range(num_rays):
            angle = 2*PI*i/num_rays
            end_point = center + length*np.array([np.cos(angle), np.sin(angle), 0])

            #  Reverse direction

            ray1 = Line(center,end_point).scale(0.8)

            rays1.add(ray1)

        self.bring_to_back(rays1)
        self.add(circle)

        self.play(*[Create(ray1) for ray1 in rays1], run_time=0.5)

        rays1.set_z_index(1)

        self.play(circle.animate.scale(2),run_time=0.5)

        self.wait()

class Slide_3_Topic_to_be_Covered(Scene):
    def construct(self):
        TITLE_COLOR = WHITE
        HEADING_COLOR = YELLOW
        TEXT_COLOR = "#E6E6E6"
        #PLANE = NumberPlane()
        #self.add(PLANE)
        title = Text("Topics to be Covered",color=TITLE_COLOR).scale(1.2).to_edge(UP)

        box_1_title = SurroundingRectangle(title,color=YELLOW,buff=0.3)

        self.play(Write(title),run_time=1,rate_func=linear)

        self.play(Create(box_1_title),run_time=0.6)

        self.play(FadeOut(box_1_title))

        self.wait(1)

        Line_1 = MathTex(r"\text{We will try to know about :}",color=TEXT_COLOR ).scale(0.85)
        #-----------Topic 1 -----Curves and Their Types-------------------

        Topic_1 = MathTex(r"\text{Curves and Their types}",color=TEXT_COLOR).to_edge(LEFT).shift(RIGHT*1.5+UP*1.5).scale(1.2)

        Line_1.next_to(title,DOWN*2).to_edge(LEFT).shift(RIGHT*0.5)

        self.play(Write(Line_1),run_time=1,rate_func=linear)
        self.play(Write(Topic_1),run_time=1,rate_func=linear)

        #-----------Open curve and closed curves---------------
        open_curve = ParametricFunction(lambda t: np.array([t*np.cos(t),t*np.sin(t),0]),t_range = [0,7*PI],color=YELLOW,stroke_width=2).scale(0.042)

        close_curve = Triangle(
            color=BLUE,
            stroke_width=5
        )
        curve_Group = VGroup(open_curve,close_curve).arrange(RIGHT,buff=1).move_to([4,1.5,0])
        self.play(TransformFromCopy(Topic_1,curve_Group))

        #----------Topic 2 -----Component of closed figures--------------
        Topic_2 = MathTex(r"\text{Components of Closed Curves}",color=TEXT_COLOR)
        Topic_2.next_to(Topic_1,DOWN).scale(1.2).shift(DOWN*1.2+RIGHT*0.8)
        self.play(Write(Topic_2),run_time=1)

        #------------Arbitary---closed curve-----------------------
        closed_curve = VMobject()

        points = [
            [-2, 0, 0],
            [-1, 2, 0],
            [1, 1.5, 0],
            [2, 0, 0],
            [1, -2, 0],
            [-1, -1, 0],
            [-2, 0, 0],   # same as starting point
        ]

        closed_curve.set_points_smoothly(points)

        closed_curve.set_color(GREEN)
        closed_curve.set_stroke(width=4)
        closed_curve.scale(0.5)
        closed_curve.move_to([5,-1,0])
        # Animate
        self.play(TransformFromCopy(Topic_2,closed_curve))
        self.play(closed_curve.animate.set_fill(opacity=0.02))
        self.wait()
        #------------Topic 3 Polygons-------------
        Topic_3 = MathTex(r"\text{Polygons and their Types}").next_to(Topic_2,DOWN).scale(1.2).shift(DOWN*1.5+LEFT*0.6)
        self.play(Write(Topic_3),run_time=0.7,rate_func=linear)

        #------different types of polygons---------------
        poly_1 = Triangle(color=RED,stroke_width=5)
        poly_2=Polygon([0, 2, 0],
                [2, 1, 0],
                [1.5, -1, 0],
                [-1.5, -1, 0],
                [-2, 1, 0],
                color=ORANGE).scale(0.6)
        poly_3 = Polygon([0,0,0],[0,1,0],[1,1,0],[1,0,0],color=YELLOW)
        poly_Group = VGroup(poly_1,poly_3,poly_2).arrange(RIGHT,buff=1).move_to([4,-3,0]).scale(0.8)
        self.play(TransformFromCopy(Topic_3,poly_Group),run_time=1)
        self.wait(0.5)
        self.play(FadeOut(*self.mobjects))

class Slide_4_Curves_and_Their_Types(Scene):
    def construct(self):
        TITLE_COLOR = WHITE
        HEADING_COLOR = YELLOW
        TEXT_COLOR = "#E6E6E6"
        #PLANE = NumberPlane()
        #self.add(PLANE)
        Topic_Title = Text("CURVES AND THEIR TYPES",color=TITLE_COLOR)
        Topic_Title.to_edge(UP)
        points_Title_box = SurroundingRectangle(Topic_Title,color=YELLOW,buff=0.3)
        self.play(Write(Topic_Title),run_time=1,rate_func=linear)
        self.play(Create(points_Title_box),run_time=1)
        self.play(FadeOut(points_Title_box))
        line_divider = Line(LEFT * 7, RIGHT * 7).next_to(Topic_Title,DOWN)
        self.play(Create(line_divider),run_time=1)
        self.wait()
        closed_curve = VMobject()

        points = [
            [-2, 1, 0],
            [-1, 2, 0],
            [0,1,0],
            [1, 1.5, 0],
            [2, 0, 0],
            [1, -2, 0],
            [-1, -1, 0],
            [-2,-2,0],
            [-3,-1,0],
            [-2.5,0,0],
            [-2, 1, 0],   # same as starting point
        ]

        closed_curve.set_points_smoothly(points)

        closed_curve.set_color(GREEN)
        closed_curve.set_stroke(width=4)

        self.play(Create(closed_curve),run_time=2.5)
        self.wait(0.5)
        self.play(Indicate(closed_curve))
        self.play(FadeOut(closed_curve))

        definition_text = MathTex(r"\text{Definition :}",color=HEADING_COLOR).to_edge(LEFT).shift(UP*2).scale(0.8)
        self.play(Write(definition_text),run_time=0.8,rate_func=linear)
        definiton_of_curve = MathTex(r"\text{The curve is obtained by moving a  pencil along a curved edge (like bangle or coin).}",color=TEXT_COLOR).next_to(definition_text,DOWN).shift(RIGHT*6.5).scale(0.8)

        self.play(Write(definiton_of_curve),run_time=1,rate_func=linear)

        #--------curve_animation----------
        curve= Circle(radius=1.7,color=BLUE)
        curve_arc = Arc(radius=2,start_angle=11*PI/6,angle=PI/2,color=RED,stroke_width=5)
        curve_group = VGroup(curve,curve_arc).shift(DOWN*1.7)
        self.play(FadeIn(curve))
        self.play(Create(curve_arc))
        self.play(FadeOut(curve))
        self.play(Rotating(curve_arc,angle=PI/2.4,about_point=curve_arc.get_center()),run_time=1)
        self.play(curve_arc.animate.move_to([0,-1.5,0]),run_time=0.8)
        self.play(curve_arc.animate.scale(1.5),run_time=0.8)
        curve_text = MathTex(r"\text{Curve}").move_to(curve_arc.get_center()).next_to(curve_arc,UP)
        self.play(FadeIn(curve_text))
        curve_group_1 = VGroup(curve_arc,curve_text)
        self.play(Indicate(curve_group_1))
        self.wait(0.5)
        keep_mob = [Topic_Title,line_divider]
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob not in keep_mob])
        self.wait(0.5)
        types_of_curves_text = MathTex(r"\text{There are two types of curves:}",color=TEXT_COLOR).to_edge(LEFT).shift(UP*2).scale(0.8)
        self.play(Write(types_of_curves_text),run_time=0.8,rate_func=linear)
        open_curve_text = MathTex(r"\text{I. Open Curves}",color=HEADING_COLOR).next_to(types_of_curves_text,DOWN).scale(1)
        closed_curve_text = MathTex(r"\text{II. Closed Curves}",color=HEADING_COLOR).next_to(open_curve_text,DOWN).scale(1).shift(DOWN*0.4)
        self.play(Write(open_curve_text),run_time=0.7)
        self.wait(0.4)
        self.play(Write(closed_curve_text),run_time=0.7)
        self.wait(0.5)
        self.play(AnimationGroup(FadeOut(types_of_curves_text),FadeOut(closed_curve_text),lag_ratio= 0))
        self.play(open_curve_text.animate.next_to(line_divider.get_center(),DOWN))
        self.wait(0.3)
        self.play(Write(definition_text),run_time=0.8,rate_func=linear)
        definiton_of_open_curve = MathTex(r"\text{The curve which does not end at starting point is called open curve.}",color=TEXT_COLOR).next_to(definition_text,DOWN).shift(RIGHT*6.5).scale(0.8)

        self.play(Write(definiton_of_open_curve),run_time=1,rate_func=linear)
        #---------------open curve 1 -------------------------
        open_curve_1 = VMobject()

        points = [
            [2, -3, 0],
            [2, 0, 0],
            [1,0,0],
            [0.5, -3, 0],
            [-0.5, -3, 0],
            [-1, 0, 0],
            [-1, -3, 0],
            [-2,-3,0],
            [-2,0,0],
        ]

        open_curve_1.set_points_as_corners(points)

        open_curve_1.set_color(GREEN)
        open_curve_1.set_stroke(width=4)
        open_curve_point_1 = Dot([2,-3,0],color=RED)
        open_curve_point_1_label = MathTex(r"A").next_to(open_curve_point_1,DOWN)
        open_curve_point_2 = Dot([-2,0,0],color=RED)
        open_curve_point_2_label = MathTex(r'B').next_to(open_curve_point_2,UP)
        open_curve_1_group = VGroup(open_curve_1,open_curve_point_1_label,open_curve_point_2_label,open_curve_point_2,open_curve_point_1).scale(0.7)
        self.play(Create(open_curve_1),run_time=1.5)
        self.wait(0.5)
        self.play(AnimationGroup(FadeIn(open_curve_point_1),FadeIn(open_curve_point_2),Write(open_curve_point_1_label),Write(open_curve_point_2_label),lag_ratio=0))
        self.wait(0.5)
        self.play(open_curve_1_group.animate.shift(LEFT*5))
        self.play(AnimationGroup(FadeOut(open_curve_point_1),FadeOut(open_curve_point_2),FadeOut(open_curve_point_1_label),FadeOut(open_curve_point_2_label),lag_ratio=0),run_time=0.5)
        #---------------open curve 2 -------------------------
        open_curve_2 = VMobject()

        points = [
            [1, 0, 0],
            [-1, -3, 0],
            [2,-3,0],
            [3, -1, 0],
            [1, -2, 0]
        ]

        open_curve_2.set_points_as_corners(points).shift(LEFT*2.5)

        open_curve_2.set_color(BLUE).scale(0.7)
        open_curve_2.set_stroke(width=4)
        self.play(Create(open_curve_2),run_time=1.5)
        self.wait(0.5)
        #-----------------open curve 3 ---------------
        open_curve_3 = ParametricFunction(lambda t: np.array([t*np.cos(t),t*np.sin(t),0]),t_range = [0,7*PI],color=YELLOW,stroke_width=4).scale(0.08).move_to([2,-1.5,0])

        close_curve = Triangle(
            color=BLUE,
            stroke_width=5
        )
        self.play(Create(open_curve_3),run_time=0.8)
        #---------- open curve 4 --------------------
        open_curve_4 = VMobject()

        points = [
            [6.5, -3, 0],
            [6.5, 0, 0],
            [4.5,0,0],
            [4.5, -3, 0],
        ]

        open_curve_4.set_points_as_corners(points)

        open_curve_4.set_color(ORANGE).scale(0.7)
        open_curve_4.set_stroke(width=4)
        self.play(Create(open_curve_4),run_time=1.5)
        self.wait(0.5)
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob not in keep_mob])
#---------------------closed curves ----------------------------------------
        closed_curve_text.next_to(line_divider.get_center(),DOWN)
        self.play(Write(closed_curve_text),run_time=0.5,rate_func=linear)
        self.wait(0.5)
        self.play(Write(definition_text),run_time=0.8,rate_func=linear)
        definition_of_closed_curve = MathTex(r"\text{A curve which begins and ends at the same point is called a closed curve.}").next_to(definition_text,DOWN).scale(0.8).shift(RIGHT*6.2)
        self.play(Write(definition_of_closed_curve),run_time=1.2,rate_func=linear)
        #-----------------closed curve 1 ----------
        point_A = Dot([0,-3,0],color=RED)
        point_A_label = MathTex(r"A").next_to(point_A,DOWN)
        point_A_group = VGroup(point_A,point_A_label)
        point_A_group.set_z_index(1)
        self.play(FadeIn(point_A_group))
        closed_curve_1 =  Circle(radius=2,color=BLUE)
        closed_curve_1.move_to([0,-1,0]).set_z_index(0)
        start_prop = 0.25
        closed_curve_1.rotate(-TAU*start_prop)
        self.play(Create(closed_curve_1),stroke_width=4)
        self.wait(0.5)
        self.play(FadeOut(point_A_group))
        self.play(closed_curve_1.animate.move_to([-6,-2,0]).scale(0.5),run_time=1,rate_func=smooth)
        #--------------------closed_curve 2 ----------------------------
        closed_curve_2 = VMobject()

        points = [
            [1, 0, 0],
            [-1, -3, 0],
            [2,-3,0],
            [3, -1, 0],
            [1, 0, 0]
        ]

        closed_curve_2.set_points_smoothly(points).shift(LEFT*3.5)

        closed_curve_2.set_color(YELLOW).scale(0.7)
        closed_curve_2.set_stroke(width=4)
        self.play(Create(closed_curve_2),run_time=1.5)
        self.wait(0.5)
        #------------------------closed_curve 3 ------------------------
        closed_curve_3 = Square(side_length=2,color=GREEN).move_to([1,-2,0])
        self.play(Create(closed_curve_3),run_time=0.8,rate_func=smooth,stroke_width=4)
        #-----------closed_curve 4 ------------------------
        closed_curve_4 = Triangle(stroke_width = 4,color=PINK).scale(1.4).move_to([5,-2,0])
        self.play(Create(closed_curve_4))
        self.wait(0.4)
        self.play(FadeOut(*self.mobjects))


class Slide_5_Components_of_Closed_Curves(Scene):
    def construct(self):

        TITLE_COLOR = WHITE
        HEADING_COLOR = YELLOW
        TEXT_COLOR = "#E6E6E6"

        #plane = NumberPlane()
        #self.add(plane)

        title = Text(
            "COMPONENTS OF CLOSED CURVE",
            color=TITLE_COLOR
        ).scale(0.8).to_edge(UP)

        title_box = SurroundingRectangle(title, color=YELLOW, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(Create(title_box), run_time=0.5)
        self.play(FadeOut(title_box))

        line_divider = Line(LEFT * 7, RIGHT * 7).next_to(title, DOWN)
        self.play(Create(line_divider), run_time=1)

        # ---------------- CLOSED CURVE ----------------

        closed_curve = VMobject()

        points = [
            [2, 2, 0],
            [4, 1, 0],
            [3, -1, 0],
            [2, -2, 0],
            [1, -1.5, 0],
            [-1, -1, 0],
            [-2, -2, 0],
            [-4, 0, 0],
            [-4, 1, 0],
            [-3, 1, 0],
            [-1, 1, 0],
            [2, 2, 0],
        ]

        closed_curve.set_points_smoothly(points)
        closed_curve.set_color(WHITE)
        closed_curve.set_stroke(width=4)
        closed_curve.set_fill(BLUE, opacity=0)

        self.play(Create(closed_curve), run_time=1.5)
        self.play(closed_curve.animate.set_fill(BLUE, opacity=0.5))

        # ---------------- BOUNDARY POINTS ----------------
        # These points are attached to the curve

        Point_A = always_redraw(
            lambda: Dot(
                closed_curve.point_from_proportion(0.10),
                color=RED
            )
        )

        Point_B = always_redraw(
            lambda: Dot(
                closed_curve.point_from_proportion(0.35),
                color=RED
            )
        )

        Point_C = always_redraw(
            lambda: Dot(
                closed_curve.point_from_proportion(0.72),
                color=RED
            )
        )

        # Labels are separate, so their scale remains fixed

        Point_A_label = always_redraw(
            lambda: MathTex("A")
            .scale(0.8)
            .next_to(Point_A, UP, buff=0.12)
        )

        Point_B_label = always_redraw(
            lambda: MathTex("B")
            .scale(0.8)
            .next_to(Point_B, DOWN, buff=0.12)
        )

        Point_C_label = always_redraw(
            lambda: MathTex("C")
            .scale(0.8)
            .next_to(Point_C, UP, buff=0.12)
        )

        Boundary_dots_Group = VGroup(Point_A, Point_B, Point_C)
        Boundary_labels_Group = VGroup(
            Point_A_label,
            Point_B_label,
            Point_C_label
        )

        # ---------------- INTERIOR POINTS ----------------

        Point_X = Dot([0, 0, 0], color=RED)
        Point_Y = Dot([2, 0.5, 0], color=RED)
        Point_Z = Dot([-2, 0, 0], color=RED)

        Point_X_label = always_redraw(
            lambda: MathTex("X")
            .scale(0.8)
            .next_to(Point_X, RIGHT, buff=0.12)
        )

        Point_Y_label = always_redraw(
            lambda: MathTex("Y")
            .scale(0.8)
            .next_to(Point_Y, DOWN, buff=0.12)
        )

        Point_Z_label = always_redraw(
            lambda: MathTex("Z")
            .scale(0.8)
            .next_to(Point_Z, DOWN, buff=0.12)
        )

        Interior_dots_Group = VGroup(Point_X, Point_Y, Point_Z)
        Interior_labels_Group = VGroup(
            Point_X_label,
            Point_Y_label,
            Point_Z_label
        )

        # ---------------- EXTERIOR POINTS ----------------

        Point_P = Dot([2, 2.7, 0], color=RED)
        Point_Q = Dot([2, -2.7, 0], color=RED)
        Point_R = Dot([-3, -2.7, 0], color=RED)

        Point_P_label = always_redraw(
            lambda: MathTex("P")
            .scale(0.8)
            .next_to(Point_P, UP, buff=0.12)
        )

        Point_Q_label = always_redraw(
            lambda: MathTex("Q")
            .scale(0.8)
            .next_to(Point_Q, DOWN, buff=0.12)
        )

        Point_R_label = always_redraw(
            lambda: MathTex("R")
            .scale(0.8)
            .next_to(Point_R, DOWN, buff=0.12)
        )

        Exterior_dots_Group = VGroup(Point_P, Point_Q, Point_R)
        Exterior_labels_Group = VGroup(
            Point_P_label,
            Point_Q_label,
            Point_R_label
        )

        # ---------------- ADD POINTS AND LABELS ----------------

        all_dots = VGroup(
            Boundary_dots_Group,
            Interior_dots_Group,
            Exterior_dots_Group
        )

        all_labels = VGroup(
            Boundary_labels_Group,
            Interior_labels_Group,
            Exterior_labels_Group
        )

        self.play(FadeIn(all_dots), FadeIn(all_labels))

        # ---------------- MOVE AND SCALE ----------------
        # Labels are NOT inside this group

        moving_group = VGroup(
            closed_curve,
            all_dots
        )

        self.play(
            moving_group.animate
            .shift(RIGHT * 5)
            .scale(0.6),
            run_time=1,
            rate_func=smooth
        )

        # ---------------- TEXT PART ----------------

        text_1 = MathTex(
            r"\text{There are three components of a closed figure:}"
        ).scale(0.7).to_edge(LEFT).shift(UP * 2)

        self.play(Write(text_1))

        interior_point_text = MathTex(
            r"\bullet~~\text{Interior points}",
            color=HEADING_COLOR
        ).scale(0.8).next_to(text_1, DOWN, aligned_edge=LEFT, buff=0.5).shift(RIGHT)

        boundary_point_text = MathTex(
            r"\bullet~~\text{Boundary points}",
            color=HEADING_COLOR
        ).scale(0.8).next_to(interior_point_text, DOWN, aligned_edge=LEFT, buff=0.4)

        exterior_point_text = MathTex(
            r"\bullet~~\text{Exterior points}",
            color=HEADING_COLOR
        ).scale(0.8).next_to(boundary_point_text, DOWN, aligned_edge=LEFT, buff=0.4)

        self.play(Write(interior_point_text))
        self.play(Write(boundary_point_text))
        self.play(Write(exterior_point_text))

        self.play(
            FadeOut(boundary_point_text),
            FadeOut(exterior_point_text)
        )

        int_point_1 = Text(
            "1. The area bounded inside the closed curve\n"
            "   is called interior of the curve.",
            color="#F5F5F5"
        ).scale(0.5).next_to(interior_point_text, DOWN, aligned_edge=LEFT, buff=0.4).shift(RIGHT)

        int_point_2 = Text(
            "2. The points which lie inside the interior\n"
            "   are called interior points.",
            color="#F5F5F5"
        ).scale(0.5).next_to(int_point_1, DOWN, aligned_edge=LEFT, buff=0.3)
        int_point_3 = Text(
            "3.  Here the points X, Y and Z are interior points."
        ).scale(0.5).next_to(int_point_2, DOWN, aligned_edge=LEFT, buff=0.3)
        self.play(Write(int_point_1))
        self.play(Write(int_point_2))
        self.play(Write(int_point_3))

        self.wait(0.5)
        self.play(AnimationGroup(FadeOut(interior_point_text),FadeOut(int_point_1),FadeOut(int_point_2),FadeOut(int_point_3),lag_ratio=0),run_time=0.8)
#--------------------------boundary points-----------------------------------------
        boundary_point_text.next_to(text_1, DOWN, aligned_edge=LEFT, buff=0.8).shift(RIGHT)
        self.play(Write(boundary_point_text))
        bnd_point_1 = Text(
            "1. The outline of the closed figure is called\n"  "the boundary.",
            color="#F5F5F5"
        ).scale(0.5).next_to(boundary_point_text, DOWN, aligned_edge=LEFT, buff=0.4).shift(RIGHT)

        bnd_point_2 = Text(
            "2. The points which lie on the boundary\n"
            "   are called boundary points.",
            color="#F5F5F5"
        ).scale(0.5).next_to(bnd_point_1, DOWN, aligned_edge=LEFT, buff=0.3)
        bnd_point_3 = Text(
            "3.  Here the points A, B and C are boundary points."
        ).scale(0.5).next_to(bnd_point_2, DOWN, aligned_edge=LEFT, buff=0.3)
        self.play(Write(bnd_point_1))
        self.play(Write(bnd_point_2))
        self.play(Write(bnd_point_3))

        self.wait(0.5)
        self.play(AnimationGroup(FadeOut(boundary_point_text),FadeOut(bnd_point_1),FadeOut(bnd_point_2),FadeOut(bnd_point_3),lag_ratio=0),run_time=0.8)
        #----------------------exterior points-------------------------
        exterior_point_text.next_to(text_1, DOWN, aligned_edge=LEFT, buff=0.8).shift(RIGHT)
        self.play(Write(exterior_point_text))
        ext_point_1 = Text(
            "1. The area left out by the closed curve is called\n"  "the exterior of that curve.",
            color="#F5F5F5"
        ).scale(0.5).next_to(exterior_point_text, DOWN, aligned_edge=LEFT, buff=0.4).shift(RIGHT)

        ext_point_2 = Text(
            "2. The points which lie in the exterior of curve\n"
            "   are called exterior points.",
            color="#F5F5F5"
        ).scale(0.5).next_to(bnd_point_1, DOWN, aligned_edge=LEFT, buff=0.3)
        ext_point_3 = Text(
            "3.  Here the points P, Q and R are exterior points."
        ).scale(0.5).next_to(bnd_point_2, DOWN, aligned_edge=LEFT, buff=0.3)
        self.play(Write(ext_point_1))
        self.play(Write(ext_point_2))
        self.play(Write(ext_point_3))

        self.wait(0.5)
        self.play(AnimationGroup(FadeOut(exterior_point_text),FadeOut(ext_point_1),FadeOut(ext_point_2),FadeOut(ext_point_3),lag_ratio=0),run_time=0.8)
        Note_text = MathTex(
            r"\bullet~~\text{Note:}",
            color=HEADING_COLOR
        ).scale(0.8).next_to(text_1, DOWN, aligned_edge=LEFT, buff=0.5).shift(RIGHT)

        note= Text("The interior of the curve together with it boundary\n" "is called the region of that curve.").scale(0.5).next_to(Note_text, DOWN, aligned_edge=LEFT, buff=0.4).shift(RIGHT)
        self.play(Write(Note_text))
        self.play(Write(note))
        self.wait(0.5)
        self.play(FadeOut(*self.mobjects))

class Slide_6_Polygon(Scene):
    def construct(self):
        TITLE_COLOR = WHITE
        HEADING_COLOR = YELLOW
        TEXT_COLOR = "#E6E6E6"

        #plane = NumberPlane()
        #self.add(plane)

        title = Text(
            "POLYGONS AND THEIR TYPES",
            color=TITLE_COLOR
        ).scale(0.8).to_edge(UP)

        title_box = SurroundingRectangle(title, color=YELLOW, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(Create(title_box), run_time=0.5)
        self.play(FadeOut(title_box))

        line_divider = Line(LEFT * 7, RIGHT * 7).next_to(title, DOWN)
        self.play(Create(line_divider), run_time=1)
        definition_text = MathTex(r"\text{Definition :}",color=HEADING_COLOR).to_edge(LEFT).shift(UP*2).scale(0.8)
        self.play(Write(definition_text),run_time=0.8,rate_func=smooth)
        definiton_of_polygon = MathTex(r"\text{A simple closed figure formed of three or more line segments is called a polygon.}",color=TEXT_COLOR).next_to(definition_text,DOWN).shift(RIGHT*6.5).scale(0.8)

        self.play(Write(definiton_of_polygon),run_time=1,rate_func=smooth)

        #-----------------polygon exampmple-------------------------------------
        A = [-3, -1, 0]
        B = [1, -1, 0]
        C = [3, 1, 0]
        D = [-1, 1, 0]

        # Create parallelogram
        parallelogram = Polygon(
            A, B, C, D,
            color=BLUE,
            fill_color=BLUE,
            fill_opacity=0.3,
            stroke_width=4
        )

        # Labels
        label_A = MathTex("A").next_to(A, DL)
        label_B = MathTex("B").next_to(B, DOWN)
        label_C = MathTex("C").next_to(C, UR)
        label_D = MathTex("D").next_to(D, UP)
        diagonal_AC = Line(A, C, color=YELLOW, stroke_width=3)
        diagonal_BD = Line(B, D, color=YELLOW, stroke_width=3)
        parallelogram_ABCD_group = VGroup(parallelogram,label_A,label_B,label_C,label_D,diagonal_AC,diagonal_BD).shift(DOWN)
        # Animation
        self.play(Create(parallelogram))
        self.play(
            Write(label_A),
            Write(label_B),
            Write(label_C),
            Write(label_D)
        )

        self.play(Create(diagonal_AC),Create(diagonal_BD))
        self.wait(0.5)
        note_text = MathTex(r"\bullet \text{Note:}",color=HEADING_COLOR).to_edge(LEFT).shift(DOWN*3).scale(0.8)
        note = MathTex(r"\text{From a simple figure we mean that it should not cross itself.}").next_to(note_text,RIGHT).scale(0.8).shift(LEFT)
        self.play(FadeIn(note_text))
        self.play(Write(note),run_time=1,rate_func=smooth)
        self.wait(0.5)
        fadeout_mob = [definition_text,definiton_of_polygon,note,note_text]
        self.play(*[FadeOut(mob) for mob in fadeout_mob])
        self.play(parallelogram_ABCD_group.animate.shift(RIGHT*5+UP*2.5).scale(0.7),run_time=0.7,rate_func=smooth)
        sub_title = Text(
            "Components of a Polygon ",color=HEADING_COLOR
        ).next_to(line_divider,DOWN,aligned_edge=LEFT,buff=0.7).scale(0.8).shift(LEFT*0.4)
        self.play(Write(sub_title),run_time=1,rate_func=smooth)
        sub_title_surrounding_rectangle = SurroundingRectangle(sub_title, color = ORANGE, buff = 0.3)
        self.play(Create(sub_title_surrounding_rectangle),run_time=0.7,rate_func=smooth)
        self.play(FadeOut(sub_title_surrounding_rectangle))
#----------------------COMPONENT 1 SIDES------------------------------------------------
        component_1 = MathTex(r"\bullet ~~ \text{Sides }",color=HEADING_COLOR).scale(0.9).next_to(sub_title,DOWN,aligned_edge=LEFT).shift(DOWN)
        self.play(Create(component_1),run_time=0.6,rate_func=smooth)
        sides_text = MathTex(r"\text{1.  The line segments forming a polygon are called its sides.}").next_to(component_1,DOWN,aligned_edge=LEFT).scale(0.7).shift(DOWN*0.5+LEFT*1.2)
        self.play(Write(sides_text),rate_func=smooth)
        sides_text_2 = MathTex(r"  \text{2.  ABCD is a polygon in which AB, BC, CD and DA are sides.}").next_to(sides_text,DOWN,aligned_edge=LEFT).scale(0.7).shift(LEFT*2)
        self.play(Write(sides_text_2),rate_func=smooth)
        self.wait(0.5)
        self.play(FadeOut(component_1),FadeOut(sides_text),FadeOut(sides_text_2))
#---------------------COMPONENT 2 VERTICES------------------------------------------
        component_2 = MathTex(r"\bullet ~~ \text{Vertices }",color=HEADING_COLOR).scale(0.9).next_to(sub_title,DOWN,aligned_edge=LEFT).shift(DOWN)
        self.play(Create(component_2),run_time=0.6,rate_func=smooth)
        vertex_text = MathTex(r"\text{1.  The meeting point of a pair of sides of a polygon is called its vertex.}").next_to(component_2,DOWN,aligned_edge=LEFT).scale(0.7).shift(DOWN*0.5+LEFT*1.2)
        self.play(Write(vertex_text),rate_func=smooth)
        vertex_text_2 = MathTex(r" \text{2.  ABCD is a polygon in which A, B, C and D arr the vertices of the given polygon.}").next_to(vertex_text,DOWN,aligned_edge=LEFT).scale(0.7).shift(LEFT*2.8)
        self.play(Write(vertex_text_2),rate_func=smooth)
        self.wait(0.5)
        self.play(FadeOut(component_2),FadeOut(vertex_text),FadeOut(vertex_text_2))
#--------------------component 3 Diagonals-------------------------------------
        component_3 = MathTex(r"\bullet ~~ \text{Diagonals }",color=HEADING_COLOR).scale(0.9).next_to(sub_title,DOWN,aligned_edge=LEFT).shift(DOWN)
        self.play(Create(component_3),run_time=0.6,rate_func=smooth)
        diagonal_text = MathTex(r"\text{1.  A line segment joining two non-adjacent vertices is called its diangonal.}").next_to(component_3,DOWN,aligned_edge=LEFT).scale(0.7).shift(DOWN*0.5+LEFT*1.2)
        self.play(Write(diagonal_text),rate_func=smooth)
        diagonal_text_2 = MathTex(r" \text{2.  AC and BD are the diagonals of the given polygon.}").next_to(diagonal_text,DOWN,aligned_edge=LEFT).scale(0.7).shift(LEFT*1.78)
        self.play(Write(diagonal_text_2),rate_func=smooth)
        self.wait(0.5)
        
        keep_mobject_1 = [line_divider,title]
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob not in keep_mobject_1])
        #-------------------------diffeent types of polygons-------------------
        sub_title_1 = Text(
            "Sides, Angles and Vertices of Different types of Polygons ",color=HEADING_COLOR
        ).next_to(line_divider,DOWN,buff=0.7).scale(0.8)
        self.play(Write(sub_title_1),rate_func=smooth)
        sub_title_surrounding_rectangle_1 = SurroundingRectangle(sub_title_1, color = ORANGE, buff = 0.2)
        self.play(Create(sub_title_surrounding_rectangle_1),run_time=0.7,rate_func=smooth)
        self.play(FadeOut(sub_title_surrounding_rectangle_1))

        #-----------------table of different types of polygon---------------------
        data = [
            ["Name of Polygon", "Sides", "Angle", "Vertices"],
            ["Triangle", "3", "3", "3"],
            ["Quadrilateral", "4", "4", "4"],
            ["Pentagon", "5", "5", "5"],
            ["Hexagon", "6", "6", "6"],
            ["Heptagon", "7", "7", "7"],
            ["Octagon", "8", "8", "8"],
        ]

        # Create table
        table = Table(
            data,
            include_outer_lines=True,
            line_config={"stroke_width": 2},
        ).shift(DOWN)
        for i in range(1, 5):
            table.get_entries((1, i)).set_color("#FFD700")
        # Scale table
        table.scale(0.6)

        # Animation
        self.play(Create(table))

        self.wait()
        self.play(FadeOut(*self.mobjects))

class Slide_7_Outro(Scene):
    def  construct(self):
        Outro_text = Text("Thanks for Watching").scale(2)
        self.play(Write(Outro_text))
        self.wait()
        self.play(FadeOut(Outro_text))

class Thumbhnail(Scene):
    def construct(self):
        lecture_01 = Text("Lecture - 03")

        lecture_01.to_edge(LEFT).shift(RIGHT*0.7+UP*1.2)

        self.add(lecture_01)

        Intro_to_Geo = Text("Introduction to Geometry").scale(2).set_color_by_gradient("#00C9FF", "#92FE9D", "#6A5ACD")

        self.add(Intro_to_Geo)
        Topic_1 = Text("Curves and Their types • Components of Closed Curves",font_size=40).shift(DOWN*2)
        Topic_2 = Text("Polygons and their Types",font_size=40)
        Topic = VGroup(Topic_1,Topic_2).arrange(DOWN).shift(DOWN*2).scale(0.8)
        box = SurroundingRectangle(Topic,color=YELLOW,corner_radius=0.2,buff=0.3)
        self.add(Topic)
        self.add(box)