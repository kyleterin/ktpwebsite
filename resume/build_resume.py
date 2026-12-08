"""Rebuild Kyle-Terin Phillip's resume: no VIP names, no education, caliber-led."""
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.platypus.flowables import HRFlowable

OUT = sys.argv[1]
ORANGE = HexColor("#C2570C")
INK = HexColor("#111114")
MUTED = HexColor("#555560")

name = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=24, leading=27, textColor=INK)
role = ParagraphStyle("role", fontName="Helvetica", fontSize=11.5, leading=15, textColor=ORANGE, spaceBefore=2)
contact = ParagraphStyle("contact", fontName="Helvetica", fontSize=9, leading=12, textColor=MUTED, spaceBefore=4)
h = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=ORANGE, spaceBefore=11, spaceAfter=4)
body = ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13, textColor=INK)
job = ParagraphStyle("job", fontName="Helvetica-Bold", fontSize=9.5, leading=12.5, textColor=INK, spaceBefore=5)
meta = ParagraphStyle("meta", fontName="Helvetica-Oblique", fontSize=8.8, leading=11.5, textColor=MUTED)
desc = ParagraphStyle("desc", fontName="Helvetica", fontSize=9, leading=12, textColor=MUTED)
bullet = ParagraphStyle("bullet", parent=body, fontSize=9, leading=12.3, leftIndent=9, firstLineIndent=-9)

DOT = " &#183; "


def section(title):
    return Paragraph(title.upper(), h)


def bullets(items):
    return [Paragraph("&#8226; " + i, bullet) for i in items]


story = [
    Paragraph("KYLE-TERIN PHILLIP", name),
    Paragraph("Production Coordinator &amp; High-Profile Client Assistant", role),
    Paragraph(DOT.join(["Las Vegas, Nevada", "kyle.terin@gmail.com", "702-683-7082",
                        "Instagram @kyleterin", "ktpwebsite.pages.dev"]), contact),
    Spacer(1, 7),
    HRFlowable(width="100%", thickness=1.2, color=ORANGE, spaceAfter=0),

    section("Summary"),
    Paragraph(
        "Production coordinator and high-profile client assistant with over three years in entertainment "
        "operations across stadium tours, Las Vegas residencies, festivals, aircraft unveilings and flagship "
        "corporate conferences. Trusted with direct, discreet support for multi-platinum headlining artists, a "
        "billionaire tech founder and Fortune 500 executive leadership, a global company's founder and CEO, and "
        "FIFA/CONMEBOL officials. Proven in VIP logistics, artist "
        "relations, brand activations and on-site problem-solving for events with over 500,000 attendees.",
        body),

    section("High-Profile Client Support"),
    *bullets([
        "<b>Multi-platinum headlining artists</b> &#8212; on-site needs, transport and backstage requests "
        "across Las Vegas residencies and arena shows",
        "<b>Billionaire tech founder &amp; Fortune 500 C-suite</b> &#8212; VIP movements, show flow and "
        "executive-facing production at a flagship global conference",
        "<b>Founder &amp; CEO of a global workplace-equality company</b> &#8212; CEO assistant and assistant "
        "coordinator at AWS re:Invent and CES",
        "<b>FIFA / CONMEBOL leadership</b> &#8212; lead driver and VIP transport for international "
        "football officials during Copa Am&#233;rica",
        "<b>Global tech-brand VIPs</b> &#8212; core-team VIP personal assistant at CES",
    ]),

    section("Core Expertise"),
    Paragraph(DOT.join([
        "High-Profile Client Support", "Executive &amp; Artist Relations", "VIP Logistics",
        "Experiential &amp; Brand Activations", "Brand Partnerships", "Tour &amp; Production Management",
        "Transportation Coordination", "Crisis Resolution", "Discretion",
    ]), body),

    # Newest work goes here. When a booked gig is done, leave it here until it is pushed
    # out by newer ones, then move it into its category section below.
    section("Recent &amp; Upcoming"),
    *bullets([
        "The Female Quotient at CES 2027 &#8212; Assistant Coordinator &amp; CEO Assistant, Jan 2027",
        "Countdown NYE (Insomniac, NOS Event Center, San Bernardino) &#8212; Production Runner, "
        "Dec 31, 2026 &#8211; Jan 1, 2027",
        "Riot Games at the Los Angeles Zoo &#8212; Production Assistant, Dec 16, 2026",
        "Creed &#8220;Creedmas&#8221; (BleauLive Theater, Fontainebleau) &#8212; Production Runner, Dec 2026",
        "The Female Quotient at AWS re:Invent &#8212; Assistant Coordinator &amp; CEO Assistant, 2026",
        "Latin Grammys (MGM Grand Garden Arena) &#8212; Production Team Assistant, Nov 2026",
        "SyberJet World &#8212; SJ36 aircraft unveiling at NBAA-BACE (Henderson Executive Airport) &#8212; "
        "Producer's Assistant, Oct 2026",
    ]),

    section("Selected Major Productions"),
]

majors = [
    ("New Kids On The Block Residency &#8212; Las Vegas, NV", "Production Assistant / Runner | 2025&#8211;2026 (Ongoing)",
     "Directly assist members of the multi-platinum headlining group with on-site needs, transport coordination "
     "and backstage requests, alongside daily show operations and VIP logistics."),
    ("Oracle AI World (formerly Oracle CloudWorld) &#8212; Las Vegas, NV (INVNT)", "Production Coordinator | 2024&#8211;2026",
     "Direct support to the company's billionaire co-founder and Fortune 500 executive leadership, coordinating "
     "VIP movements, show flows and executive-facing production for the flagship conference."),
    ("Pitbull Residency &#8212; BleuLive Theater, Las Vegas, NV", "Production Runner / Production Assistant | Nov 2024 &#8211; Present",
     "Primary point of contact for artist needs during an ongoing 100+ show residency at a 3,800-seat venue."),
    ("Bruno Mars NYE &#8212; T-Mobile Arena, Las Vegas, NV", "Coordination Assistant | Dec 2025",
     "VIP logistics and coordination for a high-profile New Year's Eve performance at a 20,000-seat arena."),
    ("Beyonc&#233;: COWBOY CARTER TOUR &#8212; Allegiant Stadium, Las Vegas, NV", "Production Runner | Jul 27, 2025",
     "Backstage logistics for a stadium concert with a capacity of over 65,000."),
    ("Chris Brown &amp; Usher: THE R&amp;B TOUR &#8212; Allegiant Stadium, Las Vegas, NV", "Production Runner | Sep 5, 6 &amp; 18, 2026",
     "Backstage production support across both stadium weekends of the co-headlining tour, capacity over 65,000."),
]
for title, m, d in majors:
    story.append(KeepTogether([Paragraph(title, job), Paragraph(m, meta), Paragraph(d, desc)]))

story += [
    section("Artist Residencies &amp; Tours"),
    *bullets([
        "Kendrick Lamar &#8220;The Pop Out&#8221; &#8212; Lead Production Assistant, May&#8211;Jun 2025 (Allegiant Stadium, 65,000+ cap.)",
        "Kali Uchis &#8212; Production Assistant, Aug 2026",
        "Rob Thomas &#8212; Production Assistant, 2025",
        "Pitbull (Fontainebleau) &#8212; Production Runner / PA, Sep 2025",
        "Tears for Fears (Fontainebleau) &#8212; Production Runner, Oct 2025",
        "Duran Duran" + DOT + "Jennifer Hudson" + DOT + "Derek Hough (BleuLive Theater) &#8212; Production Runner, Dec 2024",
        "Shania Twain (Planet Hollywood) &#8212; Production Runner, Apr 2024",
    ]),
    section("Stadium &amp; Arena Productions"),
    *bullets([
        "DWTS CON (Acrisure Arena, Palm Desert) &#8212; Artist Party Assistant, 2026",
        "Hard Summer Music Festival (SoFi Stadium) &#8212; Production Runner, Aug 2025 (50,000+ daily attendees)",
        "iHeartRadio Music Festival &#8212; Core Team Production Assistant, Sep 2024 &amp; 2025",
        "Post Malone" + DOT + "Coldplay (Allegiant Stadium) &#8212; Production Runner, 2025",
        "Crypto.com Arena, Los Angeles &#8212; Hospitality / Production Runner, Jun 2024 &#8211; Present "
        "(NBA playoffs, NHL finals, The Weeknd, Drake)",
    ]),
    section("Concert Series &amp; Festivals"),
    *bullets([
        "A$AP Rocky &#8212; Artist Party Assistant, Jun 2026",
        "EDC 2025 (Insomniac) &#8212; Artist / VIP Transport, May 2025",
        "Brantley Gilbert &#8220;Tattoos Tour&#8221; &#8212; Production Runner, Jul 2025",
        "Alabama Shakes Reunion Show &#8212; Production Runner, Aug 2025",
        "Toto with Men at Work (Fontainebleau) &#8212; Production Runner, Aug 2025",
        "Dispatch (The Chelsea, Cosmopolitan) &#8212; Production Assistant, Jul 2025",
        "Dogstar (Fontainebleau) &#8212; Production Runner, Apr 2025",
        "Wu-Tang Clan" + DOT + "Tems &#8212; Production Runner / Assistant, Sep 2024 (Virgin Theater)",
        "Porter Robinson" + DOT + "XG &#8212; Production Runner / Assistant, Oct 2024 (Virgin Theater)",
        "Lainey Wilson &#8212; Production Runner / Assistant, Dec 2023 (Virgin Theater)",
    ]),
    section("Corporate, Brand &amp; Sporting Events"),
    *bullets([
        "AKJOHNSTON &#8212; Operations &amp; Asset Logistics Specialist, 2026&#8211;Present (equipment tracking, staging, resource deployment)",
        "NicVans &#215; Dove Men @ LIV Beach &#8212; Production Assistant, Aug 2026",
        "CES 2026 (Marriott Media) &#8212; Production Assistant, Jan 2026",
        "Samsung CES (INVNT) &#8212; Core Team VIP Personal Assistant, Jan 2025",
        "UC Irvine Campaign Finale (INVNT) &#8212; Assistant Production Manager / PA, Oct 2025",
        "Douglas Elliman Real Estate Conference 2025 (Wynn) &#8212; Production Assistant / VIP Logistics",
        "Jack's Garage &#215; McLaren &#8212; F1 Las Vegas &#8212; Production Assistant, 2025",
        "21st Century Fox Holiday Party 2025 &#8212; Production Assistant / Event Operations",
        "CONMEBOL Copa Am&#233;rica &#8212; VIP / Medical Transportation Coordinator, Jun&#8211;Jul 2024 "
        "(lead driver for FIFA/CONMEBOL leadership)",
    ]),
    section("Venue Expertise"),
    Paragraph(DOT.join(["Allegiant Stadium", "SoFi Stadium", "Crypto.com Arena", "Fontainebleau", "Cosmopolitan",
                        "BleuLive Theater", "T-Mobile Arena", "Virgin Theater", "Wynn Las Vegas"]), body),
    section("Certifications"),
    Paragraph("First Aid &amp; CPR Certified", body),
]

doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.7 * inch, rightMargin=0.7 * inch,
                        topMargin=0.6 * inch, bottomMargin=0.6 * inch,
                        title="Kyle-Terin Phillip — Resume", author="Kyle-Terin Phillip")
doc.build(story)
print("wrote", OUT)
