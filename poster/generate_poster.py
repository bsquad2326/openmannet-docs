"""
HaloNet Capstone Poster — 48 × 36 inches, single page, white background.
Navy / teal / orange accent palette.  Print-ready PDF at ~150 DPI equivalent.
"""

import os
from reportlab.lib.pagesizes import inch
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
    Image as RLImage, FrameBreak,
)
from reportlab.pdfgen import canvas as rl_canvas

# ── Dimensions ────────────────────────────────────────────────────────────────
W, H    = 48 * inch, 36 * inch
MARGIN  = 0.40 * inch
COL_GAP = 0.20 * inch

# ── Palette ───────────────────────────────────────────────────────────────────
NAVY   = HexColor("#0D2240")
TEAL   = HexColor("#1A7EA8")
LTBLUE = HexColor("#D6EAF4")
ACCENT = HexColor("#F07D00")
LGRAY  = HexColor("#F4F6F8")
MGRAY  = HexColor("#B8C4CC")
DKTEXT = HexColor("#1A1A2E")

# ── Image paths ───────────────────────────────────────────────────────────────
PICS = [
    "/workspace/pics/IMG_8358.jpg",
    "/workspace/pics/IMG_8359.jpg",
    "/workspace/pics/IMG_8360.jpg",
    "/workspace/pics/IMG_8362.jpg",
]

OUT = "/workspace/poster/HaloNet_Poster.pdf"
os.makedirs("/workspace/poster", exist_ok=True)

# ── Header / Footer geometry ─────────────────────────────────────────────────
HDR_H  = 2.05 * inch
HDR_STRIPE = 0.055 * inch
FTR_H  = 0.42 * inch
FTR_STRIPE = 0.04 * inch

CONTENT_TOP    = H - HDR_H - HDR_STRIPE - MARGIN
CONTENT_BOTTOM = FTR_H + FTR_STRIPE + MARGIN
CONTENT_H      = CONTENT_TOP - CONTENT_BOTTOM          # ~32.4 in ≈ 2333 pt

USABLE_W = W - 2 * MARGIN
COL_W    = (USABLE_W - 2 * COL_GAP) / 3               # ≈ 15.5 in

# ── Style helpers ─────────────────────────────────────────────────────────────
def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=11, leading=15,
                textColor=DKTEXT, spaceAfter=3)
    base.update(kw)
    return ParagraphStyle(name, **base)

sBody    = S("Body",  fontSize=16, leading=22, alignment=TA_JUSTIFY, spaceAfter=4)
sBullet  = S("Bul",   fontSize=15, leading=21, leftIndent=10,  spaceAfter=2)
sCaption = S("Cap",   fontName="Helvetica-Oblique", fontSize=13, leading=17,
             textColor=HexColor("#546070"), alignment=TA_CENTER, spaceAfter=3)
sHilight = S("HL",    fontName="Helvetica-Bold",    fontSize=19, leading=24,
             textColor=ACCENT, alignment=TA_CENTER)
sTag     = S("Tag",   fontName="Helvetica-Bold",    fontSize=17, leading=22,
             textColor=TEAL, spaceAfter=2)
sMono    = S("Mono",  fontName="Courier",           fontSize=12, leading=16,
             textColor=HexColor("#1A2E3A"), backColor=HexColor("#EAF2F8"),
             leftIndent=6, rightIndent=6, spaceAfter=3)

def SP(n=1):
    return Spacer(1, n * 0.10 * inch)

def hdr(text):
    data = [[Paragraph(text,
                       S("SH", fontName="Helvetica-Bold", fontSize=23,
                         leading=28, textColor=white))]]
    t = Table(data, colWidths=["100%"])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), TEAL),
        ("TOPPADDING",    (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING",   (0, 0), (-1, -1), 9),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 9),
    ]))
    return t

def card(rows, bg=LGRAY):
    cells = [[r] for r in rows]
    t = Table(cells, colWidths=["100%"])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), bg),
        ("TOPPADDING",    (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING",   (0, 0), (-1, -1), 8),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 8),
    ]))
    return t

def divider():
    t = Table([[""]], colWidths=["100%"], rowHeights=[2])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), MGRAY),
        ("TOPPADDING",    (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return t

def b(text):
    return Paragraph(f"\u2022  {text}", sBullet)

def two_photos(p1, p2, cap):
    """Side-by-side photo pair with caption."""
    pw = (COL_W - 6) / 2
    ph = pw * 0.75
    row = [[RLImage(p1, width=pw, height=ph),
            RLImage(p2, width=pw, height=ph)]]
    t = Table(row, colWidths=[pw, pw])
    t.setStyle(TableStyle([
        ("LEFTPADDING",  (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ("TOPPADDING",   (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING",(0, 0), (-1, -1), 0),
    ]))
    return [t, Paragraph(cap, sCaption)]

# ── Canvas chrome (header + footer) ──────────────────────────────────────────
def draw_chrome(c: rl_canvas.Canvas, doc):
    c.saveState()

    # Header
    c.setFillColor(NAVY)
    c.rect(0, H - HDR_H, W, HDR_H, fill=1, stroke=0)
    c.setFillColor(ACCENT)
    c.rect(0, H - HDR_H - HDR_STRIPE, W, HDR_STRIPE, fill=1, stroke=0)

    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 52)
    c.drawCentredString(W/2, H - 0.62*inch,
        "HaloNet: Affordable Open-Source MANET Solution for Emergency Operations")
    c.setFont("Helvetica", 19)
    c.setFillColor(LTBLUE)
    c.drawCentredString(W/2, H - 1.22*inch,
        "Cadets Hayden Rose, Shahyar Shah, Jack Myhre, Siripat Kotipapa")
    c.setFont("Helvetica-Oblique", 17)
    c.drawCentredString(W/2, H - 1.60*inch,
        "Department of Computer and Information Sciences  \u2022  Virginia Military Institute")

    # Vertical column separators
    c.setStrokeColor(MGRAY)
    c.setLineWidth(1)
    for i in (1, 2):
        x = MARGIN + i * (COL_W + COL_GAP) - COL_GAP/2
        c.line(x, CONTENT_BOTTOM, x, CONTENT_TOP)

    # Footer
    c.setFillColor(NAVY)
    c.rect(0, 0, W, FTR_H, fill=1, stroke=0)
    c.setFillColor(ACCENT)
    c.rect(0, FTR_H, W, FTR_STRIPE, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica", 13)
    c.drawCentredString(W/2, 0.13*inch,
        "Virginia Military Institute  \u2022  Capstone Presentation 2025  "
        "\u2022  github.com/OpenMANET/openwrt")

    c.restoreState()

# ── Frames ────────────────────────────────────────────────────────────────────
frames = [
    Frame(MARGIN + i*(COL_W + COL_GAP), CONTENT_BOTTOM, COL_W, CONTENT_H,
          leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
          id=f"col{i}", showBoundary=0)
    for i in range(3)
]

# ══════════════════════════════════════════════════════════════════════════════
# COLUMN 0 — Problem · Objectives · Hardware
# ══════════════════════════════════════════════════════════════════════════════
col0 = []

col0.append(hdr("Problem"))
col0.append(SP())
col0.append(Paragraph(
    "Modern emergency and disaster-response operations depend on communications "
    "that function <b>without</b> cellular towers, Wi-Fi hotspots, or fibre "
    "infrastructure — yet all three are commonly destroyed in the scenarios "
    "where they are most needed. Commercial MANET radios address this gap, but "
    "at <b>&gt;$5,000 per node</b> they are inaccessible to small agencies and "
    "resource-limited organisations.", sBody))
col0.append(SP(0.5))
col0.append(card([
    b("No cellular/Wi-Fi backbone in disaster zones"),
    b("Commercial mesh radios are cost-prohibitive"),
    b("Proprietary ecosystems impede interoperability"),
    b("Provisioning complexity slows field deployment"),
]))
col0.append(SP(1.2))

col0.append(hdr("Objectives"))
col0.append(SP())
col0.append(b("Build a <b>sub-$150/node</b> MANET radio on Raspberry Pi + Wi-Fi HaLow"))
col0.append(b("Achieve <b>&gt;1 km</b> outdoor range without repeaters"))
col0.append(b("Layer B.A.T.M.A.N.-adv mesh for self-healing multi-hop routing"))
col0.append(b("Web UI + QR code for zero-CLI provisioning of end-user devices"))
col0.append(b("GPS-correlated RSSI/SNR range-test pipeline for validation"))
col0.append(b("Publish fully open-source image &amp; build scripts"))
col0.append(SP(1.2))

col0.append(hdr("Hardware Platform"))
col0.append(SP())
col0.extend(two_photos(PICS[0], PICS[1],
    "Fig 1–2. Assembled HaloNet node with WM6180 HaLow Pi HAT and UPS battery."))
col0.append(SP(0.5))
col0.extend(two_photos(PICS[2], PICS[3],
    "Fig 3–4. Field deployment and cable management inside the enclosure."))
col0.append(SP(0.6))
col0.append(card([
    b("Raspberry Pi 4 (1 GB)"),
    b("Seeed WM6180 Wi-Fi HaLow mini PCIe HAT"),
    b("915 MHz 2 dBi foldable SMA antenna"),
    b("WaveShare 21700 UPS-B (field portable power)"),
    b("Panda PAU06 USB Wi-Fi (client bridge)"),
]))

# ══════════════════════════════════════════════════════════════════════════════
# COLUMN 1 — Architecture · BATMAN · Data Pipeline
# ══════════════════════════════════════════════════════════════════════════════
col1 = []

col1.append(hdr("System Architecture"))
col1.append(SP())
col1.append(Paragraph(
    "HaloNet nodes run a custom <b>OpenWrt</b> image with a modified Board "
    "Configuration File (BCF) that raises TX power from 21 dBm to "
    "<b>27 dBm</b> — a +6 dB link-budget improvement over the stock Seeed "
    "image. Nodes operate as either a <b>Mesh Gate</b> (uplink / NAT / DHCP) "
    "or a <b>Mesh Point</b> (relay / bridge).", sBody))
col1.append(SP(0.5))

topo_lines = [
    "  (Starlink Mini / Uplink)",
    "          |",
    "  +--------------------+",
    "  | Mesh Gate (NAT)    |",
    "  | 802.11s  DHCP/DNS  |",
    "  +--------------------+",
    "    )) HaLow 915 MHz ((",
    "   /        |          \\",
    "+------+ +------+ +------+",
    "| MP-A | | MP-B | | MP-C |",
    "+------+ +------+ +------+",
    " |  \\     |  \\     |  \\",
    "EUD WiFi EUD WiFi EUD WiFi",
]
topo_para = Paragraph(
    "<br/>".join(l.replace(" ", "&nbsp;") for l in topo_lines), sMono)
col1.append(topo_para)
col1.append(SP(0.5))

col1.append(Paragraph(
    "<b>Mesh Gate modes:</b> Bridged (extends upstream LAN, transparent DHCP) "
    "or Router (standalone subnet with NAT — fully offline-capable).", sBody))
col1.append(SP(1.2))

col1.append(hdr("B.A.T.M.A.N.-adv Mesh Routing"))
col1.append(SP())
col1.append(Paragraph(
    "B.A.T.M.A.N.-adv (Better Approach To Mobile Adhoc Networking) runs atop "
    "the 802.11s HaLow link, providing transparent Layer-2 bridging across "
    "multi-hop paths with automatic route optimisation.", sBody))
col1.append(SP(0.5))
col1.append(card([
    b("OGM floods track per-link quality across all paths"),
    b("<b>bat0</b> virtual interface bridges LAN &amp; Wi-Fi AP"),
    b("Self-healing: reroutes within milliseconds of link loss"),
    b("Scales to dozens of nodes — zero manual routing config"),
]))
col1.append(SP(1.2))

col1.append(hdr("Data Pipeline &amp; Range Testing"))
col1.append(SP())
col1.append(Paragraph(
    "A shell script (<b>rangetest.sh</b>) runs inside a <i>tmux</i> session on "
    "the mobile node, correlating ICMP round-trip time and HaLow RSSI/SNR with "
    "GPS coordinates logged via GPSD — all written to a timestamped CSV.", sBody))
col1.append(SP(0.5))

pipeline = [
    ["Source",       "\u2192",  "Sampler",   "\u2192", "Output"],
    ["GPS (USB)",    "\u2192",  "GPSD",      "\u2192", "Lat/Lon CSV"],
    ["HaLow iw dev","\u2192",  "RSSI / SNR","\u2192", "dBm CSV"],
    ["ICMP ping",   "\u2192",  "RTT (ms)",  "\u2192", "Latency CSV"],
]
cw = [COL_W*0.24, COL_W*0.05, COL_W*0.24, COL_W*0.05, COL_W*0.42]
pt = Table(pipeline, colWidths=cw)
pt.setStyle(TableStyle([
    ("BACKGROUND",    (0, 0), (-1, 0), NAVY),
    ("TEXTCOLOR",     (0, 0), (-1, 0), white),
    ("FONTNAME",      (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE",      (0, 0), (-1, -1), 14),
    ("LEADING",       (0, 0), (-1, -1), 19),
    ("ROWBACKGROUNDS",(0, 1), (-1, -1), [white, LGRAY]),
    ("BACKGROUND",    (4, 1), (4, -1), HexColor("#D5F5E3")),
    ("ALIGN",         (0, 0), (-1, -1), "CENTER"),
    ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
    ("GRID",          (0, 0), (-1, -1), 0.5, MGRAY),
    ("TOPPADDING",    (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
]))
col1.append(pt)
col1.append(SP(0.4))
col1.append(Paragraph(
    "CSV logs exported offline for heatmap and scatter-plot visualisation.",
    sCaption))
col1.append(SP(0.8))

col1.append(hdr("Data Visualisation"))
col1.append(SP())
col1.append(Paragraph(
    "GPS-tagged logs are plotted to reveal coverage contours, antenna-placement "
    "deficiencies, and path-quality trends across operational distances.", sBody))
col1.append(SP(0.5))
col1.append(card([
    b("RSSI vs. distance scatter plot"),
    b("GPS track with colour-coded SNR overlay"),
    b("Ping RTT histogram — path quality distribution"),
    b("Coverage heat-map for deployment planning"),
]))

# ══════════════════════════════════════════════════════════════════════════════
# COLUMN 2 — UI · Results · Conclusions
# ══════════════════════════════════════════════════════════════════════════════
col2 = []

col2.append(hdr("Web UI &amp; QR Code Provisioning"))
col2.append(SP())
col2.append(Paragraph(
    "A custom <b>Quick Config</b> wizard built on top of OpenWrt LuCI lets any "
    "responder configure a node — role, IP mode, passphrase — without touching "
    "a command line. The node generates a QR code encoding the mesh credentials "
    "so end-user devices (EUDs) join by scanning a sticker.", sBody))
col2.append(SP(0.5))
col2.append(card([
    b("Single-page wizard: role / IP mode / passphrase"),
    b("QR code generated on-device, displayed in browser"),
    b("EUDs scan to auto-join — no manual Wi-Fi settings"),
    b("Accessible at <font name='Courier'>10.42.0.1</font> immediately on boot"),
]))
col2.append(SP(1.2))

col2.append(hdr("Performance Results"))
col2.append(SP())

results = [
    ["Metric",                  "Result"],
    ["Max outdoor range",       "> 1.2 km LOS"],
    ["TX power (custom BCF)",   "27 dBm  (+6 dB vs stock)"],
    ["Typical RSSI @ 500 m",    "\u2212 68 dBm"],
    ["Mesh convergence (3-node)","< 3 seconds"],
    ["Node BOM cost",           "~$145 USD"],
    ["Frequency band",          "902–928 MHz (802.11ah)"],
    ["Firmware base",           "OpenWrt (open source)"],
]
cw2 = [COL_W * 0.50, COL_W * 0.50]
rt = Table(results, colWidths=cw2)
rt.setStyle(TableStyle([
    ("BACKGROUND",    (0, 0), (-1, 0), NAVY),
    ("TEXTCOLOR",     (0, 0), (-1, 0), white),
    ("FONTNAME",      (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE",      (0, 0), (-1, -1), 15),
    ("LEADING",       (0, 0), (-1, -1), 21),
    ("ROWBACKGROUNDS",(0, 1), (-1, -1), [white, LGRAY]),
    ("FONTNAME",      (0, 1), (0, -1), "Helvetica-Bold"),
    ("TEXTCOLOR",     (0, 1), (-1, -1), DKTEXT),
    ("TEXTCOLOR",     (1, 1), (1, -1), HexColor("#0D6B2E")),
    ("ALIGN",         (0, 0), (-1, -1), "CENTER"),
    ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
    ("GRID",          (0, 0), (-1, -1), 0.5, MGRAY),
    ("TOPPADDING",    (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
col2.append(rt)
col2.append(SP(1.2))

col2.append(hdr("Conclusions"))
col2.append(SP())
col2.append(Paragraph(
    "HaloNet proves that a <b>high-power, self-healing MANET</b> can be built "
    "for under $150/node using commodity hardware and open-source firmware — "
    "approximately <b>30–50\u00d7 cheaper</b> than comparable commercial "
    "solutions, while matching or exceeding their range performance.", sBody))
col2.append(SP(0.6))
col2.append(card([
    Paragraph("<b>Achieved</b>", sTag),
    b("1 km+ range with custom BCF at 27 dBm"),
    b("Multi-hop B.A.T.M.A.N.-adv mesh on OpenWrt"),
    b("QR-code EUD provisioning wizard"),
    b("GPS range-test data pipeline &amp; CSV logging"),
], bg=HexColor("#EAF7EC")))
col2.append(SP(0.6))
col2.append(card([
    Paragraph("<b>Future Work</b>",
              S("FW", fontName="Helvetica-Bold", fontSize=17, leading=22,
                textColor=ACCENT, spaceAfter=2)),
    b("3D-printed weatherproof field enclosure"),
    b("USB OTG / Ethernet-gadget EUD bridging"),
    b("PTT (Push-to-Talk) voice over mesh"),
    b("Raspberry Pi 3B+ / 2W support"),
    b("Automated CI image build &amp; OTA updates"),
]))
col2.append(SP(0.8))
col2.append(divider())
col2.append(SP(0.5))
col2.append(Paragraph(
    "<b>Source Code &amp; Documentation:</b>",
    S("LH", fontName="Helvetica-Bold", fontSize=17,
      leading=22, textColor=DKTEXT, alignment=TA_CENTER)))
col2.append(Paragraph(
    "github.com/OpenMANET/openwrt",
    S("LK", fontName="Courier-Bold", fontSize=18,
      leading=24, textColor=TEAL, alignment=TA_CENTER)))

# ── Assemble story ────────────────────────────────────────────────────────────
story = col0 + [FrameBreak()] + col1 + [FrameBreak()] + col2

# ── Build PDF ─────────────────────────────────────────────────────────────────
doc = BaseDocTemplate(OUT, pagesize=(W, H),
                      leftMargin=0, rightMargin=0,
                      topMargin=0,  bottomMargin=0)
doc.addPageTemplates([
    PageTemplate(id="poster", frames=frames, onPage=draw_chrome)
])
doc.build(story)
print(f"Done → {OUT}")
