from manim import *

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60
config.background_color = "#10131c"
config.frame_height = 8.8  # Match factorization scene framing to avoid cropping


class DivisibilityExplainer(Scene):
    def construct(self):
        # Set background color
        self.camera.background_color = "#10131c"

        # Title and introduction
        title = Text("Divisibility: Factor and Conquer!", font_size=54, weight=BOLD, color=YELLOW_A)
        title.to_edge(UP, buff=0.4)
        underline = Line(LEFT, RIGHT).scale(4.5).set_color(YELLOW_C)
        underline.next_to(title, DOWN, buff=0.12)

        intro = Paragraph(
            "Goal: Show 5^{2023} × 11 + 5^{2022} is divisible by 8.",
            "Hint: factor smartly so an 8 appears.",
            "Shared powers of 5 make life easier!",
            alignment="center",
            line_spacing=0.9,
            font_size=24,
        )
        intro.set_width(9.4)
        intro.next_to(underline, DOWN, buff=0.3)

        self.play(FadeIn(title, shift=DOWN), Create(underline))
        self.play(Write(intro))
        self.wait(1)

        # Section 1: Spot the common factor
        factor_title = Text("1. Spot the Common Factor", font_size=36, color=BLUE_B, weight=BOLD)
        factor_title.next_to(intro, DOWN, buff=0.4)

        factor_expr = MathTex(
            "5^{2023} \\cdot 11 + 5^{2022}",
            font_size=54,
            substrings_to_isolate=["5^{2023}", "11", "5^{2022}"],
        )
        factor_expr.next_to(factor_title, DOWN, buff=0.35)

        factor_steps = VGroup(
            Text("Both terms contain 5^{2022}.", font_size=26, color=BLUE_C),
            MathTex("5^{2023} = 5^{2022} \\cdot 5", font_size=40),
            MathTex("5^{2023} \\cdot 11 = 5^{2022} \\cdot 5 \\cdot 11", font_size=40),
            MathTex(
                "5^{2023} \\cdot 11 + 5^{2022}",
                "=",
                "5^{2022}",
                "\\cdot",
                "(5 \\cdot 11 + 1)",
                font_size=46,
                color=BLUE_A,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        factor_steps.next_to(factor_expr, DOWN, buff=0.3)

        factor_box = RoundedRectangle(
            corner_radius=0.2,
            width=factor_steps.width + 0.8,
            height=factor_steps.height + 0.6,
            color=BLUE_D,
        )
        factor_box.move_to(factor_steps)

        self.play(FadeIn(factor_title, shift=DOWN))
        self.play(Write(factor_expr))
        self.play(DrawBorderThenFill(factor_box))
        self.play(LaggedStart(*[Write(step) for step in factor_steps], lag_ratio=0.3))

        factor_highlight = SurroundingRectangle(VGroup(factor_steps[3][2]), color=BLUE_E, buff=0.15)
        paren_highlight = SurroundingRectangle(VGroup(factor_steps[3][4]), color=GREEN_E, buff=0.15)

        self.play(Create(factor_highlight), Create(paren_highlight))
        self.play(
            ScaleInPlace(paren_highlight, 1.2),
            ScaleInPlace(paren_highlight, 0.833),
            run_time=1,
        )
        self.play(FadeOut(factor_highlight), FadeOut(paren_highlight))

        factor_note = Text("Factor out 5^{2022}; parentheses hold the leftovers.", font_size=26, color=BLUE_C)
        factor_note.next_to(factor_steps, DOWN, buff=0.3)
        self.play(Write(factor_note))
        self.wait(0.8)

        self.play(
            FadeOut(factor_title, shift=UP),
            FadeOut(factor_expr, shift=UP),
            FadeOut(factor_steps, shift=UP),
            FadeOut(factor_box, shift=UP),
            FadeOut(factor_note, shift=UP),
        )

        # Section 2: Simplify the grouped part
        simplify_title = Text("2. Simplify Inside the Parentheses", font_size=36, color=GREEN_B, weight=BOLD)
        simplify_title.next_to(intro, DOWN, buff=0.4)

        simplify_expr = MathTex("5^{2022} \\cdot (5 \\cdot 11 + 1)", font_size=54)
        simplify_expr.next_to(simplify_title, DOWN, buff=0.35)

        simplify_steps = VGroup(
            MathTex("5 \\cdot 11 = 55", font_size=40),
            MathTex("5 \\cdot 11 + 1 = 55 + 1 = 56", font_size=40),
            MathTex("5^{2022} \\cdot (5 \\cdot 11 + 1) = 5^{2022} \\cdot 56", font_size=46, color=GREEN_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        simplify_steps.next_to(simplify_expr, DOWN, buff=0.3)

        simplify_box = RoundedRectangle(
            corner_radius=0.2,
            width=simplify_steps.width + 0.8,
            height=simplify_steps.height + 0.6,
            color=GREEN_D,
        )
        simplify_box.move_to(simplify_steps)

        self.play(FadeIn(simplify_title, shift=DOWN))
        self.play(Write(simplify_expr))
        self.play(DrawBorderThenFill(simplify_box))
        self.play(LaggedStart(*[Write(step) for step in simplify_steps], lag_ratio=0.3))

        simplify_highlight = SurroundingRectangle(VGroup(simplify_steps[2]), color=GREEN_E, buff=0.15)
        self.play(Create(simplify_highlight))
        self.play(ScaleInPlace(simplify_highlight, 1.2), ScaleInPlace(simplify_highlight, 0.833), run_time=1)
        self.play(FadeOut(simplify_highlight))
        self.wait(0.8)

        self.play(
            FadeOut(simplify_title, shift=UP),
            FadeOut(simplify_expr, shift=UP),
            FadeOut(simplify_steps, shift=UP),
            FadeOut(simplify_box, shift=UP),
        )

        # Section 3: Reveal the factor of 8
        eight_title = Text("3. Reveal the Factor of 8", font_size=36, color=MAROON_B, weight=BOLD)
        eight_title.next_to(intro, DOWN, buff=0.4)

        eight_expr = MathTex("5^{2022} \\cdot 56", font_size=54)
        eight_expr.next_to(eight_title, DOWN, buff=0.35)

        eight_steps = VGroup(
            MathTex("56 = 7 \\times 8", font_size=40),
            MathTex("5^{2022} \\cdot 56 = 5^{2022} \\cdot 7 \\cdot 8", font_size=40),
            MathTex("= (5^{2022} \\cdot 7) \\cdot 8", font_size=40, color=MAROON_A),
            Text("An 8 is a factor, so the whole thing is divisible by 8!", font_size=26, color=MAROON_C),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        eight_steps.next_to(eight_expr, DOWN, buff=0.3)

        eight_box = RoundedRectangle(
            corner_radius=0.2,
            width=eight_steps.width + 0.8,
            height=eight_steps.height + 0.6,
            color=MAROON_D,
        )
        eight_box.move_to(eight_steps)

        self.play(FadeIn(eight_title, shift=DOWN))
        self.play(Write(eight_expr))
        self.play(DrawBorderThenFill(eight_box))
        self.play(LaggedStart(*[Write(step) for step in eight_steps], lag_ratio=0.3))

        eight_highlight = SurroundingRectangle(VGroup(eight_steps[2]), color=MAROON_E, buff=0.15)
        self.play(Create(eight_highlight))
        self.play(ScaleInPlace(eight_highlight, 1.2), ScaleInPlace(eight_highlight, 0.833), run_time=1)
        self.play(FadeOut(eight_highlight))
        self.wait(0.8)

        self.play(
            FadeOut(eight_title, shift=UP),
            FadeOut(eight_expr, shift=UP),
            FadeOut(eight_steps, shift=UP),
            FadeOut(eight_box, shift=UP),
            FadeOut(intro, shift=LEFT),
            FadeOut(underline, shift=UP),
            FadeOut(title, shift=UP),
        )

        # Recap
        recap_panel = VGroup(
            Text("You Proved It!", font_size=44, weight=BOLD, color=YELLOW_A),
            Text("• Factor out the largest shared power (5^{2022}).", font_size=22),
            Text("• Simplify the leftovers to spot friendly numbers.", font_size=22),
            Text("• Break numbers to expose the divisor (56 = 7×8).", font_size=22),
            Text("• Once 8 shows up as a factor, divisibility is done.", font_size=22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        recap_box = RoundedRectangle(
            corner_radius=0.25,
            width=recap_panel.width + 1.0,
            height=recap_panel.height + 0.5,
            color=YELLOW_E,
        )
        recap_box.move_to(recap_panel)
        recap_group = VGroup(recap_box, recap_panel)
        recap_group.center()

        self.play(DrawBorderThenFill(recap_box))
        self.play(LaggedStart(*[FadeIn(line, shift=RIGHT) for line in recap_panel], lag_ratio=0.2))
        self.wait(1)

        outro = Text("Factor strategically—divisibility becomes simple!", font_size=32, color=GREEN_B)
        outro.to_edge(UP, buff=0.45)
        self.play(Write(outro))
        self.wait(2)
