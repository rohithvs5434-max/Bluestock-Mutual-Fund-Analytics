from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor


# Project paths

BASE_DIR = Path(__file__).resolve().parents[2]
REPORT_DIR = BASE_DIR / "reports"
CHART_DIR = REPORT_DIR / "charts"
OUTPUT_DIR = REPORT_DIR / "final"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "Bluestock_MF_Presentation.pptx"


# Presentation setup

prs = Presentation()

prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


# Theme colors

NAVY = RGBColor(31, 78, 121)
BLUE = RGBColor(68, 114, 196)
LIGHT_BLUE = RGBColor(221, 235, 247)
DARK = RGBColor(40, 40, 40)
GRAY = RGBColor(100, 100, 100)
WHITE = RGBColor(255, 255, 255)


# Helper functions

def add_background(slide):
    """Add a clean white background."""
    background = slide.background
    background.fill.solid()
    background.fill.fore_color.rgb = WHITE


def add_title(slide, title, subtitle=None):
    """Add slide title."""
    box = slide.shapes.add_textbox(
        Inches(0.55),
        Inches(0.3),
        Inches(12.2),
        Inches(0.65),
    )

    tf = box.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(25)
    p.font.bold = True
    p.font.color.rgb = NAVY

    if subtitle:
        sub = slide.shapes.add_textbox(
            Inches(0.58),
            Inches(0.95),
            Inches(12),
            Inches(0.4),
        )

        stf = sub.text_frame
        stf.clear()

        p = stf.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(11)
        p.font.color.rgb = GRAY


def add_footer(slide, slide_number):
    """Add project footer."""
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0),
        Inches(7.22),
        Inches(13.333),
        Inches(0.28),
    )

    line.fill.solid()
    line.fill.fore_color.rgb = NAVY
    line.line.fill.background()

    box = slide.shapes.add_textbox(
        Inches(0.45),
        Inches(7.24),
        Inches(8),
        Inches(0.18),
    )

    p = box.text_frame.paragraphs[0]
    p.text = "Bluestock Mutual Fund Analytics"
    p.font.size = Pt(8)
    p.font.color.rgb = WHITE

    page = slide.shapes.add_textbox(
        Inches(12),
        Inches(7.24),
        Inches(0.8),
        Inches(0.18),
    )

    p = page.text_frame.paragraphs[0]
    p.text = str(slide_number)
    p.font.size = Pt(8)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.RIGHT


def add_bullets(slide, bullets, x=0.8, y=1.5, width=11.7, height=5.0):
    """Add bullet list."""
    box = slide.shapes.add_textbox(
        Inches(x),
        Inches(y),
        Inches(width),
        Inches(height),
    )

    tf = box.text_frame
    tf.clear()

    for i, text in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.font.size = Pt(17)
        p.font.color.rgb = DARK
        p.space_after = Pt(12)
        p.level = 0


def add_metric(slide, x, y, width, title, value, description):
    """Add a metric card."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x),
        Inches(y),
        Inches(width),
        Inches(1.55),
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = LIGHT_BLUE
    shape.line.color.rgb = BLUE

    tf = shape.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER

    p = tf.add_paragraph()
    p.text = value
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER

    p = tf.add_paragraph()
    p.text = description
    p.font.size = Pt(9)
    p.font.color.rgb = GRAY
    p.alignment = PP_ALIGN.CENTER


def add_chart(slide, filename, x, y, width, height=None):
    """Add a project chart if available."""
    path = CHART_DIR / filename

    if not path.exists():
        return False

    if height is None:
        slide.shapes.add_picture(
            str(path),
            Inches(x),
            Inches(y),
            width=Inches(width),
        )
    else:
        slide.shapes.add_picture(
            str(path),
            Inches(x),
            Inches(y),
            width=Inches(width),
            height=Inches(height),
        )

    return True


def add_text_box(slide, text, x, y, width, height, font_size=14, bold=False):
    """Add a text box."""
    box = slide.shapes.add_textbox(
        Inches(x),
        Inches(y),
        Inches(width),
        Inches(height),
    )

    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()

    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = DARK

    return box


# Slide 1: Title

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

shape = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE,
    Inches(0),
    Inches(0),
    Inches(13.333),
    Inches(7.5),
)

shape.fill.solid()
shape.fill.fore_color.rgb = NAVY
shape.line.fill.background()

title = slide.shapes.add_textbox(
    Inches(1),
    Inches(2.0),
    Inches(11.3),
    Inches(1.2),
)

p = title.text_frame.paragraphs[0]
p.text = "Bluestock Mutual Fund Analytics"
p.font.size = Pt(34)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

subtitle = slide.shapes.add_textbox(
    Inches(1.5),
    Inches(3.3),
    Inches(10.3),
    Inches(1),
)

p = subtitle.text_frame.paragraphs[0]
p.text = (
    "End-to-End Data Analytics, Performance Analysis, "
    "Risk Analytics and Power BI Dashboard"
)
p.font.size = Pt(18)
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

add_text_box(
    slide,
    "Final Capstone Presentation",
    3.5,
    5.0,
    6.3,
    0.5,
    15,
    True,
)


# Slide 2: Problem and objectives

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "Problem & Objectives",
    "Building a structured analytical framework for Indian mutual funds",
)

add_bullets(
    slide,
    [
        "Integrate heterogeneous mutual fund datasets into one analytical workflow.",
        "Clean and validate fund, NAV, investor and portfolio data.",
        "Build a structured SQLite analytical database.",
        "Evaluate fund performance using return and risk-adjusted metrics.",
        "Analyze investor behavior, SIP participation and market segments.",
        "Develop advanced risk analytics and a fund recommender.",
        "Deliver an interactive Power BI dashboard for decision support.",
    ],
)

add_footer(slide, 2)


# Slide 3: Data sources

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "Data Sources",
    "Multiple datasets supporting industry, investor and fund-level analysis",
)

add_metric(
    slide,
    0.7,
    1.5,
    2.7,
    "Fund Schemes",
    "40",
    "Schemes analyzed",
)

add_metric(
    slide,
    3.7,
    1.5,
    2.7,
    "NAV Records",
    "46,000",
    "Historical observations",
)

add_metric(
    slide,
    6.7,
    1.5,
    2.7,
    "Transactions",
    "32,778",
    "Investor transactions",
)

add_metric(
    slide,
    9.7,
    1.5,
    2.7,
    "Holdings",
    "322",
    "Portfolio records",
)

add_bullets(
    slide,
    [
        "Fund master and scheme performance",
        "Historical NAV and benchmark indices",
        "AUM, SIP inflows, category inflows and folio counts",
        "Investor transactions and demographic attributes",
        "Portfolio holdings and sector weights",
        "Live NAV data from AMFI / MFAPI",
    ],
    x=0.9,
    y=3.6,
    width=11.5,
    height=2.8,
)

add_footer(slide, 3)


# Slide 4: Architecture

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "ETL & Analytics Architecture",
    "From raw datasets to analytical outputs and business intelligence",
)

stages = [
    ("Raw Data", "CSV datasets\nLive NAV"),
    ("Cleaning", "Validation\nStandardization"),
    ("SQLite", "Structured storage\nSQL queries"),
    ("Python", "EDA\nPerformance\nRisk analytics"),
    ("Power BI", "Interactive\nDashboard"),
]

x_positions = [0.5, 3.0, 5.5, 8.0, 10.5]

for i, (title_text, description) in enumerate(stages):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x_positions[i]),
        Inches(2.4),
        Inches(2.0),
        Inches(1.8),
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = LIGHT_BLUE
    shape.line.color.rgb = BLUE

    tf = shape.text_frame
    tf.clear()

    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER

    p = tf.add_paragraph()
    p.text = description
    p.font.size = Pt(10)
    p.font.color.rgb = DARK
    p.alignment = PP_ALIGN.CENTER

    if i < len(stages) - 1:
        arrow = slide.shapes.add_textbox(
            Inches(x_positions[i] + 2.05),
            Inches(3.0),
            Inches(0.45),
            Inches(0.4),
        )

        p = arrow.text_frame.paragraphs[0]
        p.text = "→"
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p.alignment = PP_ALIGN.CENTER

add_text_box(
    slide,
    "Python + Pandas + NumPy + SQLite + SQL + Matplotlib + Seaborn + Power BI",
    1.3,
    5.3,
    10.7,
    0.7,
    16,
    True,
)

add_footer(slide, 4)


# Slide 5: EDA industry

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "EDA Highlights — Industry",
    "Industry growth, NAV behavior and SIP activity",
)

add_chart(
    slide,
    "02_AUM_Growth.png",
    0.5,
    1.35,
    6.0,
    4.8,
)

add_chart(
    slide,
    "03_SIP_Inflow_Trend.png",
    6.8,
    1.35,
    6.0,
    4.8,
)

add_footer(slide, 5)


# Slide 6: EDA investors

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "EDA Highlights — Investor Analysis",
    "Investor demographics, SIP participation and market segments",
)

add_chart(
    slide,
    "05_Age_Group_Distribution.png",
    0.5,
    1.25,
    4.0,
    4.7,
)

add_chart(
    slide,
    "07_Gender_Distribution.png",
    4.65,
    1.25,
    4.0,
    4.7,
)

add_chart(
    slide,
    "09_T30_B30_Distribution.png",
    8.8,
    1.25,
    4.0,
    4.7,
)

add_footer(slide, 6)


# Slide 7: Performance metrics

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "Performance Metrics",
    "Return and risk-adjusted performance across 40 schemes",
)

add_chart(
    slide,
    "17_Top10_CAGR.png",
    0.5,
    1.3,
    6.0,
    4.9,
)

add_chart(
    slide,
    "18_Sharpe_Ratio.png",
    6.8,
    1.3,
    6.0,
    4.9,
)

add_footer(slide, 7)


# Slide 8: Risk analytics

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "Risk & Advanced Analytics",
    "Downside risk, rolling Sharpe and portfolio concentration",
)

add_chart(
    slide,
    "rolling_sharpe_chart.png",
    0.45,
    1.25,
    5.9,
    4.9,
)

add_chart(
    slide,
    "14_Risk_Grade.png",
    6.7,
    1.25,
    5.9,
    4.9,
)

add_text_box(
    slide,
    "Advanced metrics: Historical VaR (95%), CVaR, rolling 90-day Sharpe, "
    "SIP continuity and sector HHI.",
    1.4,
    6.25,
    10.5,
    0.45,
    12,
    True,
)

add_footer(slide, 8)


# Slide 9: Power BI overview

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "Power BI Dashboard — Overview",
    "Interactive business intelligence layer",
)

dashboard_image = CHART_DIR / "21_Fund_Scorecard.png"

if dashboard_image.exists():
    slide.shapes.add_picture(
        str(dashboard_image),
        Inches(1.0),
        Inches(1.3),
        width=Inches(11.3),
    )

add_text_box(
    slide,
    "Fund scorecard and comparative performance view",
    3.3,
    6.35,
    6.7,
    0.4,
    11,
    True,
)

add_footer(slide, 9)


# Slide 10: Power BI fund analysis

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "Power BI Dashboard — Fund Analysis",
    "Benchmark comparison and fund-level evaluation",
)

add_chart(
    slide,
    "20_Benchmark_Comparison.png",
    0.5,
    1.25,
    6.0,
    4.9,
)

add_chart(
    slide,
    "15_Return_Distribution.png",
    6.8,
    1.25,
    6.0,
    4.9,
)

add_footer(slide, 10)


# Slide 11: Findings

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(
    slide,
    "Key Findings & Recommendations",
    "Major analytical conclusions from the project",
)

add_bullets(
    slide,
    [
        "Small-cap funds show comparatively higher historical downside risk.",
        "Large-cap funds provide several of the stronger moderate-risk Sharpe profiles.",
        "The 2024 investor cohort dominates the available SIP transaction history.",
        "Only 30 of 1,362 eligible investors met the project's SIP continuity rule.",
        "Several equity funds show meaningful sector concentration based on HHI.",
        "Fund selection should consider return, downside risk, drawdown and risk-adjusted metrics together.",
        "The recommender should be treated as a screening tool, not as personalized investment advice.",
    ],
    x=0.7,
    y=1.4,
    width=11.9,
    height=5.4,
)

add_footer(slide, 11)


# Slide 12: Thank you

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

shape = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE,
    Inches(0),
    Inches(0),
    Inches(13.333),
    Inches(7.5),
)

shape.fill.solid()
shape.fill.fore_color.rgb = NAVY
shape.line.fill.background()

box = slide.shapes.add_textbox(
    Inches(1),
    Inches(2.0),
    Inches(11.3),
    Inches(1),
)

p = box.text_frame.paragraphs[0]
p.text = "Thank You"
p.font.size = Pt(38)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

box = slide.shapes.add_textbox(
    Inches(1.5),
    Inches(3.3),
    Inches(10.3),
    Inches(1.2),
)

p = box.text_frame.paragraphs[0]
p.text = "Bluestock Mutual Fund Analytics"
p.font.size = Pt(22)
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

p = box.text_frame.add_paragraph()
p.text = "Data Engineering • Analytics • Risk • Power BI"
p.font.size = Pt(15)
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER


# Save presentation

prs.save(OUTPUT_FILE)

print("Presentation generated successfully:")
print(OUTPUT_FILE)
