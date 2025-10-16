from manim import *

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60
config.background_color = "#10131c"
config.frame_height = 8.8  # Add a bit more vertical room to avoid bottom cropping


class FactorizationExplainer(Scene):
    def construct(self):
        # Set background color
        self.camera.background_color = "#10131c"

        # Title and introduction
        title = Text("Factorization: Super Easy!", font_size=54, weight=BOLD, color=YELLOW_A)
        title.to_edge(UP, buff=0.4)
        underline = Line(LEFT, RIGHT).scale(4.5).set_color(YELLOW_C)
        underline.next_to(title, DOWN, buff=0.12)

        intro = Paragraph(
            "Find what's the same in each part.",
            "Pull it out and put the rest in ( ).",
            "This makes math easier to solve!",
            alignment="center",
            line_spacing=0.9,
            font_size=24,
        )
        intro.set_width(9.4)
        intro.next_to(underline, DOWN, buff=0.3)

        self.play(FadeIn(title, shift=DOWN), Create(underline))
        self.play(Write(intro))
        self.wait(1)

        # Section 1: Numbers example (6 + 9)
        numbers_title = Text("1. Numbers: Find the Same", font_size=36, color=BLUE_B, weight=BOLD)
        numbers_title.next_to(intro, DOWN, buff=0.4)

        numbers_expr = MathTex("6 + 9", font_size=54)
        numbers_expr.next_to(numbers_title, DOWN, buff=0.35)

        numbers_steps = VGroup(
            Text("Both 6 and 9 share a 3!", font_size=26, color=BLUE_C),
            MathTex("6 = 3 \\times 2", font_size=40),
            MathTex("9 = 3 \\times 3", font_size=40),
            MathTex("6 + 9 = ", "3", "\\times", "(2 + 3)", font_size=46, color=BLUE_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        numbers_steps.next_to(numbers_expr, DOWN, buff=0.3)

        numbers_box = RoundedRectangle(
            corner_radius=0.2,
            width=numbers_steps.width + 0.8,
            height=numbers_steps.height + 0.6,
            color=BLUE_D,
        )
        numbers_box.move_to(numbers_steps)

        self.play(FadeIn(numbers_title, shift=DOWN))
        self.play(Write(numbers_expr))
        self.play(DrawBorderThenFill(numbers_box))
        self.play(LaggedStart(*[Write(step) for step in numbers_steps], lag_ratio=0.3))

        # Highlight common factor and parentheses
        factor_group = VGroup(numbers_steps[3][1])  # The '3'
        paren_group = VGroup(numbers_steps[3][3])  # The '(2 + 3)'
        highlight_factor = SurroundingRectangle(factor_group, color=BLUE_E, buff=0.15)
        highlight_paren = SurroundingRectangle(paren_group, color=GREEN_E, buff=0.15)

        self.play(Create(highlight_factor), Create(highlight_paren))
        self.play(ScaleInPlace(highlight_paren, 1.2), ScaleInPlace(highlight_paren, 0.833), run_time=1)
        self.play(FadeOut(highlight_factor), FadeOut(highlight_paren))

        paren_explain = Text("Parentheses hold the rest together!", font_size=26, color=BLUE_C)
        paren_explain.next_to(numbers_steps, DOWN, buff=0.3)
        self.play(Write(paren_explain))
        self.wait(0.8)

        self.play(
            FadeOut(numbers_title, shift=UP),
            FadeOut(numbers_expr, shift=UP),
            FadeOut(numbers_box, shift=UP),
            FadeOut(numbers_steps, shift=UP),
            FadeOut(paren_explain, shift=UP),
        )

        # Section 2: Variables example (3x + 3y)
        algebra_title = Text("2. Letters: Same Trick", font_size=36, color=GREEN_B, weight=BOLD)
        algebra_title.next_to(intro, DOWN, buff=0.4)

        algebra_expr = MathTex(
            "3x + 3y",
            font_size=54,
            substrings_to_isolate=["3x", "3y"],
        )
        algebra_expr.next_to(algebra_title, DOWN, buff=0.4)

        algebra_steps = VGroup(
            Text("Both parts share a 3!", font_size=26, color=GREEN_C),
            MathTex("3x = 3 \\times x", font_size=40),
            MathTex("3y = 3 \\times y", font_size=40),
            MathTex("3x + 3y = ", "3", "\\times", "(x + y)", font_size=46, color=GREEN_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        algebra_steps.next_to(algebra_expr, DOWN, buff=0.3)

        algebra_box = RoundedRectangle(
            corner_radius=0.2,
            width=algebra_steps.width + 0.8,
            height=algebra_steps.height + 0.6,
            color=GREEN_D,
        )
        algebra_box.move_to(algebra_steps)

        self.play(FadeIn(algebra_title, shift=DOWN))
        self.play(Write(algebra_expr))
        self.play(DrawBorderThenFill(algebra_box))
        self.play(LaggedStart(*[Write(step) for step in algebra_steps], lag_ratio=0.3))

        # Highlight common factor and parentheses
        factor_group = VGroup(algebra_steps[3][1])  # The '3'
        paren_group = VGroup(algebra_steps[3][3])  # The '(x + y)'
        highlight_factor = SurroundingRectangle(factor_group, color=GREEN_E, buff=0.15)
        highlight_paren = SurroundingRectangle(paren_group, color=YELLOW_E, buff=0.15)

        self.play(Create(highlight_factor), Create(highlight_paren))
        self.play(ScaleInPlace(highlight_paren, 1.2), ScaleInPlace(highlight_paren, 0.833), run_time=1)
        self.play(FadeOut(highlight_factor), FadeOut(highlight_paren))

        # Verify by distributing
        verify_text = Text("Check: Multiply to get back!", font_size=26, color=GREEN_C)
        verify_text.next_to(algebra_steps, DOWN, buff=0.3)
        verify_eq = MathTex(
            "3 \\times (x + y) = 3x + 3y",
            font_size=40,
            color=GREEN_A,
        )
        verify_eq.next_to(verify_text, DOWN, buff=0.25)

        self.play(Write(verify_text))
        self.play(Write(verify_eq))
        self.wait(0.8)

        self.play(
            FadeOut(algebra_title, shift=UP),
            FadeOut(algebra_expr, shift=UP),
            FadeOut(algebra_box, shift=UP),
            FadeOut(algebra_steps, shift=UP),
            FadeOut(verify_text, shift=UP),
            FadeOut(verify_eq, shift=UP),
        )

        # Section 3: Powers example (x^2 + x)
        powers_title = Text("3. Powers: Smallest Power Out", font_size=36, color=MAROON_B, weight=BOLD)
        powers_title.next_to(intro, DOWN, buff=0.4)

        powers_expr = MathTex("x^2 + x", font_size=54)
        powers_expr.next_to(powers_title, DOWN, buff=0.35)

        powers_steps = VGroup(
            Text("Both parts share an x!", font_size=26, color=MAROON_C),
            MathTex("x^2 = x \\times x", font_size=40),
            MathTex("x = x \\times 1", font_size=40),
            MathTex("x^2 + x = ", "x", "\\times", "(x + 1)", font_size=46, color=MAROON_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        powers_steps.next_to(powers_expr, DOWN, buff=0.3)

        powers_box = RoundedRectangle(
            corner_radius=0.2,
            width=powers_steps.width + 0.8,
            height=powers_steps.height + 0.6,
            color=MAROON_D,
        )
        powers_box.move_to(powers_steps)

        self.play(FadeIn(powers_title, shift=DOWN))
        self.play(Write(powers_expr))
        self.play(DrawBorderThenFill(powers_box))
        self.play(LaggedStart(*[Write(step) for step in powers_steps], lag_ratio=0.3))

        # Highlight common factor and parentheses
        factor_group = VGroup(powers_steps[3][1])  # The 'x'
        paren_group = VGroup(powers_steps[3][3])  # The '(x + 1)'
        highlight_factor = SurroundingRectangle(factor_group, color=MAROON_E, buff=0.15)
        highlight_paren = SurroundingRectangle(paren_group, color=GREEN_E, buff=0.15)

        self.play(Create(highlight_factor), Create(highlight_paren))
        self.play(ScaleInPlace(highlight_paren, 1.2), ScaleInPlace(highlight_paren, 0.833), run_time=1)
        self.play(FadeOut(highlight_factor), FadeOut(highlight_paren))

        # Verify powers
        verify_powers = MathTex(
            "x \\times (x + 1) = x^2 + x",
            font_size=40,
            color=MAROON_A,
        )
        verify_powers.next_to(powers_steps, DOWN, buff=0.3)
        self.play(Write(verify_powers))
        self.wait(0.8)

        # Fade out all except intro
        self.play(
            FadeOut(powers_title, shift=UP),
            FadeOut(powers_expr, shift=UP),
            FadeOut(powers_box, shift=UP),
            FadeOut(powers_steps, shift=UP),
            FadeOut(verify_powers, shift=UP),
            FadeOut(intro, shift=LEFT),
            FadeOut(underline, shift=UP),
            FadeOut(title, shift=UP),
        )

        # Recap
        recap_panel = VGroup(
            Text("You Got This!", font_size=44, weight=BOLD, color=YELLOW_A),
            Text("• Look for what's the same.", font_size=22),
            Text("• Pull it out, rest in ( ).", font_size=22),
            Text("• Multiply back to check.", font_size=22),
            Text("• Parentheses are your friend!", font_size=22),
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

        outro = Text("Practice to ace your exam!", font_size=32, color=GREEN_B)
        outro.to_edge(UP, buff=0.45)
        self.play(Write(outro))
        self.wait(2)
