"""
services/report.py
------------------
Generates a PDF analytics report using ReportLab.
The report includes KPI summary, top products, and regional performance.
"""

import io
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)


# Brand colours
DARK_BLUE = colors.HexColor("#1e40af")
ACCENT = colors.HexColor("#3b82f6")
LIGHT_BG = colors.HexColor("#eff6ff")
POSITIVE = colors.HexColor("#16a34a")
NEGATIVE = colors.HexColor("#dc2626")
GREY = colors.HexColor("#6b7280")


def generate_pdf_report(kpi: dict, products: list, regions: list, monthly: list) -> bytes:
    """
    Build and return a PDF report as bytes.

    Args:
        kpi      : KPI summary dict
        products : Top products list
        regions  : Region sales list
        monthly  : Monthly sales list

    Returns:
        PDF content as raw bytes
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )

    styles = getSampleStyleSheet()
    story = []

    # ── Cover Header ──────────────────────────────────────────────────────────
    title_style = ParagraphStyle(
        "Title",
        parent=styles["Title"],
        textColor=DARK_BLUE,
        fontSize=24,
        spaceAfter=4,
    )
    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        textColor=GREY,
        fontSize=11,
        spaceAfter=12,
    )

    story.append(Paragraph("Sales Analytics Report", title_style))
    story.append(Paragraph(
        f"Generated on {datetime.utcnow().strftime('%B %d, %Y at %H:%M UTC')}",
        subtitle_style,
    ))
    story.append(HRFlowable(width="100%", thickness=2, color=ACCENT))
    story.append(Spacer(1, 0.5 * cm))

    # ── KPI Summary Table ─────────────────────────────────────────────────────
    story.append(Paragraph("Key Performance Indicators", _section_style(styles)))
    story.append(Spacer(1, 0.3 * cm))

    kpi_data = [
        ["Metric", "Value"],
        ["Total Revenue", f"Rs. {kpi.get('total_revenue', 0):,.2f}"],
        ["Total Profit", f"Rs. {kpi.get('total_profit', 0):,.2f}"],
        ["Profit Margin", f"{kpi.get('profit_margin', 0):.1f}%"],
        ["Total Orders", f"{kpi.get('total_orders', 0):,}"],
        ["Unique Customers", f"{kpi.get('total_customers', 0):,}"],
        ["Avg. Order Value", f"Rs. {kpi.get('avg_order_value', 0):,.2f}"],
        ["Revenue Growth (MoM)", f"{kpi.get('revenue_growth', 0):+.1f}%"],
    ]

    story.append(_build_table(kpi_data))
    story.append(Spacer(1, 0.6 * cm))

    # ── Top Products Table ────────────────────────────────────────────────────
    story.append(Paragraph("Top Selling Products", _section_style(styles)))
    story.append(Spacer(1, 0.3 * cm))

    prod_data = [["Rank", "Product", "Revenue", "Qty Sold", "Profit", "Avg Disc."]]
    for i, p in enumerate(products[:10], 1):
        prod_data.append([
            str(i),
            p["product_name"],
            f"Rs. {p['total_revenue']:,.2f}",
            f"{p['total_quantity']:,}",
            f"Rs. {p['total_profit']:,.2f}",
            f"{p['avg_discount']:.1f}%",
        ])

    story.append(_build_table(prod_data, header_color=ACCENT))
    story.append(Spacer(1, 0.6 * cm))

    # ── Region Sales Table ────────────────────────────────────────────────────
    story.append(Paragraph("Region-wise Sales Performance", _section_style(styles)))
    story.append(Spacer(1, 0.3 * cm))

    reg_data = [["Region", "Revenue", "Orders", "Profit", "Revenue Share"]]
    for r in regions:
        reg_data.append([
            r["region"],
            f"Rs. {r['total_revenue']:,.2f}",
            f"{r['total_orders']:,}",
            f"Rs. {r['total_profit']:,.2f}",
            f"{r['revenue_pct']:.1f}%",
        ])

    story.append(_build_table(reg_data, header_color=ACCENT))
    story.append(Spacer(1, 0.6 * cm))

    # ── Monthly Summary Table ─────────────────────────────────────────────────
    if monthly:
        story.append(Paragraph("Monthly Sales Summary", _section_style(styles)))
        story.append(Spacer(1, 0.3 * cm))

        mon_data = [["Month", "Revenue", "Profit", "Orders", "MoM Growth"]]
        for m in monthly:
            growth = f"{m['growth_pct']:+.1f}%" if m.get("growth_pct") is not None else "—"
            mon_data.append([
                m["month_label"],
                f"Rs. {m['revenue']:,.2f}",
                f"Rs. {m['profit']:,.2f}",
                str(m["orders"]),
                growth,
            ])

        story.append(_build_table(mon_data, header_color=ACCENT))

    # ── Footer note ───────────────────────────────────────────────────────────
    story.append(Spacer(1, 1 * cm))
    story.append(HRFlowable(width="100%", thickness=1, color=GREY))
    story.append(Spacer(1, 0.2 * cm))
    footer_style = ParagraphStyle(
        "Footer", parent=styles["Normal"], textColor=GREY, fontSize=8
    )
    story.append(Paragraph(
        "This report was automatically generated by the Sales Analytics Dashboard. "
        "All figures are based on the uploaded dataset.",
        footer_style,
    ))

    doc.build(story)
    buffer.seek(0)
    return buffer.read()


# ── Helpers ───────────────────────────────────────────────────────────────────

def _section_style(styles):
    return ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        textColor=DARK_BLUE,
        fontSize=14,
        spaceAfter=4,
    )


def _build_table(data: list, header_color=DARK_BLUE) -> Table:
    """Build a styled ReportLab Table from a 2D list."""
    col_count = len(data[0])
    col_width = (A4[0] - 4 * cm) / col_count

    table = Table(data, colWidths=[col_width] * col_count)
    table.setStyle(TableStyle([
        # Header row
        ("BACKGROUND", (0, 0), (-1, 0), header_color),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 10),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        # Body rows
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_BG]),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("ALIGN", (0, 1), (0, -1), "LEFT"),
        # Grid
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d1d5db")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return table
