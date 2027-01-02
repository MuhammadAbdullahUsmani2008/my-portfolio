"""Builds the Dark Navy portfolio CV: public/Muhammad_Abdullah_Usmani_Resume.pdf

Content must match the white application CV (Muhammad_Abdullah_Usmani_Updated_CV.pdf).
Only the design differs. Colours and fonts match the portfolio's original Dark Navy CV.

Run from the project root:  python cv/build_portfolio_cv.py
"""

from pathlib import Path

from reportlab.lib.colors import Color
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

OUT = Path(__file__).resolve().parent.parent / "public" / "Muhammad_Abdullah_Usmani_Resume.pdf"

# ---------------------------------------------------------------- content
NAME = "Muhammad Abdullah Usmani"
TITLE = "Junior Web Developer | IT & Digital Professional"
PHONE = "0304-7469315"
EMAIL = "muhamadabdullahusmani@gmail.com"
PORTFOLIO = "https://muhammadabdullahusmani.com/"
GITHUB = "https://github.com/MuhammadAbdullahUsmani2008"
LINKEDIN = "https://linkedin.com/in/muhammad-abdullah-a31b16331/"

PROFILE = (
    "Early-career web developer with practical experience in website development, AI-assisted coding, "
    "testing, debugging, and digital content support. Contributed to live web projects and company social "
    "media activities. Interested in junior web development and IT/digital opportunities."
)

EXPERIENCE = [
    {
        "heading": "Wise Technologies - Web Developer Intern",
        "meta": "17 September 2026 - 17 December 2026",
        "link": None,
        "bullets": [
            "Worked on website development using custom coding and AI-assisted (vibe-coding) workflows.",
            "Contributed to website implementation, debugging, and improvement tasks.",
            "Supported the management of company social media pages.",
        ],
    },
    {
        "heading": "ChatGrain - Project Testing &amp; Debugging (Ongoing)",
        "meta": "chatgrain.com",
        "link": "https://chatgrain.com/",
        "bullets": [
            "Currently testing and debugging an AI-agent platform, identifying functional issues and verifying "
            "fixes. The platform was initially developed by another team member.",
        ],
    },
]

SKILLS = [
    ("Web Development", "HTML, CSS, JavaScript, React, Next.js"),
    ("Backend &amp; Database", "Python, FastAPI, MongoDB, PyMongo"),
    ("Tools &amp; Deployment", "Git, GitHub, Cloudflare, Vercel, Netlify"),
    ("CMS &amp; Digital", "WordPress, WooCommerce, Social Media Management, Video Editing"),
]

PROJECTS = [
    ("Muslim Medical Mission", "mmm.org.pk", "https://mmm.org.pk/"),
    ("Gionee", "gionee.pk", "https://gionee.pk/"),
    ("Hafiz Nuts", "hafiznuts.com", "https://hafiznuts.com/"),
]

EDUCATION = [
    "<b>Intermediate in Computer Science (ICS)</b> - 81%",
    "Army College | Federal Board | 2026",
    "<b>Additional Qualification:</b> Hafiz-e-Quran",
]

# ---------------------------------------------------------------- design
def rgb(r, g, b):
    return Color(r / 255, g / 255, b / 255)


NAVY = rgb(7, 21, 47)          # page background
STRIPE = rgb(10, 29, 58)       # right edge stripe
CARD = rgb(11, 32, 66)         # project cards
CARD_LINE = rgb(23, 60, 103)   # card border, footer rule
DIVIDER = rgb(36, 71, 110)     # column divider
CYAN = rgb(22, 217, 245)       # accent
TEXT = rgb(220, 233, 247)      # body text
MUTED = rgb(175, 195, 218)     # secondary text
BRIGHT = rgb(234, 244, 255)    # header contact text
WHITE = rgb(255, 255, 255)

W, H = A4
MARGIN = 36.85
LEFT_X, LEFT_W = 42.85, 250
RIGHT_X = 318
RIGHT_W = W - MARGIN - 20 - RIGHT_X  # stays clear of the right stripe

body = ParagraphStyle("body", fontName="Helvetica", fontSize=9.2, leading=13.4, textColor=TEXT, alignment=TA_LEFT)
muted = ParagraphStyle("muted", parent=body, textColor=MUTED, fontSize=8.6, leading=12)
strong = ParagraphStyle("strong", parent=body, fontName="Helvetica-Bold", textColor=WHITE, fontSize=9.8, leading=13)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=10, bulletIndent=0, bulletColor=CYAN)
heading = ParagraphStyle("heading", fontName="Helvetica-Bold", fontSize=10.6, leading=13, textColor=CYAN)
contact = ParagraphStyle("contact", parent=body, fontSize=8, leading=11.2, textColor=BRIGHT)


def link(url, text, color="#16D9F5"):
    return f'<a href="{url}" color="{color}">{text}</a>'


class Column:
    """Draws flowing paragraphs top to bottom inside one column."""

    def __init__(self, c, x, width, top):
        self.c, self.x, self.w, self.y = c, x, width, top

    def para(self, text, style, space_after=0, bullet=None):
        p = Paragraph(text, style, bulletText=bullet)
        _, h = p.wrapOn(self.c, self.w, H)
        self.y -= h
        p.drawOn(self.c, self.x, self.y)
        self.y -= space_after

    def heading(self, text):
        self.y -= 6
        self.para(text, heading, space_after=8)

    def gap(self, pts):
        self.y -= pts


def build():
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle(f"{NAME} - CV")
    c.setAuthor(NAME)
    c.setSubject(TITLE)
    c.setKeywords("Web Developer, HTML, CSS, JavaScript, React, Next.js, Python, FastAPI, MongoDB, WordPress")
    c.setCreator("cv/build_portfolio_cv.py")

    # Background, top accent bar, right stripe
    c.setFillColor(NAVY)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(CYAN)
    c.rect(0, H - 6.24, W, 6.24, stroke=0, fill=1)
    c.setFillColor(STRIPE)
    c.rect(W - 14.17, 0, 14.17, H, stroke=0, fill=1)

    # Header
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(MARGIN, H - 60, NAME.upper())
    c.setFillColor(CYAN)
    c.setFont("Helvetica-Bold", 11.5)
    c.drawString(MARGIN, H - 78, TITLE.upper())

    head = Column(c, MARGIN, W - 2 * MARGIN - 14, H - 86)
    sep = ' <font color="#5F7FA6">·</font> '
    head.para(
        f"<b>Phone:</b> {PHONE}{sep}<b>Email:</b> {link('mailto:' + EMAIL, EMAIL, '#EAF4FF')}"
        f"{sep}<b>Portfolio:</b> {link(PORTFOLIO, PORTFOLIO, '#EAF4FF')}",
        contact,
    )
    head.para(
        f"<b>GitHub:</b> {link(GITHUB, GITHUB, '#EAF4FF')}{sep}<b>LinkedIn:</b> {link(LINKEDIN, LINKEDIN, '#EAF4FF')}",
        contact,
    )

    top = head.y - 24
    c.setStrokeColor(CARD_LINE)
    c.setLineWidth(0.6)
    c.line(MARGIN, head.y - 12, W - MARGIN - 14, head.y - 12)

    # Left column
    left = Column(c, LEFT_X, LEFT_W, top)
    left.heading("PROFESSIONAL PROFILE")
    left.para(PROFILE, body, space_after=14)

    left.heading("PROFESSIONAL EXPERIENCE")
    for job in EXPERIENCE:
        left.para(job["heading"], strong, space_after=2)
        meta = link(job["link"], job["meta"], "#AFC3DA") if job["link"] else job["meta"]
        left.para(meta, muted, space_after=6)
        for b in job["bullets"]:
            left.para(b, bullet, space_after=3, bullet="•")
        left.gap(10)

    left.heading("EDUCATION &amp; ADDITIONAL QUALIFICATION")
    left.para(EDUCATION[0], body, space_after=2)
    left.para(EDUCATION[1], muted, space_after=6)
    left.para(EDUCATION[2], body)

    # Right column
    right = Column(c, RIGHT_X, RIGHT_W, top)
    right.heading("TECHNICAL &amp; DIGITAL SKILLS")
    for label, items in SKILLS:
        right.para(f"<b>{label}:</b> {items}", body, space_after=7)
    right.gap(10)

    right.heading("SELECTED PROJECTS")
    right.gap(1)
    for i, (name, host, url) in enumerate(PROJECTS, 1):
        card_h = 42
        y = right.y - card_h
        c.setFillColor(CARD)
        c.setStrokeColor(CARD_LINE)
        c.setLineWidth(0.6)
        c.rect(RIGHT_X, y, RIGHT_W, card_h, stroke=1, fill=1)
        inner = Column(c, RIGHT_X + 11, RIGHT_W - 22, right.y - 9)
        inner.para(f"{i:02d} · {name}", strong, space_after=2)
        inner.para(link(url, host), muted)
        right.y = y - 10

    # Column divider spans the taller column
    bottom = min(left.y, right.y) - 4
    c.setStrokeColor(DIVIDER)
    c.setLineWidth(0.5)
    c.line(RIGHT_X - 13, top, RIGHT_X - 13, bottom)

    # Footer
    c.setStrokeColor(CARD_LINE)
    c.setLineWidth(0.4)
    c.line(MARGIN, 21.26, W - MARGIN, 21.26)
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 6.5)
    c.drawString(MARGIN, 12.76, NAME)
    c.drawRightString(W - MARGIN, 12.76, TITLE)

    c.showPage()
    c.save()
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
