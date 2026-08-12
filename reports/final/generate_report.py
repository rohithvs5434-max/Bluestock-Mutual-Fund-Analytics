from pathlib import Path
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    Image,
)


# Project paths

BASE_DIR = Path(__file__).resolve().parents[2]

REPORT_DIR = BASE_DIR / "reports"
CHART_DIR = REPORT_DIR / "charts"
OUTPUT_DIR = REPORT_DIR / "final"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "Final_Report.pdf"


# Data loaders

def load_csv(filename):
    """Load a CSV report from the reports directory."""
    path = REPORT_DIR / filename

    if not path.exists():
        return pd.DataFrame()

    return pd.read_csv(path)


fund_scorecard = load_csv("fund_scorecard.csv")
fund_cagr = load_csv("fund_cagr.csv")
sharpe = load_csv("sharpe_ratio.csv")
sortino = load_csv("sortino_ratio.csv")
alpha_beta = load_csv("alpha_beta.csv")
max_drawdown = load_csv("max_drawdown.csv")
tracking_error = load_csv("tracking_error.csv")
var_cvar = load_csv("var_cvar_report.csv")
sector_hhi = load_csv("sector_hhi.csv")


# Dataset information

DATASETS = [
    ("Fund Master", "data/raw/01_fund_master.csv", 40),
    ("NAV History", "data/raw/02_nav_history.csv", 46000),
    ("AUM by Fund House", "data/raw/03_aum_by_fund_house.csv", None),
    ("Monthly SIP Inflows", "data/raw/04_monthly_sip_inflows.csv", None),
    ("Category Inflows", "data/raw/05_category_inflows.csv", None),
    ("Industry Folio Count", "data/raw/06_industry_folio_count.csv", None),
    ("Scheme Performance", "data/raw/07_scheme_performance.csv", 40),
    ("Investor Transactions", "data/raw/08_investor_transactions.csv", 32778),
    ("Portfolio Holdings", "data/raw/09_portfolio_holdings.csv", 322),
    ("Benchmark Indices", "data/raw/10_benchmark_indices.csv", None),
]


# Styles

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "TitleCustom",
    parent=styles["Title"],
    fontSize=25,
    leading=31,
    alignment=TA_CENTER,
    spaceAfter=18,
)

subtitle_style = ParagraphStyle(
    "SubtitleCustom",
    parent=styles["Normal"],
    fontSize=13,
    leading=18,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#555555"),
    spaceAfter=25,
)

heading_style = ParagraphStyle(
    "HeadingCustom",
    parent=styles["Heading1"],
    fontSize=18,
    leading=23,
    spaceBefore=8,
    spaceAfter=12,
)

subheading_style = ParagraphStyle(
    "SubHeadingCustom",
    parent=styles["Heading2"],
    fontSize=13,
    leading=17,
    spaceBefore=7,
    spaceAfter=7,
)

body_style = ParagraphStyle(
    "BodyCustom",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=14,
    spaceAfter=8,
)

small_style = ParagraphStyle(
    "SmallCustom",
    parent=styles["BodyText"],
    fontSize=7.5,
    leading=10,
)

bullet_style = ParagraphStyle(
    "BulletCustom",
    parent=body_style,
    leftIndent=15,
    firstLineIndent=-8,
    bulletIndent=5,
)


# Helper functions

def fmt_number(value, decimals=2):
    """Format a numeric value."""
    try:
        return f"{float(value):,.{decimals}f}"
    except (ValueError, TypeError):
        return "N/A"


def fmt_pct(value, decimals=2):
    """Format a decimal as a percentage."""
    try:
        return f"{float(value) * 100:.{decimals}f}%"
    except (ValueError, TypeError):
        return "N/A"


def add_page_number(canvas, doc):
    """Add footer and page number."""
    canvas.saveState()

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#666666"))

    canvas.drawString(
        40,
        25,
        "Bluestock Mutual Fund Analytics"
    )

    canvas.drawRightString(
        A4[0] - 40,
        25,
        f"Page {doc.page}"
    )

    canvas.restoreState()


def add_chart(story, filename, title, width=6.7 * inch):
    """Add an existing project chart to the report."""
    path = CHART_DIR / filename

    if path.exists():
        story.append(
            Paragraph(title, subheading_style)
        )

        image = Image(
            str(path),
            width=width,
            height=width * 0.55
        )

        story.append(image)
        story.append(Spacer(1, 10))


def dataframe_table(df, columns, headers=None, max_rows=10):
    """Create a formatted table from a DataFrame."""
    if df.empty:
        return Paragraph(
            "No data available for this section.",
            body_style
        )

    data = df[columns].head(max_rows).copy()

    if headers is None:
        headers = columns

    rows = [headers]

    for _, row in data.iterrows():
        rows.append(
            [str(row[col]) for col in columns]
        )

    table = Table(
        rows,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.HexColor("#1F4E78"),
                ),
                (
                    "TEXTCOLOR",
                    (0, 0),
                    (-1, 0),
                    colors.white,
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (-1, 0),
                    "Helvetica-Bold",
                ),
                (
                    "FONTSIZE",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.3,
                    colors.HexColor("#CCCCCC"),
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "MIDDLE",
                ),
                (
                    "ROWBACKGROUNDS",
                    (0, 1),
                    (-1, -1),
                    [
                        colors.white,
                        colors.HexColor("#F5F7FA"),
                    ],
                ),
                (
                    "LEFTPADDING",
                    (0, 0),
                    (-1, -1),
                    5,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    5,
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    4,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    4,
                ),
            ]
        )
    )

    return table


def metric_card(title, value, description):
    """Create a compact project metric card."""
    table = Table(
        [
            [
                Paragraph(
                    f"<b>{title}</b>",
                    body_style
                )
            ],
            [
                Paragraph(
                    f"<b>{value}</b>",
                    ParagraphStyle(
                        "MetricValue",
                        parent=body_style,
                        fontSize=15,
                        textColor=colors.HexColor("#1F4E78"),
                        alignment=TA_CENTER,
                    ),
                )
            ],
            [
                Paragraph(
                    description,
                    small_style
                )
            ],
        ],
        colWidths=[2.1 * inch],
    )

    table.setStyle(
        TableStyle(
            [
                (
                    "BOX",
                    (0, 0),
                    (-1, -1),
                    0.7,
                    colors.HexColor("#B8C7D9"),
                ),
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, -1),
                    colors.HexColor("#F5F8FC"),
                ),
                (
                    "ALIGN",
                    (0, 0),
                    (-1, -1),
                    "CENTER",
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "MIDDLE",
                ),
                (
                    "LEFTPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    7,
                ),
            ]
        )
    )

    return table


# Create PDF document

doc = SimpleDocTemplate(
    str(OUTPUT_FILE),
    pagesize=A4,
    rightMargin=40,
    leftMargin=40,
    topMargin=45,
    bottomMargin=45,
)

story = []


# 1. Cover page

story.append(Spacer(1, 1.1 * inch))

story.append(
    Paragraph(
        "Bluestock Mutual Fund Analytics",
        title_style
    )
)

story.append(
    Paragraph(
        "End-to-End Indian Mutual Fund Analytics, "
        "Risk Analysis and Power BI Dashboard",
        subtitle_style
    )
)

story.append(Spacer(1, 0.35 * inch))

story.append(
    Paragraph(
        "<b>Final Project Report</b>",
        ParagraphStyle(
            "CoverBold",
            parent=subtitle_style,
            fontSize=15,
        )
    )
)

story.append(Spacer(1, 0.3 * inch))

story.append(
    Paragraph(
        "A comprehensive analytics project covering data ingestion, "
        "data cleaning, SQLite data management, exploratory analysis, "
        "fund performance analytics, advanced risk analytics, investor "
        "behavior analysis and interactive business intelligence.",
        body_style,
    )
)

story.append(Spacer(1, 1.2 * inch))

cover_metrics = Table(
    [
        [
            metric_card(
                "Funds",
                "40",
                "Mutual fund schemes analyzed"
            ),
            metric_card(
                "NAV Records",
                "46,000",
                "Historical NAV observations"
            ),
            metric_card(
                "Transactions",
                "32,778",
                "Investor transaction records"
            ),
        ]
    ],
    colWidths=[2.15 * inch] * 3,
)

cover_metrics.setStyle(
    TableStyle(
        [
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ]
    )
)

story.append(cover_metrics)
story.append(Spacer(1, 1.2 * inch))

story.append(
    Paragraph(
        "Bluestock Mutual Fund Analytics",
        subtitle_style
    )
)

story.append(PageBreak())


# 2. Executive summary

story.append(
    Paragraph(
        "1. Executive Summary",
        heading_style
    )
)

story.append(
    Paragraph(
        "This project develops an end-to-end analytical framework "
        "for Indian mutual fund data. The workflow integrates data "
        "ingestion, cleaning, SQLite-based analytical storage, "
        "exploratory data analysis, fund performance measurement, "
        "risk analytics, investor behavior analysis and Power BI "
        "visualization.",
        body_style,
    )
)

story.append(
    Paragraph(
        "The analytical universe contains 40 mutual fund schemes, "
        "46,000 historical NAV observations and 32,778 investor "
        "transaction records. The project evaluates return, "
        "risk-adjusted performance and benchmark-relative behavior "
        "using CAGR, Sharpe Ratio, Sortino Ratio, Alpha, Beta, "
        "Maximum Drawdown and Tracking Error.",
        body_style,
    )
)

story.append(
    Paragraph(
        "Advanced analytics extends the analysis through historical "
        "95% VaR and CVaR, rolling 90-day Sharpe Ratios, investor "
        "cohort analysis, SIP continuity monitoring, a rule-based "
        "fund recommender and sector-level HHI concentration analysis.",
        body_style,
    )
)

summary_table = Table(
    [
        ["Area", "Result"],
        ["Funds analyzed", "40"],
        ["Historical NAV records", "46,000"],
        ["Investor transactions", "32,778"],
        ["Equity funds for HHI", "34"],
        ["Investors with 6+ SIPs", "1,362"],
        ["Rolling Sharpe funds", "5"],
    ],
    colWidths=[3.0 * inch, 2.5 * inch],
)

summary_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [colors.white, colors.HexColor("#F5F7FA")]
            ),
        ]
    )
)

story.append(summary_table)
story.append(PageBreak())


# 3. Problem statement and objectives

story.append(
    Paragraph(
        "2. Problem Statement and Objectives",
        heading_style
    )
)

story.append(
    Paragraph(
        "Mutual fund datasets combine heterogeneous information "
        "including scheme master data, historical NAVs, investor "
        "transactions, portfolio holdings, benchmark indices and "
        "fund performance metrics. Without a structured analytical "
        "pipeline, duplicated processing, inconsistent formats and "
        "fragmented reporting can make fund comparison difficult.",
        body_style,
    )
)

story.append(
    Paragraph(
        "The project addresses this challenge by creating a "
        "reproducible analytics workflow that transforms raw mutual "
        "fund data into structured analytical datasets, statistical "
        "risk metrics, fund scorecards and an interactive dashboard.",
        body_style,
    )
)

objectives = [
    "Clean and prepare mutual fund datasets.",
    "Build a structured SQLite analytical database.",
    "Perform exploratory analysis across industry, investor and fund-level datasets.",
    "Calculate fund performance and risk metrics.",
    "Compare funds against benchmark indices.",
    "Retrieve and validate current and historical NAV data.",
    "Build a composite fund performance scorecard.",
    "Develop an interactive Power BI dashboard.",
    "Generate actionable analytical insights.",
]

for objective in objectives:
    story.append(
        Paragraph(
            f"• {objective}",
            bullet_style
        )
    )

story.append(PageBreak())


# 4. Data sources

story.append(
    Paragraph(
        "3. Data Sources and Dataset Architecture",
        heading_style
    )
)

story.append(
    Paragraph(
        "The project uses multiple structured datasets representing "
        "fund master information, NAV history, industry activity, "
        "investor transactions, portfolio holdings, benchmark indices "
        "and scheme-level performance.",
        body_style,
    )
)

dataset_rows = [["Dataset", "Source File", "Approx. Records"]]

for name, path, rows in DATASETS:
    dataset_rows.append(
        [
            name,
            path,
            "N/A" if rows is None else f"{rows:,}",
        ]
    )

dataset_table = Table(
    dataset_rows,
    colWidths=[1.6 * inch, 3.8 * inch, 1.0 * inch],
    repeatRows=1,
)

dataset_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 6.5),
            ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]
    )
)

story.append(dataset_table)
story.append(Spacer(1, 12))

story.append(
    Paragraph(
        "The primary analytical database is SQLite. Pandas is used "
        "for transformation, statistical analysis and visualization, "
        "while Power BI provides the final interactive reporting layer.",
        body_style,
    )
)

story.append(PageBreak())


# 5. ETL design

story.append(
    Paragraph(
        "4. ETL and Data Engineering Design",
        heading_style
    )
)

story.append(
    Paragraph(
        "The project follows an ETL-oriented architecture. Raw CSV "
        "datasets are ingested, validated and transformed into "
        "clean analytical datasets. SQLite provides structured "
        "relational storage for analytical querying.",
        body_style,
    )
)

etl_steps = [
    "<b>Extract:</b> Raw mutual fund datasets are loaded from CSV sources and live NAV files.",
    "<b>Transform:</b> Dates, identifiers and numerical columns are standardized. Missing and invalid values are handled during cleaning.",
    "<b>Load:</b> Clean datasets are stored as processed files and loaded into SQLite.",
    "<b>Analyze:</b> Python and Pandas are used for EDA, performance and risk analytics.",
    "<b>Visualize:</b> Matplotlib, Seaborn and Power BI communicate analytical findings.",
]

for step in etl_steps:
    story.append(
        Paragraph(
            f"• {step}",
            bullet_style
        )
    )

story.append(Spacer(1, 12))

story.append(
    Paragraph(
        "Key source scripts include data ingestion, investor "
        "transaction cleaning, NAV cleaning, scheme performance "
        "cleaning and live NAV retrieval.",
        body_style,
    )
)

story.append(PageBreak())


# 6. Data quality

story.append(
    Paragraph(
        "5. Data Cleaning and Quality",
        heading_style
    )
)

story.append(
    Paragraph(
        "The cleaning workflow standardizes identifiers, dates, "
        "numerical fields and categorical attributes before analytical "
        "processing. NAV observations are ordered by scheme and date, "
        "and daily returns are derived from consecutive NAV observations.",
        body_style,
    )
)

story.append(
    Paragraph(
        "Investor transaction data contains 32,778 records. The "
        "transaction dataset includes SIP, Lumpsum and Redemption "
        "transactions. Required fields used for cohort and continuity "
        "analysis contain no missing values after validation.",
        body_style,
    )
)

story.append(
    Paragraph(
        "The analytical database and processed datasets reduce the "
        "need to repeatedly perform raw-data transformations and provide "
        "a consistent foundation for downstream analysis.",
        body_style,
    )
)

story.append(PageBreak())


# 7. Industry EDA

story.append(
    Paragraph(
        "6. Exploratory Data Analysis — Industry",
        heading_style
    )
)

story.append(
    Paragraph(
        "Industry-level analysis examines AUM growth, SIP inflows, "
        "folio growth and category-level investment activity. These "
        "views provide context for the fund-level performance analysis.",
        body_style,
    )
)

add_chart(
    story,
    "01_NAV_Trend.png",
    "NAV Trend"
)

add_chart(
    story,
    "02_AUM_Growth.png",
    "AUM Growth"
)

add_chart(
    story,
    "03_SIP_Inflow_Trend.png",
    "SIP Inflow Trend"
)

story.append(PageBreak())


# 8. Investor EDA

story.append(
    Paragraph(
        "7. Exploratory Data Analysis — Investors",
        heading_style
    )
)

story.append(
    Paragraph(
        "Investor analysis examines age, gender, geographic "
        "distribution, SIP behavior and T30/B30 participation. "
        "These dimensions help identify how investor participation "
        "varies across demographic and geographic segments.",
        body_style,
    )
)

add_chart(
    story,
    "05_Age_Group_Distribution.png",
    "Age Group Distribution"
)

add_chart(
    story,
    "07_Gender_Distribution.png",
    "Gender Distribution"
)

add_chart(
    story,
    "08_Statewise_SIP.png",
    "Statewise SIP Activity"
)

add_chart(
    story,
    "09_T30_B30_Distribution.png",
    "T30 and B30 Distribution"
)

story.append(PageBreak())


# 9. Fund performance

story.append(
    Paragraph(
        "8. Fund Performance Analytics",
        heading_style
    )
)

story.append(
    Paragraph(
        "Fund performance is evaluated using multi-horizon CAGR, "
        "Sharpe Ratio, Sortino Ratio, Alpha, Beta and Maximum Drawdown. "
        "These metrics provide complementary perspectives on absolute "
        "return and risk-adjusted performance.",
        body_style,
    )
)

if not fund_cagr.empty:
    story.append(
        Paragraph(
            "Top funds by CAGR",
            subheading_style
        )
    )

    cagr_columns = [
        c for c in [
            "scheme_name",
            "CAGR_1Y",
            "CAGR_3Y",
            "CAGR_5Y"
        ]
        if c in fund_cagr.columns
    ]

    if cagr_columns:
        sort_column = "CAGR_5Y"

        if sort_column in fund_cagr.columns:
            cagr_display = fund_cagr.sort_values(
                sort_column,
                ascending=False
            )
        else:
            cagr_display = fund_cagr

        story.append(
            dataframe_table(
                cagr_display,
                cagr_columns,
                max_rows=8
            )
        )

add_chart(
    story,
    "17_Top10_CAGR.png",
    "Top 10 Funds by CAGR"
)

add_chart(
    story,
    "18_Sharpe_Ratio.png",
    "Sharpe Ratio Comparison"
)

add_chart(
    story,
    "19_Sortino_Ratio.png",
    "Sortino Ratio Comparison"
)

story.append(PageBreak())


# 10. Benchmark and risk

story.append(
    Paragraph(
        "9. Benchmark and Risk Analysis",
        heading_style
    )
)

story.append(
    Paragraph(
        "Benchmark-relative analysis evaluates Alpha and Beta while "
        "Tracking Error measures the variability of active returns. "
        "Maximum Drawdown captures the largest historical decline from "
        "a previous peak.",
        body_style,
    )
)

add_chart(
    story,
    "20_Benchmark_Comparison.png",
    "Benchmark Comparison"
)

add_chart(
    story,
    "14_Risk_Grade.png",
    "Risk Grade Distribution"
)

add_chart(
    story,
    "15_Return_Distribution.png",
    "Return Distribution"
)

story.append(PageBreak())


# 11. Advanced risk analytics

story.append(
    Paragraph(
        "10. Advanced Risk Analytics",
        heading_style
    )
)

story.append(
    Paragraph(
        "Historical VaR estimates the fifth percentile of the daily "
        "return distribution. CVaR measures the average return within "
        "the tail below that threshold.",
        body_style,
    )
)

if not var_cvar.empty:
    var_columns = [
        c for c in [
            "scheme_name",
            "VaR_95_pct",
            "CVaR_95_pct",
            "Worst_Daily_Return_pct"
        ]
        if c in var_cvar.columns
    ]

    if var_columns:
        story.append(
            Paragraph(
                "Funds with highest historical downside risk",
                subheading_style
            )
        )

        story.append(
            dataframe_table(
                var_cvar.sort_values(
                    "VaR_95_pct",
                    ascending=True
                ),
                var_columns,
                max_rows=10
            )
        )

story.append(Spacer(1, 12))

story.append(
    Paragraph(
        "The results show that the largest downside VaR values are "
        "concentrated among small-cap and mid-cap funds. SBI Small Cap "
        "Fund - Direct Plan - Growth recorded approximately -2.69% "
        "historical 95% VaR.",
        body_style,
    )
)

add_chart(
    story,
    "rolling_sharpe_chart.png",
    "Rolling 90-Day Sharpe Ratio"
)

story.append(PageBreak())


# 12. Investor cohort and SIP continuity

story.append(
    Paragraph(
        "11. Investor Cohort and SIP Continuity Analysis",
        heading_style
    )
)

story.append(
    Paragraph(
        "Investors are grouped according to the year of their first "
        "recorded transaction. Cohort-level SIP activity is summarized "
        "using average SIP amount, total SIP investment, transaction "
        "count and investor count.",
        body_style,
    )
)

cohort_data = [
    ["Metric", "2024 Cohort", "2025 Cohort"],
    ["Average SIP", "₹10,996.89", "₹13,505.21"],
    ["Total SIP invested", "₹214,978,121", "₹2,255,370"],
    ["SIP transactions", "19,549", "167"],
    ["Unique investors", "4,624", "138"],
    [
        "Top fund",
        "ICICI Pru Bluechip Fund - Direct - Growth",
        "SBI Small Cap Fund - Direct Plan - Growth",
    ],
]

cohort_table = Table(
    cohort_data,
    colWidths=[1.5 * inch, 2.5 * inch, 2.5 * inch],
)

cohort_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 7),
            ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]
    )
)

story.append(cohort_table)
story.append(Spacer(1, 12))

story.append(
    Paragraph(
        "Among investors with at least six SIP transactions, "
        "1,362 investors were eligible for continuity analysis. "
        "Only 30 were classified as continuous under the project's "
        "35-day average-gap rule, while 1,332 were classified as "
        "at-risk. This produces a rule-based continuity rate of "
        "2.20%.",
        body_style,
    )
)

story.append(PageBreak())


# 13. Sector HHI

story.append(
    Paragraph(
        "12. Sector Concentration — HHI",
        heading_style
    )
)

story.append(
    Paragraph(
        "The Herfindahl-Hirschman Index measures sector concentration "
        "using the sum of squared sector weights. Higher HHI values "
        "indicate greater concentration across fewer sectors.",
        body_style,
    )
)

if not sector_hhi.empty:
    hhi_columns = [
        c for c in [
            "scheme_name",
            "HHI",
            "sector_count",
            "concentration_level"
        ]
        if c in sector_hhi.columns
    ]

    if hhi_columns:
        story.append(
            dataframe_table(
                sector_hhi.sort_values(
                    "HHI",
                    ascending=False
                ),
                hhi_columns,
                max_rows=10
            )
        )

story.append(Spacer(1, 12))

story.append(
    Paragraph(
        "The analysis covers 34 equity funds. Axis Bluechip Fund "
        "recorded the highest HHI at approximately 0.297, followed "
        "by Mirae Asset Tax Saver Fund at approximately 0.255. "
        "These values indicate comparatively concentrated sector "
        "exposure.",
        body_style,
    )
)

add_chart(
    story,
    "12_Sector_Donut.png",
    "Sector Allocation"
)

story.append(PageBreak())


# 14. Power BI dashboard

story.append(
    Paragraph(
        "13. Power BI Dashboard",
        heading_style
    )
)

story.append(
    Paragraph(
        "The Power BI component provides an interactive reporting "
        "layer for the analytical outputs. The dashboard is designed "
        "to support fund comparison, risk-return evaluation, "
        "benchmark analysis and investor and industry exploration.",
        body_style,
    )
)

story.append(
    Paragraph(
        "The Power BI project file is stored at:",
        body_style
    )
)

story.append(
    Paragraph(
        "<font name='Courier'>powerbi/Bluestock-Mutual-Fund-Analytics.pbix</font>",
        body_style
    )
)

story.append(
    Paragraph(
        "Dashboard pages and visual outputs complement the static "
        "Python analysis by allowing interactive filtering and "
        "exploration.",
        body_style,
    )
)

add_chart(
    story,
    "21_Fund_Scorecard.png",
    "Fund Performance Scorecard"
)

add_chart(
    story,
    "13_Benchmark_Trend.png",
    "Benchmark Trend"
)

story.append(PageBreak())


# 15. Key findings and recommendations

story.append(
    Paragraph(
        "14. Key Findings and Recommendations",
        heading_style
    )
)

findings = [
    "<b>Downside risk:</b> Small-cap funds show the strongest historical downside risk among the analyzed schemes.",
    "<b>Risk-adjusted performance:</b> SBI Bluechip recorded the highest average rolling 90-day Sharpe Ratio among the five selected large-cap funds.",
    "<b>Investor cohorts:</b> The 2024 cohort dominates the available SIP transaction history.",
    "<b>SIP continuity:</b> The 35-day rule identifies a very high proportion of eligible investors as at-risk, highlighting the importance of monitoring SIP regularity.",
    "<b>Sector concentration:</b> HHI analysis identifies material sector concentration in several equity schemes.",
]

for finding in findings:
    story.append(
        Paragraph(
            f"• {finding}",
            bullet_style
        )
    )

story.append(Spacer(1, 12))

story.append(
    Paragraph(
        "Recommendations",
        subheading_style
    )
)

recommendations = [
    "Use multiple risk metrics rather than relying on return alone when evaluating funds.",
    "Monitor downside risk and drawdown alongside CAGR and Sharpe Ratio.",
    "Use cohort and SIP continuity analytics to identify investor engagement risks.",
    "Monitor highly concentrated portfolios for sector-specific risk.",
    "Use the risk-based recommender as a screening mechanism rather than a standalone investment decision tool.",
    "Refresh NAV and performance data periodically to maintain analytical relevance.",
]

for recommendation in recommendations:
    story.append(
        Paragraph(
            f"• {recommendation}",
            bullet_style
        )
    )

story.append(PageBreak())


# 16. Limitations

story.append(
    Paragraph(
        "15. Limitations",
        heading_style
    )
)

limitations = [
    "Historical performance does not guarantee future performance.",
    "Historical VaR and CVaR are distribution-based and depend on the selected historical period.",
    "The SIP continuity threshold of 35 days is a project-defined rule and should not be interpreted as a validated behavioral prediction model.",
    "The fund recommender is rule-based and does not incorporate investor goals, liquidity requirements, valuation or tax considerations.",
    "Portfolio HHI depends on the completeness and date of the holdings dataset.",
    "The project dataset represents a defined analytical sample and should not automatically be interpreted as a complete representation of the Indian mutual fund industry.",
    "Power BI dashboard outputs depend on the underlying data refresh cycle.",
]

for limitation in limitations:
    story.append(
        Paragraph(
            f"• {limitation}",
            bullet_style
        )
    )

story.append(PageBreak())


# 17. Conclusion

story.append(
    Paragraph(
        "16. Conclusion",
        heading_style
    )
)

story.append(
    Paragraph(
        "The Bluestock Mutual Fund Analytics project demonstrates "
        "an end-to-end data analytics workflow spanning data "
        "engineering, statistical analysis, financial risk "
        "measurement and business intelligence.",
        body_style,
    )
)

story.append(
    Paragraph(
        "The project moves beyond descriptive analysis by incorporating "
        "risk-adjusted metrics, benchmark comparison, historical VaR/CVaR, "
        "rolling Sharpe analysis, investor cohort behavior, SIP continuity "
        "monitoring, risk-based recommendations and sector concentration.",
        body_style,
    )
)

story.append(
    Paragraph(
        "The resulting analytical framework provides a structured basis "
        "for evaluating mutual fund performance and investor behavior, "
        "while also demonstrating practical use of Python, Pandas, "
        "SQLite, SQL and Power BI in an integrated analytics project.",
        body_style,
    )
)

story.append(Spacer(1, 25))

story.append(
    Paragraph(
        "<b>End of Report</b>",
        ParagraphStyle(
            "End",
            parent=body_style,
            alignment=TA_CENTER,
            fontSize=12,
        )
    )
)


# Generate PDF

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number,
)

print("Report generated successfully:")
print(OUTPUT_FILE)
