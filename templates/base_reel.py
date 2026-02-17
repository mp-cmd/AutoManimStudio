"""
mpcmd — Base Template for Manim Instagram Reels
================================================
30-second vertical reel (1080x1920) with 5-part narrative arc.
Bloomberg Terminal aesthetic. Monospace typography.

Usage:
    manim -pqh base_reel.py FinanceReel       # Production
    manim -pql base_reel.py FinanceReel        # Preview (fast)
    manim -qk  base_reel.py FinanceReel        # 4K

Author: @mpcmd
"""

from manim import *

# ============================================================
# CONFIGURATION
# ============================================================
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 30
config.background_color = "#0a0f1a"
config.frame_height = 16.0
config.frame_width = 9.0


class FinanceReel(Scene):
    def construct(self):
        # ============================================================
        # CONSTANTS
        # ============================================================

        # Colors
        DEEP_NAVY = "#0a0f1a"
        ACCENT_GOLD = "#c9a962"
        CORP_BLUE = "#1a2744"
        SHARP_WHITE = "#ffffff"
        COOL_GRAY = "#6b7a8f"
        LIGHT_GRAY = "#9aa5b4"
        LOSS_RED = "#c41230"
        GAIN_GREEN = "#00875a"
        GRID_LINE = "#1e2d47"

        # Typography (monospace only)
        FONT = "SF Mono"

        # Safe Zone Boundaries
        SAFE_TOP = 5.5
        SAFE_BOTTOM = -4.5
        SAFE_LEFT = -4.0
        SAFE_RIGHT = 3.2

        # Center of safe zone (NOT center of frame)
        CENTER_X = -0.4
        CENTER_Y = 0.5

        # Key Y positions
        TITLE_Y = 4.5
        CONTENT_TOP_Y = 3.0
        CONTENT_CENTER_Y = 0.5
        CONTENT_BOTTOM_Y = -2.5
        SOURCE_Y = -3.8
        DISCLAIMER_Y = -4.2

        # ============================================================
        # HELPER FUNCTIONS
        # ============================================================

        def create_disclaimer():
            """Mandatory disclaimer — present in every part."""
            return Text(
                "Solely for Entertainment Purposes. Not Financial Advice.",
                font=FONT, font_size=11, color=COOL_GRAY
            ).move_to([CENTER_X, DISCLAIMER_Y, 0])

        def create_part_label(text):
            """Part label (THE HOOK, THE TWIST, etc.)."""
            return Text(
                text, font=FONT, font_size=14, color=ACCENT_GOLD, weight=BOLD
            ).move_to([CENTER_X, TITLE_Y, 0])

        def create_source(source_text):
            """Source citation."""
            return Text(
                f"Source: {source_text}",
                font=FONT, font_size=10, color=COOL_GRAY
            ).move_to([CENTER_X, SOURCE_Y, 0])

        # ============================================================
        # PART 1: THE HOOK (0–6 seconds)
        # Purpose: Surprising statement that demands explanation
        # ============================================================

        disclaimer1 = create_disclaimer()
        part1_label = create_part_label("THE HOOK")

        hook_question = Text(
            "YOUR HOOK QUESTION HERE?",
            font=FONT, font_size=28, color=SHARP_WHITE, weight=BOLD
        ).move_to([CENTER_X, CONTENT_TOP_Y, 0])

        hook_stat = Text(
            "$XX,XXX",
            font=FONT, font_size=56, color=ACCENT_GOLD, weight=BOLD
        ).move_to([CENTER_X, CONTENT_CENTER_Y, 0])

        hook_context = Text(
            "Brief context that raises a question",
            font=FONT, font_size=18, color=COOL_GRAY
        ).move_to([CENTER_X, CONTENT_CENTER_Y - 1.2, 0])

        self.play(FadeIn(disclaimer1), run_time=0.3)
        self.play(FadeIn(part1_label), run_time=0.4)
        self.play(FadeIn(hook_question, shift=DOWN * 0.3), run_time=0.6)
        self.play(FadeIn(hook_stat, scale=0.8), run_time=0.8)
        self.play(FadeIn(hook_context), run_time=0.4)
        self.wait(2.5)

        part1 = VGroup(disclaimer1, part1_label, hook_question, hook_stat, hook_context)
        self.play(FadeOut(part1), run_time=0.4)

        # ============================================================
        # PART 2: THE TWIST (6–12 seconds)
        # Purpose: Explain WHY the hook is true (the mechanism)
        # ============================================================

        disclaimer2 = create_disclaimer()
        part2_label = create_part_label("THE TWIST")

        twist_title = Text(
            "Here's Why",
            font=FONT, font_size=24, color=SHARP_WHITE, weight=BOLD
        ).move_to([CENTER_X, CONTENT_TOP_Y, 0])

        mechanisms = [
            ("→", "First part of the mechanism"),
            ("→", "Second part of the mechanism"),
            ("→", "This sets up the proof..."),
        ]

        explanation_points = VGroup()
        for i, (arrow, text) in enumerate(mechanisms):
            y_pos = CONTENT_CENTER_Y + 1 - i * 1.0
            arrow_text = Text(arrow, font=FONT, font_size=20, color=ACCENT_GOLD)
            arrow_text.move_to([CENTER_X - 2.5, y_pos, 0])
            point_text = Text(text, font=FONT, font_size=16, color=LIGHT_GRAY)
            point_text.next_to(arrow_text, RIGHT, buff=0.3)
            explanation_points.add(VGroup(arrow_text, point_text))

        self.play(FadeIn(disclaimer2), run_time=0.3)
        self.play(FadeIn(part2_label), run_time=0.4)
        self.play(FadeIn(twist_title), run_time=0.5)
        for point in explanation_points:
            self.play(FadeIn(point, shift=RIGHT * 0.3), run_time=0.5)
        self.wait(1.5)

        part2 = VGroup(disclaimer2, part2_label, twist_title, explanation_points)
        self.play(FadeOut(part2), run_time=0.4)

        # ============================================================
        # PART 3: THE PROOF (12–18 seconds)
        # Purpose: Irrefutable data that proves the twist
        # ============================================================

        disclaimer3 = create_disclaimer()
        part3_label = create_part_label("THE PROOF")

        proof_title = Text(
            "The Numbers Don't Lie",
            font=FONT, font_size=24, color=SHARP_WHITE, weight=BOLD
        ).move_to([CENTER_X, CONTENT_TOP_Y, 0])

        proof_stat = Text(
            "XX%",
            font=FONT, font_size=52, color=ACCENT_GOLD, weight=BOLD
        ).move_to([CENTER_X, CONTENT_CENTER_Y, 0])

        proof_box = RoundedRectangle(
            width=5.5, height=2.5, corner_radius=0.1,
            stroke_color=ACCENT_GOLD, stroke_width=2, fill_opacity=0
        ).move_to([CENTER_X, CONTENT_CENTER_Y - 0.3, 0])

        proof_context = Text(
            "Over X years, adjusted for Y",
            font=FONT, font_size=16, color=LIGHT_GRAY
        ).move_to([CENTER_X, CONTENT_CENTER_Y - 1.5, 0])

        source3 = create_source("FRED API | CPI Data 2000-2024")

        self.play(FadeIn(disclaimer3), run_time=0.3)
        self.play(FadeIn(part3_label), run_time=0.4)
        self.play(FadeIn(proof_title), run_time=0.5)
        self.play(FadeIn(proof_stat, scale=0.8), Create(proof_box), run_time=0.8)
        self.play(FadeIn(proof_context), run_time=0.4)
        self.play(FadeIn(source3), run_time=0.3)
        self.wait(2.0)

        part3 = VGroup(disclaimer3, part3_label, proof_title, proof_stat, proof_box, proof_context, source3)
        self.play(FadeOut(part3), run_time=0.4)

        # ============================================================
        # PART 4: THE INSIGHT (18–26 seconds)
        # Purpose: 3 LAYERED implications (direct → hidden → broader)
        # ============================================================

        disclaimer4 = create_disclaimer()
        part4_label = create_part_label("THE INSIGHT")

        divider = Line(
            start=[CENTER_X - 2, TITLE_Y - 0.4, 0],
            end=[CENTER_X + 2, TITLE_Y - 0.4, 0],
            color=ACCENT_GOLD, stroke_width=1
        )

        insights = [
            ("1", "Direct implication from the data", ACCENT_GOLD),
            ("2", "Hidden implication most people miss", ACCENT_GOLD),
            ("3", "Broader pattern / mic-drop moment", ACCENT_GOLD),
        ]

        insight_cards = VGroup()
        card_start_y = CONTENT_TOP_Y - 0.3

        for i, (num, text, color) in enumerate(insights):
            y_pos = card_start_y - i * 1.8

            card_bg = RoundedRectangle(
                width=6.5, height=1.4, corner_radius=0.1,
                fill_color=CORP_BLUE, fill_opacity=0.5,
                stroke_color=color, stroke_width=1, stroke_opacity=0.6
            ).move_to([CENTER_X, y_pos, 0])

            num_circle = Circle(
                radius=0.35, fill_color=color, fill_opacity=0.2,
                stroke_color=color, stroke_width=1
            ).move_to([CENTER_X - 2.5, y_pos, 0])

            num_text = Text(num, font=FONT, font_size=20, color=color, weight=BOLD)
            num_text.move_to(num_circle.get_center())

            insight_text = Text(text, font=FONT, font_size=14, color=SHARP_WHITE)
            insight_text.next_to(num_circle, RIGHT, buff=0.4)

            insight_cards.add(VGroup(card_bg, num_circle, num_text, insight_text))

        self.play(FadeIn(disclaimer4), run_time=0.3)
        self.play(FadeIn(part4_label), Create(divider), run_time=0.4)
        for card in insight_cards:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.6)
            self.wait(0.4)
        self.wait(1.5)

        part4 = VGroup(disclaimer4, part4_label, divider, insight_cards)
        self.play(FadeOut(part4), run_time=0.4)

        # ============================================================
        # PART 5: OUTRO (26–30 seconds)
        # Purpose: Brand + CTA
        # ============================================================

        disclaimer5 = create_disclaimer()

        logo_prompt = Text(">", font=FONT, font_size=64, color=GAIN_GREEN, weight=BOLD)
        logo_text = Text("mpcmd", font=FONT, font_size=64, color=SHARP_WHITE, weight=BOLD)
        logo_cursor = Rectangle(
            width=0.15, height=1.0,
            fill_color=GAIN_GREEN, fill_opacity=1, stroke_width=0
        )

        logo = VGroup(logo_prompt, logo_text, logo_cursor).arrange(RIGHT, buff=0.08)
        logo.move_to([CENTER_X, CONTENT_CENTER_Y + 0.5, 0])

        tagline = Text(
            "Daily reels about interesting finance facts",
            font=FONT, font_size=16, color=COOL_GRAY
        ).move_to([CENTER_X, CONTENT_CENTER_Y - 1.0, 0])

        cta = Text(
            "@mpcmd",
            font=FONT, font_size=18, color=ACCENT_GOLD, weight=BOLD
        ).move_to([CENTER_X, CONTENT_CENTER_Y - 2.0, 0])

        self.play(FadeIn(disclaimer5), run_time=0.3)
        self.play(FadeIn(logo, scale=0.8), run_time=0.7)
        self.play(FadeIn(tagline), run_time=0.4)
        self.play(FadeIn(cta), run_time=0.4)
        self.wait(2.0)

        final = VGroup(disclaimer5, logo, tagline, cta)
        self.play(FadeOut(final), run_time=0.5)
