"""
Regenerate Ryan Gonzaga's resume PDF with updated Inkitt copy.
Two-column layout matching the original design.
"""
from fpdf import FPDF
from fpdf.enums import XPos, YPos

PAGE_W, PAGE_H = 210, 297  # A4
LEFT_COL = 60   # sidebar width
MAIN_COL = 150  # main content width
MARGIN = 10

NAVY   = (13, 10, 31)   # #0D0A1F
BLUE   = (12, 16, 227)  # #0C10E3
PINK   = (255, 182, 193)
WHITE  = (255, 255, 255)
LGRAY  = (200, 200, 210)
MGRAY  = (150, 150, 165)


SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


class Resume(FPDF):
    def header(self):
        pass

    def footer(self):
        pass

    def _add_unicode_fonts(self):
        self.add_font("Sans", "", SANS_R)
        self.add_font("Sans", "B", SANS_B)
        self.add_font("Sans", "I", SANS_I)

    def set_col(self, col: int):
        self._col = col
        x = MARGIN if col == 0 else MARGIN + LEFT_COL + 5
        self.set_x(x)

    def sidebar_section(self, title: str):
        self.set_x(MARGIN)
        self.set_font("Sans", "B", 7)
        self.set_text_color(*BLUE)
        self.set_draw_color(*BLUE)
        self.cell(LEFT_COL - 5, 4, title.upper(), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_draw_color(*BLUE)
        self.line(MARGIN, self.get_y(), MARGIN + LEFT_COL - 5, self.get_y())
        self.ln(2)
        self.set_text_color(*WHITE)

    def sidebar_body(self, text: str, size=7.5):
        self.set_x(MARGIN)
        self.set_font("Sans", "", size)
        self.set_text_color(*LGRAY)
        self.multi_cell(LEFT_COL - 5, 4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def sidebar_bold(self, text: str):
        self.set_x(MARGIN)
        self.set_font("Sans", "B", 7.5)
        self.set_text_color(*WHITE)
        self.cell(LEFT_COL - 5, 4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def main_section(self, title: str):
        x0 = MARGIN + LEFT_COL + 5
        self.set_x(x0)
        self.set_font("Sans", "B", 8)
        self.set_text_color(*BLUE)
        self.cell(MAIN_COL - 5, 4, title.upper(), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_x(x0)
        self.set_draw_color(*BLUE)
        self.line(x0, self.get_y(), x0 + MAIN_COL - 5, self.get_y())
        self.ln(2)

    def main_job_header(self, role, company, period):
        x0 = MARGIN + LEFT_COL + 5
        self.set_x(x0)
        self.set_font("Sans", "B", 9)
        self.set_text_color(*WHITE)
        self.cell(MAIN_COL - 5, 5, role, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_x(x0)
        self.set_font("Sans", "B", 8)
        self.set_text_color(*PINK)
        self.cell(MAIN_COL - 5, 4, company, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_x(x0)
        self.set_font("Sans", "", 7.5)
        self.set_text_color(*MGRAY)
        self.cell(MAIN_COL - 5, 4, period, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def main_bullet(self, label: str, body: str):
        x0 = MARGIN + LEFT_COL + 5
        self.set_x(x0)
        self.set_font("Sans", "B", 7.5)
        self.set_text_color(*WHITE)
        label_w = self.get_string_width(label + ": ") + 1
        self.cell(label_w, 4, label + ": ")
        self.set_font("Sans", "", 7.5)
        self.set_text_color(*LGRAY)
        self.multi_cell(MAIN_COL - 5 - label_w, 4, body, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def main_body(self, text: str):
        x0 = MARGIN + LEFT_COL + 5
        self.set_x(x0)
        self.set_font("Sans", "", 7.5)
        self.set_text_color(*LGRAY)
        self.multi_cell(MAIN_COL - 5, 4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)


def build():
    pdf = Resume()
    pdf._add_unicode_fonts()
    pdf.set_margins(MARGIN, MARGIN, MARGIN)
    pdf.set_auto_page_break(False)
    pdf.add_page()

    # ── Background ──────────────────────────────────────────────
    pdf.set_fill_color(*NAVY)
    pdf.rect(0, 0, PAGE_W, PAGE_H, style="F")

    # Sidebar background (slightly lighter)
    pdf.set_fill_color(20, 17, 45)
    pdf.rect(0, 0, MARGIN + LEFT_COL, PAGE_H, style="F")

    # ── Header ──────────────────────────────────────────────────
    pdf.set_xy(MARGIN, MARGIN)
    pdf.set_font("Sans", "B", 22)
    pdf.set_text_color(*WHITE)
    pdf.cell(0, 10, "RYAN GONZAGA", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_x(MARGIN)
    pdf.set_font("Sans", "", 9)
    pdf.set_text_color(*PINK)
    pdf.cell(0, 5, "AI CREATIVE STRATEGIST  •  GROWTH MARKETER", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)
    # Divider
    pdf.set_draw_color(*BLUE)
    pdf.set_line_width(0.5)
    pdf.line(MARGIN, pdf.get_y(), PAGE_W - MARGIN, pdf.get_y())
    header_bottom = pdf.get_y() + 4

    # ── Sidebar content ─────────────────────────────────────────
    pdf.set_xy(MARGIN, header_bottom)

    pdf.sidebar_section("Contact")
    pdf.sidebar_body("+1 626-644-1606\nryan14gonzaga@gmail.com\nlinkedin.com/in/victor-ryan-gonzaga\nryangonzaga.github.io/portfolio")

    pdf.sidebar_section("Education")
    pdf.sidebar_bold("Bachelor's, Marketing")
    pdf.sidebar_body("University of San Francisco\n2018 – 2022")

    pdf.sidebar_section("Skills")
    skills = [
        "Creative Strategy & Briefing",
        "Paid Social / Performance Creative",
        "Organic Social Marketing",
        "Ad Data Analysis (ROAS, CTR, CPM)",
        "Hook Testing & Iteration",
        "Generative AI & Agentic Workflows",
        "AI Prompt Engineering",
        "Short-form Video Editing & Storytelling",
        "Motion Graphics & Color Grading",
        "Premiere Pro, After Effects,",
        "DaVinci Resolve, CapCut",
    ]
    for s in skills:
        pdf.set_x(MARGIN)
        pdf.set_font("Sans", "", 7.5)
        pdf.set_text_color(*LGRAY)
        pdf.cell(LEFT_COL - 5, 4, s, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)

    # ── Main content ─────────────────────────────────────────────
    main_x = MARGIN + LEFT_COL + 5
    pdf.set_xy(main_x, header_bottom)

    pdf.main_section("About Me")
    pdf.main_body(
        "An AI Creative Strategist and growth marketer with a creator-first background and a deep "
        "understanding of what makes audiences stop scrolling. Expert at leveraging AI tools to generate "
        "cost-effective social videos that go viral. Most recently co-created the video marketing brand for "
        "Inkitt's Ironblood - a revolutionary AI startup in the streaming space - running both "
        "organic social and performance marketing simultaneously. Platform-native across TikTok, Reels, "
        "and Shorts, thinks in hooks, teases the payoff instantly, and restructures narratives for "
        "retention. Based in San Francisco. Autonomous, data-driven, and always looking to learn and evolve."
    )
    pdf.ln(2)

    pdf.main_section("Work Experience")

    # Inkitt
    pdf.main_job_header("Creative Strategist", "Inkitt - Ironblood", "Aug 2026 – Dec 2026")
    pdf.main_bullet("Brand Launch",
        "Co-created the video marketing brand for a revolutionary AI startup in the streaming space.")
    pdf.main_bullet("CPM Reduction",
        "Built creatives that significantly reduced ad spend CPM, driving measurable improvements in D0 ROAS and paid subscriber conversion.")
    pdf.main_bullet("Volume (Solo)",
        "Ran both organic social and performance marketing simultaneously: produced 30–40 ad creatives per week (while briefing and managing a team of 2-3 designers), plus daily organic posts (1 Reel/TikTok + 1 story), the majority self-produced using AI.")
    pdf.main_bullet("AI Production Pipeline",
        "Automated the creative briefing pipeline with internal AI agents and AI video generation tools to produce and iterate creative at scale.")
    pdf.main_bullet("Hook & Concept Testing",
        "Ran AI-generated hooks, webcam reactions, episode POVs, and origin-story scripts against the data-confirmed top segment (US males 25–32, gaming/nerd culture).")
    pdf.main_bullet("Cross-Functional",
        "Partnered with UA managers and fellow strategists, tracked microdrama competitors daily.")
    pdf.ln(3)

    # Modern Gents
    pdf.main_job_header("Video Editor", "Modern Gents (400K+ Followers)", "Sep 2024 – Mar 2026")
    pdf.main_bullet("Video Editing",
        "Edited scroll-stopping, high-converting ads (UGC/influencer, founder-led, product, storytelling, AI) for paid, organic, and web.")
    pdf.main_bullet("Top-of-Funnel Growth",
        "Drove brand awareness targeting women mid-20s to 60s, complementing established bottom-of-funnel performance.")
    pdf.main_bullet("Creative Strategy",
        "Applied trend research, motion graphics, A/B testing, and rapid iteration to improve ROAS alongside creators and media buyers.")
    pdf.main_bullet("Generative AI",
        "Produced AI creative using Higgsfield, Sora, Veo, Kling, Midjourney, ChatGPT, ElevenLabs, Suno.")
    pdf.ln(3)

    # Ordient
    pdf.main_job_header("Livestream Producer • Emcee • DJ", "Ordient Entertainment", "May 2026 – Aug 2026")
    pdf.main_body("Hosted and produced in-studio TikTok live streams for a West Hollywood dance group; consulted on branding and marketing.")
    pdf.ln(2)

    # NSB
    pdf.main_job_header("Social Media Manager & Producer", "NorthStarBoys (55M+ Followers)", "May 2024 – Jul 2024")
    pdf.main_bullet("Viral Content",
        "Created content with 16.6M, 3.9M, and 1.1M views, supporting audience growth and helping sell out 4 venues.")
    pdf.main_bullet("Tour Production",
        "Produced and edited short- and long-form content on the 2024 CYDIA North America Tour with fast-turnaround delivery.")
    pdf.main_bullet("Strategy",
        "Applied K-pop industry tactics to amplify content within an established fanbase.")
    pdf.ln(3)

    # RG14
    pdf.main_job_header("Gaming/Esports Content Creator & Streamer",
                         "RG14 - TikTok: 9.7K Followers • 1.1M+ Likes", "Nov 2020 – Jun 2024")
    pdf.main_body(
        "Built a following from scratch creating viral short-form Valorant content during COVID. "
        "Developed skills in hook writing, storytelling, editing, and audience growth that now underpin all creative strategy work."
    )

    pdf.output("/home/user/portfolio/my-portfolio/public/resume.pdf")
    print("Resume PDF generated successfully.")


if __name__ == "__main__":
    build()
