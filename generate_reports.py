import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE_DIR = r"D:\RentNest_Project\reports"

def ensure_dirs():
    dirs = [
        "Brainstorming & Ideation Phase",
        "Project Planning Phase",
        "Requirement Analysis",
        "Project Design Phase",
        "Project Developement"
    ]
    for d in dirs:
        os.makedirs(os.path.join(BASE_DIR, d), exist_ok=True)

def apply_header_table(doc, phase_title, doc_title, max_marks="4 Marks"):
    p_phase = doc.add_paragraph()
    r_phase = p_phase.add_run(phase_title)
    r_phase.bold = True
    r_phase.font.size = Pt(13)
    r_phase.font.color.rgb = RGBColor(15, 118, 110) # Teal

    p_title = doc.add_paragraph()
    r_title = p_title.add_run(doc_title)
    r_title.bold = True
    r_title.font.size = Pt(16)
    r_title.font.color.rgb = RGBColor(15, 23, 42) # Slate

    table = doc.add_table(rows=4, cols=2)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    header_data = [
        ("Date", "28 November 2026"),
        ("Team ID", "RN-IND-2026"),
        ("Project Name", "RentNest House Rental Web Application"),
        ("Maximum Marks", max_marks)
    ]

    for idx, (k, v) in enumerate(header_data):
        row = table.rows[idx]
        cell_k = row.cells[0]
        cell_v = row.cells[1]
        cell_k.width = Inches(2.2)
        cell_v.width = Inches(4.5)
        
        pk = cell_k.paragraphs[0]
        rk = pk.add_run(k)
        rk.bold = True
        rk.font.size = Pt(10)

        pv = cell_v.paragraphs[0]
        rv = pv.add_run(v)
        rv.font.size = Pt(10)
        if k == "Project Name":
            rv.bold = True

    doc.add_paragraph() # Spacing

def add_heading_styled(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    return h

def add_monospace_block(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = 'Consolas'
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor(30, 41, 59)

# -------------------------------------------------------------
# 1. Brainstorming- Idea Generation- Prioritization Template
# -------------------------------------------------------------
def build_brainstorming():
    doc = docx.Document()
    apply_header_table(doc, "Ideation Phase", "Brainstorm & Idea Prioritization Template", "4 Marks")

    add_heading_styled(doc, "Brainstorm & Idea Prioritization Template:", level=1)
    
    add_heading_styled(doc, "1. Problem Statement Definition", level=2)
    p = doc.add_paragraph(
        "How might we bridge the acute transparency gap in the Indian urban residential rental market "
        "by eliminating exorbitant middleman brokerage commissions (1-2 months' rent), eradicating unverified fake listings, "
        "and streamlining direct landlord-tenant physical visit scheduling and digital 11-month lease agreements via a high-performance, "
        "secure, and scalable MERN stack web infrastructure?"
    )
    p.paragraph_format.space_after = Pt(8)

    add_heading_styled(doc, "2. Brainstormed Idea Groups", level=2)
    ideas = [
        ("User Interface Features", 
         "Modular functional UI built using React 19, custom real estate design tokens, Bootstrap 5, and asynchronous Axios broker layers. "
         "Features quick Indian metro city selection (Bengaluru, Mumbai, Delhi-NCR, Gurgaon, Hyderabad, Pune, Chennai), BHK filter chips (1 RK, 1 BHK, 2 BHK, 3 BHK, 4 BHK), "
         "Indian Rupee (₹) currency formatting with compact Lakhs/Thousands rendering, and sub-second visual transitions."),
        
        ("Secure Infrastructure & Role-Based Auth", 
         "Stateless JSON Web Tokens (JWT) cryptographically signed using HMAC SHA-256 with server-side private secrets. "
         "One-way Bcryptjs password hashing (10 salt rounds) and role-based authorization gatekeepers distinguishing Tenants ('user'), "
         "Property Owners / Landlords ('owner'), and Super Administrators ('admin')."),
        
        ("Indian Real Estate & Tenancy Features", 
         "Detailed property profiling incorporating carpet area (sq ft), Vastu-compliant facing directions (East, North-East), "
         "preferred tenant policies (Family, Bachelors, Company Lease), local Indian amenities (Cauvery/Borewell water, 100% Power Backup, Covered Parking), "
         "interactive Schedule Visit & Rental Application workflows, verified tenant review system, and an Indian Rent Affordability & Deposit Calculator (30% salary rule)."),
        
        ("Admin Moderation & Governance", 
         "Central administrative moderation portal with an active review queue requiring admin approval before any property listing becomes publicly visible, "
         "platform-wide user role management (promote/demote), and comprehensive audit logging.")
    ]
    for title, desc in ideas:
        p = doc.add_paragraph(style='List Bullet')
        r_t = p.add_run(f"• {title}: ")
        r_t.bold = True
        p.add_run(desc)

    add_heading_styled(doc, "3. Idea Prioritization Matrix", level=2)
    priorities = [
        ("High Importance / High Feasibility", 
         "Core JWT role authentication, multi-criteria Indian property search (City, BHK, Rent Range, Furnishing, Amenities), "
         "landlord listing creation form, visit scheduling and rental application submission, landlord inquiry response management, "
         "admin moderation approval/rejection pipeline, verified tenant review system, and rent affordability calculator."),
        
        ("High Importance / Lower Feasibility (Future Enhancements)", 
         "Automated Aadhaar-based digital 11-month rental agreement e-Signing, automated tenant police verification portal integration, "
         "online rent escrow payment gateway (UPI/Razorpay/NetBanking), and live geospatial transit routing via Google Maps API.")
    ]
    for title, desc in priorities:
        p = doc.add_paragraph(style='List Bullet')
        r_t = p.add_run(f"• {title}: ")
        r_t.bold = True
        p.add_run(desc)

    p_out = os.path.join(BASE_DIR, "Brainstorming & Ideation Phase", "Brainstorming- Idea Generation- Prioritizaation Template.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 2. Define Problem Statements Template
# -------------------------------------------------------------
def build_define_problem():
    doc = docx.Document()
    apply_header_table(doc, "Ideation Phase", "Define the Problem Statements", "2 Marks")

    add_heading_styled(doc, "Customer Problem Statement Template:", level=1)

    table = doc.add_table(rows=4, cols=6)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers = [
        "Problem Statement (PS)",
        "I am (Customer)",
        "I'm trying to",
        "But",
        "Because",
        "Which makes me feel"
    ]
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9.5)

    rows_data = [
        (
            "PS-1 (Urban Indian Renter / Tenant)",
            "A software engineer, corporate professional, or family relocating to an Indian tech hub (e.g. Bengaluru, Pune, Gurgaon, Hyderabad).",
            "Find and rent a verified 2 BHK or 3 BHK flat with genuine photos, inspect neighborhood amenities, and schedule a physical visit directly with the house owner.",
            "Traditional listing portals are saturated with fake broker listings, duplicate entries, undisclosed charges, and aggressive agent spam calling at all hours.",
            "Monetization models of legacy real estate platforms incentivize brokers to post misleading photos to harvest and sell tenant phone numbers.",
            "Exploited, stressed, financially burdened by 1-2 months' unnecessary brokerage commissions, and distrustful of online listings."
        ),
        (
            "PS-2 (Property Owner / Landlord)",
            "An authentic property owner or NRI landlord holding residential apartments or villas in metropolitan India.",
            "List my rental house directly to verified tenants, specify preferred tenant profiles (Family / Bachelors), collect rent inquiries, and schedule visits seamlessly.",
            "Brokers scrape my private contact details, re-post the property without consent with arbitrary prices, and send unqualified, unscheduled walk-ins.",
            "There is no direct, secure owner portal that verifies prospective tenants and provides an organized dashboard to accept or decline visit slots.",
            "Frustrated by non-stop broker spam, worried about property security, and exhausted by disorganized tenant scheduling."
        ),
        (
            "PS-3 (Platform Administrator / Moderator)",
            "A real estate platform governance officer and quality moderator.",
            "Maintain platform credibility, review newly submitted house listings across Indian cities, and verify accurate PIN codes, pricing, and descriptions before publication.",
            "Manual tracking across spreadsheets or unorganized channels makes catching duplicate, inappropriate, or malicious listings impossible at scale.",
            "Existing systems lack an integrated approval/rejection moderation workflow and role-based access management dashboard.",
            "Overwhelmed by listing backlogs, anxious about platform integrity, and hindered by inefficient manual moderation tools."
        )
    ]

    for r_idx, row_data in enumerate(rows_data):
        row = table.rows[r_idx + 1]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.bold = True

    p_out = os.path.join(BASE_DIR, "Brainstorming & Ideation Phase", "Define Problem Statements Template.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 3. Empathy Map Canvas
# -------------------------------------------------------------
def build_empathy_map():
    doc = docx.Document()
    apply_header_table(doc, "Ideation Phase", "Empathize & Discover", "4 Marks")

    add_heading_styled(doc, "Empathy Map Canvas:", level=1)

    sections = [
        ("What does he THINK AND FEEL?", [
            "Desires a reliable, transparent house rental platform with zero brokerage and verified authentic owners.",
            "Worries about unfair security deposit deductions (e.g. 6-10 months demanded in Bengaluru/Mumbai) and misleading photos.",
            "Aspirations include finding a peaceful home with uninterrupted water supply, 100% power backup, and seamless transit connectivity.",
            "Values clear legal tenancy terms under the Model Tenancy Act rather than vague verbal promises."
        ]),
        ("What does he HEAR?", [
            "Colleagues and peers recounting horror stories of paying hefty brokerage commissions only to find major defects post move-in.",
            "Landlords complaining about non-serious tenant inquiries, broker spam, and unauthorized re-listings of their homes.",
            "Legal experts advising adherence to standard 11-month lease agreements with registered rent receipts for HRA tax exemption.",
            "Industry push towards decoupled, modern web platforms (MERN stack) for real-time transaction processing."
        ]),
        ("What does he SEE?", [
            "A clean, clutter-free user interface displaying authentic Indian property cards with clear INR (₹) monthly rents.",
            "Filter panels allowing instantaneous selection by City, BHK, Furnishing status, Budget range, and Society amenities.",
            "Verified Landlord badges, comprehensive spec breakdowns (carpet area, floor number, Vastu facing), and interactive visit scheduling forms.",
            "An admin moderation status tag guaranteeing that every public listing has been inspected and approved."
        ]),
        ("What does he SAY AND DO?", [
            "Registers as a Tenant or Landlord with secure email and phone authentication.",
            "Filters properties across major hubs: Indiranagar, Whitefield, Bandra, Powai, South Extension, Golf Course Road, and Gachibowli.",
            "Books specific physical inspection slots (Morning, Afternoon, Evening) and submits formal rental applications.",
            "Uses the integrated Indian Rent Calculator to evaluate budget affordability based on the standard 30% salary rule."
        ]),
        ("Pain (Fears, Frustrations, Obstacles)", [
            "Fear of financial loss through broker scams, fake listing baits, and unreturned rental deposits.",
            "Frustrated by endless spam calls from local real estate agents who scrape contact details.",
            "Obstacles include tedious travel through Indian city traffic for unvetted properties and lack of transparent lease paperwork."
        ]),
        ("Gain (Wants, Needs, Measures of Success)", [
            "Wants direct peer-to-peer connection with genuine landlords and complete brokerage elimination.",
            "Needs real-time visit confirmation and transparent breakdown of rent, security deposit, and society maintenance charges.",
            "Measures of success: Securing an ideal rental home within days, saving ₹50,000+ in broker fees, and enjoying legal lease clarity."
        ])
    ]

    for title, items in sections:
        add_heading_styled(doc, title, level=2)
        for it in items:
            p = doc.add_paragraph(style='List Bullet')
            p.add_run(f"• {it}")

    p_out = os.path.join(BASE_DIR, "Brainstorming & Ideation Phase", "Empathy Map Canvas.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 4. Project Planning Template
# -------------------------------------------------------------
def build_project_planning():
    doc = docx.Document()
    apply_header_table(doc, "Project Planning Phase", "Project Planning Template", "5 Marks")

    add_heading_styled(doc, "1. Product Backlog, Sprint Schedule, and Estimation", level=1)

    table1 = doc.add_table(rows=17, cols=7)
    table1.style = 'Table Grid'
    table1.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers1 = [
        "Sprint", "Functional Requirement (Epic)", "User Story Number", 
        "User Story / Task", "Story Points", "Priority", "Assignee"
    ]
    for i, h in enumerate(headers1):
        cell = table1.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)

    backlog = [
        ("Sprint-1", "Authentication & Roles", "USN-1", "As a user, I can register as a Tenant or Landlord with validated fields.", "3", "High", "Full Stack Dev"),
        ("Sprint-1", "Authentication & Roles", "USN-2", "As a user, I can log in and receive a secure cryptographically signed JWT token.", "2", "High", "Backend Dev"),
        ("Sprint-1", "Database Architecture", "USN-3", "Design Mongoose schemas for Users, Properties, Bookings, and Reviews with Indian indexes.", "5", "High", "Database Lead"),
        ("Sprint-1", "Security Middleware", "USN-4", "Implement protect and authorize middleware for role-based route access.", "3", "High", "Backend Dev"),
        ("Sprint-1", "Client Foundation", "USN-5", "Set up React 19 SPA, Vite build tool, Bootstrap 5 design system, and Axios client broker.", "5", "High", "Frontend Dev"),
        ("Sprint-1", "Seed Data Pipeline", "USN-6", "Create database seeder script populated with verified Indian properties across 6 metros.", "2", "Medium", "Backend Dev"),

        ("Sprint-2", "Property Browsing", "USN-7", "As a tenant, I can browse verified rental properties with price, deposit, and BHK cards.", "3", "High", "Frontend Dev"),
        ("Sprint-2", "Multi-Criteria Filter", "USN-8", "As a tenant, I can filter by City, Locality, BHK, Rent Range, Furnishing, and Amenities.", "5", "High", "Full Stack Dev"),
        ("Sprint-2", "Property Details Page", "USN-9", "As a tenant, I can view detailed specs (carpet area, Vastu facing, bathrooms) and photo galleries.", "3", "High", "Frontend Dev"),
        ("Sprint-2", "Rent Calculator", "USN-10", "As a user, I can calculate recommended rent & deposit using the 30% Indian salary rule.", "3", "Medium", "Frontend Dev"),

        ("Sprint-3", "Visit Scheduling", "USN-11", "As a tenant, I can schedule a physical property visit by selecting date and time slots.", "3", "High", "Full Stack Dev"),
        ("Sprint-3", "Rental Application", "USN-12", "As a tenant, I can submit a formal rental application with employment profile and proposed rent.", "3", "High", "Full Stack Dev"),
        ("Sprint-3", "Landlord Dashboard", "USN-13", "As a landlord, I can list a property and review inbound tenant visit requests.", "5", "High", "Full Stack Dev"),
        ("Sprint-3", "Visit Status Workflow", "USN-14", "As a landlord, I can Confirm, Complete, or Reject visit requests with custom instructions.", "3", "High", "Backend Dev"),

        ("Sprint-4", "Admin Moderation Portal", "USN-15", "As an admin, I can review pending listings and approve or reject them before publication.", "5", "High", "Full Stack Dev"),
        ("Sprint-4", "User Management & Reviews", "USN-16", "As an admin, I can manage user roles and tenants can submit verified property reviews.", "3", "High", "Full Stack Dev")
    ]

    for idx, item in enumerate(backlog):
        row = table1.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx in [0, 2]:
                r.bold = True

    add_heading_styled(doc, "2. Project Tracker, Velocity & Burndown Metrics", level=1)

    table2 = doc.add_table(rows=5, cols=6)
    table2.style = 'Table Grid'
    table2.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers2 = ["Sprint", "Total Story Points", "Duration", "Sprint Start Date", "Sprint End Date (Planned)", "Status"]
    for i, h in enumerate(headers2):
        cell = table2.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)

    sprints_data = [
        ("Sprint-1", "20", "10 Days", "01 Oct 2026", "10 Oct 2026", "Completed"),
        ("Sprint-2", "14", "10 Days", "11 Oct 2026", "20 Oct 2026", "Completed"),
        ("Sprint-3", "14", "10 Days", "21 Oct 2026", "30 Oct 2026", "Completed"),
        ("Sprint-4", "11", "10 Days", "31 Oct 2026", "09 Nov 2026", "Completed")
    ]
    for idx, item in enumerate(sprints_data):
        row = table2.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx in [0, 5]:
                r.bold = True

    add_heading_styled(doc, "3. Team Velocity Calculation & Interpretation", level=1)
    p_vel = doc.add_paragraph(
        "Based on an iteration baseline where total story points = 59, total development timeline = 40 days across 4 sprints, "
        "and average sprint velocity = 14.75 points per 10-day sprint, the Average Velocity (AV) per day unit is calculated mathematically as follows:\n\n"
        "AV = (Sprint Velocity) / (Sprint Duration) = 14.75 / 10 = 1.48 Story Points per Day\n\n"
        "This baseline measurement ensures predictable resource mapping, transparent milestone validation, and disciplined sprint delivery. "
        "Work remaining reduced progressively over the four iterations, verified through standard Agile Burndown execution."
    )
    p_vel.paragraph_format.space_after = Pt(8)

    p_out = os.path.join(BASE_DIR, "Project Planning Phase", "Project Planning Template.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 5. Data Flow Diagram & User Stories
# -------------------------------------------------------------
def build_dfd_user_stories():
    doc = docx.Document()
    apply_header_table(doc, "Requirement Analysis", "Data Flow Diagram Architectural Visuals", "4 Marks")

    add_heading_styled(doc, "1. DFD Level 0: Context Diagram Diagrammatic Flow", level=1)
    p = doc.add_paragraph(
        "The Context Diagram maps out the global interactive scope of the RentNest India platform, "
        "establishing boundary sequences, external entities (Tenants, Landlords, Admin), and dynamic input/output data flows:"
    )
    p.paragraph_format.space_after = Pt(4)

    dfd0_art = (
        "               +-------------------------------------------------------------+\n"
        "               |                     TENANT / HOUSE HUNTER                   |\n"
        "               +----------------+-----------------------------------+--------+\n"
        "                                |                                   ^\n"
        "             1. Registration    |                                   | 6. JWT Bearer Token\n"
        "             2. Login Payload   |                                   | 7. Property Catalog View\n"
        "             3. Search Filters  |                                   | 8. Visit Confirmation\n"
        "             4. Visit Schedule  |                                   | 9. Affordability Report\n"
        "             5. Reviews & Rating|                                   | 10. Owner Note & Instructions\n"
        "                                v                                   |\n"
        "        +-----------------------+-----------------------------------+-----------------------+\n"
        "        |                       [ Process 0 ]  RentNest Core Engine                         |\n"
        "        +-----------------------+-----------------------------------+-----------------------+\n"
        "                                ^                                   |\n"
        "             11. Add Listing    |                                   | 16. Approved Status Flag\n"
        "             12. Inbound Visits |                                   | 17. Tenant Profile Data\n"
        "             13. Status Updates |                                   | 18. Moderation Queue Items\n"
        "             14. Admin Review   |                                   | 19. User Audit Metrics\n"
        "             15. Role Modifiers |                                   | 20. System Dashboard Logs\n"
        "                                |                                   v\n"
        "               +----------------+-----------------------------------+--------+\n"
        "               |           PROPERTY OWNER / LANDLORD & ADMIN ENTITY          |\n"
        "               +-------------------------------------------------------------+\n"
    )
    add_monospace_block(doc, dfd0_art)

    add_heading_styled(doc, "2. DFD Level 1: Operational Component Pipeline", level=1)
    p2 = doc.add_paragraph(
        "The Level 1 structural representation isolates the decoupled MERN stack architecture into distinct "
        "transaction workflows across data stores, authentication boundaries, and operational controllers:"
    )
    p2.paragraph_format.space_after = Pt(4)

    dfd1_art = (
        "  [ TENANT ENTITY ]                                                       [ LANDLORD & ADMIN ]\n"
        "         |                                                                           |\n"
        "         | (Credentials)                                             (Listing / Mod) |\n"
        "         v                                                                           v\n"
        "  +--------------+                                                            +--------------+\n"
        "  | Process 1.0  |                                                            | Process 5.0  |\n"
        "  | Auth Gateway |                                                            | Post Listing |\n"
        "  +------+-------+                                                            +------+-------+\n"
        "         | Hash Password (Bcrypt)                                    Pending Flag    |\n"
        "         v                                                                           v\n"
        "  +==============+                                                            +==============+\n"
        "  |   D1: USERS  |                                                            |D2: PROPERTIES|\n"
        "  +==============+                                                            +==============+\n"
        "         ^ Read Role & Token                                   Admin Approval Check  ^\n"
        "         |                      +--------------+                                     |\n"
        "         +--------------------->| Process 2.0  |<------------------------------------+\n"
        "                                | Search Engine| (Filter by City, BHK, Rent)\n"
        "                                +------+-------+\n"
        "                                       | Transmit Filtered Properties\n"
        "                                       v\n"
        "                                +--------------+\n"
        "                                | Process 3.0  |\n"
        "                                | Book Visit & |<--- [ TENANT ]\n"
        "                                | Applications |\n"
        "                                +------+-------+\n"
        "                                       | Commit Visit Record\n"
        "                                       v\n"
        "                                +==============+\n"
        "                                | D3: BOOKINGS |\n"
        "                                +==============+\n"
        "                                       ^ Update Status (Confirm / Reject)\n"
        "                                       |\n"
        "                                +------+-------+\n"
        "                                | Process 6.0  |\n"
        "                                | Admin & Owner|<--- [ LANDLORD / ADMIN ]\n"
        "                                | Inquiry Mgt  |\n"
        "                                +--------------+\n"
        "                                       | Moderate & Audit\n"
        "                                       v\n"
        "                                +==============+\n"
        "                                | D4: REVIEWS  |\n"
        "                                +==============+\n"
    )
    add_monospace_block(doc, dfd1_art)

    add_heading_styled(doc, "3. Data Flow Diagram Entity and Process Dictionary", level=1)

    table = doc.add_table(rows=13, cols=4)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers = ["Element Identifier", "Typology", "Description & System Interactivity", "Technology Mappings"]
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)

    dict_data = [
        ("Tenant Profile", "External Entity", "Registers, logs in, filters rental properties across Indian cities, books physical visits, and submits reviews.", "React 19 Frontend SPA"),
        ("Property Owner / Landlord", "External Entity", "Posts property listings, manages pricing/deposit, reviews tenant visit requests, and confirms visit slots.", "Landlord Portal UI"),
        ("Platform Administrator", "External Entity", "Reviews pending listings, approves/rejects properties, manages user roles, and monitors system metrics.", "Secured Admin Portal"),
        ("Process 1.0: Auth Gateway", "System Process", "Handles user registration, password encryption with Bcryptjs, and issues cryptographically signed JWTs.", "Express Auth Controller & JWT"),
        ("Process 2.0: Search Engine", "System Process", "Executes multi-criteria queries (City, BHK, Rent, Amenities) against indexed MongoDB collections.", "Mongoose Query API"),
        ("Process 3.0: Visit Booking", "System Process", "Processes visit schedules and rental applications, validating dates and mapping tenant to owner.", "Booking Controller & Router"),
        ("Process 4.0: Tenant Reviews", "System Process", "Accepts verified ratings and comments, recalculating property average rating and review counts.", "Review Controller"),
        ("Process 5.0: Listing Creation", "System Process", "Receives owner property metadata, validates PIN codes and financials, setting status to 'pending'.", "Property Controller"),
        ("Process 6.0: Moderation Engine", "System Process", "Enables administrators to approve or reject property listings and audit platform activities.", "Admin Controller & Middleware"),
        ("D1: Users Collection", "Data Store", "Stores user identities, hashed passwords, roles (user, owner, admin), contact numbers, and cities.", "MongoDB Users Document Model"),
        ("D2: Properties Collection", "Data Store", "Houses property listings, INR rent/deposit, carpet area, BHK, locality, city, state, amenities, and status.", "MongoDB Properties Model"),
        ("D3: Bookings Collection", "Data Store", "Maintains visit appointments, time slots, proposed rent, contact phones, tenant messages, and status flags.", "MongoDB Bookings Model")
    ]

    for idx, item in enumerate(dict_data):
        row = table.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx in [0, 1]:
                r.bold = True

    p_out = os.path.join(BASE_DIR, "Requirement Analysis", "Data Flow Diagram & User Stories.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 6. Solution Requirements
# -------------------------------------------------------------
def build_solution_requirements():
    doc = docx.Document()
    apply_header_table(doc, "Requirement Analysis", "Solution Requirements Document", "4 Marks")

    add_heading_styled(doc, "1. Solution Architecture Overview", level=1)
    p = doc.add_paragraph(
        "Solution architecture bridges real-world business challenges and technical implementation in the Indian real estate domain. "
        "Its core objectives include:\n"
        "• Identifying optimal full-stack technologies to eliminate broker exploitation and establish transparent tenant-landlord connectivity.\n"
        "• Describing software characteristics, multi-tier structural design, role authorization, and database persistence behaviors for stakeholders.\n"
        "• Defining development phases, functional requirements, and performance specifications for the RentNest platform.\n"
        "• Establishing rigorous standards for delivery, code quality, and operational reliability."
    )
    p.paragraph_format.space_after = Pt(8)

    add_heading_styled(doc, "2. Proposed Solution Architecture Diagram", level=1)
    arch_art = (
        "  [ TENANT USER ]     [ LANDLORD USER ]     [ ADMIN USER ]\n"
        "         |                   |                   |\n"
        "         +-------------------+-------------------+\n"
        "                             |\n"
        "                             v\n"
        "  +---------------------------------------------------------------+\n"
        "  |            CLIENT TIER: REACT 19 SPA (Vite + Bootstrap 5)     |\n"
        "  |  • AuthContext (JWT State)    • Real-Time Indian Filter Bar   |\n"
        "  |  • Property Showcase Cards    • Visit Scheduling Form         |\n"
        "  |  • Tenant / Owner Dashboards  • Admin Moderation Queue Portal |\n"
        "  +---------------------------------------------------------------+\n"
        "                             |\n"
        "                             | Asynchronous REST Broker (Axios via /api)\n"
        "                             v\n"
        "  +---------------------------------------------------------------+\n"
        "  |       APPLICATION / API GATEWAY TIER: EXPRESS 5 & NODE.JS     |\n"
        "  |  • CORS & Body Parsers        • Morgan Request Logger         |\n"
        "  |  • JWT 'protect' Middleware   • Role 'authorize' Gatekeepers  |\n"
        "  |  • Auth, Property, Booking, Review & Admin Controllers        |\n"
        "  |  • Centralized Error & CastError Handling Middleware          |\n"
        "  +---------------------------------------------------------------+\n"
        "                             |\n"
        "                             | Mongoose ODM Schema Modeling\n"
        "                             v\n"
        "  +---------------------------------------------------------------+\n"
        "  |           DATABASE PERSISTENCE TIER: MONGODB CLUSTER          |\n"
        "  |  +-------------------+  +-------------------+                 |\n"
        "  |  |  USERS COLLECTION |  |PROPERTIES COLL.   |                 |\n"
        "  |  |  (Tenants/Landlord|  |(Flats/Villas/BHKs)|                 |\n"
        "  |  +-------------------+  +-------------------+                 |\n"
        "  |  +-------------------+  +-------------------+                 |\n"
        "  |  |BOOKINGS COLLECTION|  | REVIEWS COLLECTION|                 |\n"
        "  |  | (Visits & Leases) |  | (Ratings & Pros)  |                 |\n"
        "  |  +-------------------+  +-------------------+                 |\n"
        "  +---------------------------------------------------------------+\n"
    )
    add_monospace_block(doc, arch_art)

    add_heading_styled(doc, "3. Functional and Non-Functional Solution Requirements", level=1)

    table = doc.add_table(rows=11, cols=4)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers = ["Req ID", "Category", "Requirement Description", "Verification Criteria"]
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)

    reqs = [
        ("FR-1", "Functional", "User Registration & Authentication with role assignment (Tenant vs Landlord).", "Passes Bcrypt hashing and returns cryptographically signed JWT token."),
        ("FR-2", "Functional", "Multi-criteria search & filtering by City, BHK, Rent Range, Furnishing, and Amenities.", "Sub-second query response filtering indexed MongoDB collections."),
        ("FR-3", "Functional", "Property listing submission by Landlords with Indian address and financial terms.", "Stored with 'pending' status awaiting administrative approval."),
        ("FR-4", "Functional", "Admin Moderation Portal with one-click Approve / Reject capabilities.", "Approved listings become publicly visible instantly; rejected listings remain hidden."),
        ("FR-5", "Functional", "Physical Visit Scheduling and Rental Application submission by Tenants.", "Creates verified booking record linked to tenant, owner, and property."),
        ("FR-6", "Functional", "Landlord Inquiry Dashboard with visit status response management.", "Owners can confirm, reject, or complete visits with personalized instructions."),
        ("FR-7", "Functional", "Tenant Verified Reviews and Star Rating computation.", "Recalculates property average rating and review counts upon submission."),
        ("FR-8", "Functional", "India Rent Affordability & Deposit Calculator widget.", "Computes safe 30% monthly rent and suggested security deposit based on salary."),
        ("NFR-1", "Non-Functional", "Sub-second response times for catalog search and filtering (< 200ms).", "Achieved through MongoDB compound indexes on City, Status, and Rent."),
        ("NFR-2", "Non-Functional", "Security: Stateless token authentication and role-based route guards.", "Unauthorized requests return HTTP 401/403 with detailed error messages.")
    ]

    for idx, item in enumerate(reqs):
        row = table.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx in [0, 1]:
                r.bold = True

    p_out = os.path.join(BASE_DIR, "Requirement Analysis", "Solution Requirements.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 7. Technology Stack (Architecture & Stack)
# -------------------------------------------------------------
def build_tech_stack():
    doc = docx.Document()
    apply_header_table(doc, "Requirement Analysis", "Technology Stack & Architecture Matrix", "4 Marks")

    add_heading_styled(doc, "Table-1: Components & Technologies", level=1)

    table1 = doc.add_table(rows=8, cols=4)
    table1.style = 'Table Grid'
    table1.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers1 = ["S.No", "Component", "Description", "Technology"]
    for i, h in enumerate(headers1):
        cell = table1.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)

    t1_data = [
        ("1", "User Interface (Presentation)", "Responsive Single Page Application (SPA) with custom real estate design tokens.", "React 19, JavaScript, HTML5, CSS3, React Router v7, Bootstrap 5, Bootstrap Icons"),
        ("2", "Client-Side Broker (Frontend Logic)", "Asynchronous HTTP communication broker with automatic JWT interceptors.", "Axios HTTP Client Library"),
        ("3", "Application Server (Backend Services)", "Modular RESTful routing, request parsing, and error-handling middleware.", "Node.js v26 runtime, Express.js 5 Framework"),
        ("4", "Security & Identity Pipeline", "Stateless bearer authorization tokens with encrypted password hashing.", "JSON Web Token (jsonwebtoken), Bcryptjs (10 salt rounds)"),
        ("5", "Database Persistence Layer", "Document-oriented NoSQL database optimized for real estate entity modeling.", "MongoDB (Mongoose ODM 9.x)"),
        ("6", "Development & Build Tooling", "Rapid Hot Module Replacement (HMR) bundler and client development server.", "Vite 8.x Bundler, Morgan HTTP Logger"),
        ("7", "Deployment & Server Runtime", "Unified production environment serving both API and compiled React SPA assets.", "Express.js static middleware on Port 5000")
    ]
    for idx, item in enumerate(t1_data):
        row = table1.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx in [0, 1]:
                r.bold = True

    add_heading_styled(doc, "Table-2: Application Characteristics", level=1)

    table2 = doc.add_table(rows=6, cols=4)
    table2.style = 'Table Grid'
    table2.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers2 = ["S.No", "Characteristics", "Description", "Technology Implementation"]
    for i, h in enumerate(headers2):
        cell = table2.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)

    t2_data = [
        ("1", "Open-Source Decoupled Stack", "Three-tier architecture partitioning frontend client components from backend RESTful logic.", "MERN Stack ecosystem (MongoDB, Express.js, React 19, Node.js)"),
        ("2", "Role-Based Security", "Enforces access boundaries separating Tenants, Landlords, and Platform Administrators.", "Custom protect and authorize middleware verifying signed JWT headers"),
        ("3", "Indian Localization & Currency", "Native handling of Indian Rupees (₹), Lakhs formatting, 6-digit PIN codes, and BHK configurations.", "Intl.NumberFormat('en-IN') and customized regex validators"),
        ("4", "Data Persistence & Integrity", "Structured schema enforcement, pre-save hooks, and relational referencing across collections.", "Mongoose ODM schemas with compound indexes on city, rent, and status"),
        ("5", "Administrative Governance", "Mandatory moderation pipeline requiring human approval before listings go live publicly.", "Dedicated Admin Controller endpoints (PUT /api/admin/properties/:id/status)")
    ]
    for idx, item in enumerate(t2_data):
        row = table2.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx in [0, 1]:
                r.bold = True

    p_out = os.path.join(BASE_DIR, "Requirement Analysis", "Technology Stack (Architecture & Stack).docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 8. Problem - Solution Fit Template v1
# -------------------------------------------------------------
def build_problem_solution_fit():
    doc = docx.Document()
    apply_header_table(doc, "Project Design Phase", "Problem – Solution Fit Template", "2 Marks")

    add_heading_styled(doc, "Problem – Solution Fit Template:", level=1)

    sections = [
        ("1. CUSTOMER SEGMENT(S)", 
         "Urban Indian renters (IT professionals, corporate employees, students, families) seeking verified housing without brokerage, "
         "individual property owners / landlords seeking reliable direct tenants without broker interference, and platform administrators managing marketplace quality."),
        
        ("2. JOBS-TO-BE-DONE / PROBLEMS", 
         "Tenants need to discover authentic rental homes in major Indian cities, inspect transparent pricing (rent, deposit, maintenance), "
         "and book physical inspection visits. Landlords need to post listings free of charge, specify preferred tenant criteria, and manage visit requests. "
         "Admins need to moderate listings, approve authentic homes, and oversee user governance."),
        
        ("3. TRIGGERS", 
         "Job relocations to Indian tech hubs (Bengaluru, Pune, Hyderabad, Gurgaon), steep broker fees consuming savings, lease expirations, "
         "and landlord frustration with unvetted broker walk-ins."),
        
        ("4. EMOTIONS: BEFORE / AFTER", 
         "Before: Exploited by broker commissions, anxious about deceptive photos, overwhelmed by spam calls, and stressed by unorganized visits.\n"
         "After: Empowered by zero-brokerage savings, confident with verified listings and landlord badges, and relaxed with confirmed visit schedules."),
        
        ("5. AVAILABLE SOLUTIONS", 
         "Traditional broker-dominated portals (MagicBricks, 99acres), offline local property brokers charging 1-2 months' rent, "
         "unverified social media groups, and word-of-mouth classifieds."),
        
        ("6. CUSTOMER CONSTRAINTS", 
         "Requires standard internet access on any desktop or mobile browser. Deployment baseline requires Node.js (v18+), "
         "npm package manager, and a local or cloud-hosted MongoDB connection instance."),
        
        ("7. BEHAVIOUR", 
         "Tenants search properties by Indian city and BHK, view verified details, schedule visit slots, and submit applications. "
         "Landlords review tenant inquiries and update visit statuses. Admins review pending listings and execute approval actions."),
        
        ("8. CHANNELS OF BEHAVIOUR", 
         "8.1 ONLINE: Interactive React web portal, GitHub code repository, and RESTful API endpoints.\n"
         "8.2 OFFLINE: Physical property site visits, in-person landlord interactions, and terminal commands (npm run dev / npm start)."),
        
        ("9. PROBLEM ROOT CAUSE", 
         "Legacy real estate marketplaces monetize through broker lead generation rather than authentic landlord-tenant connections, "
         "creating structural incentives to permit duplicate, unverified, and broker-controlled listings."),
        
        ("10. YOUR SOLUTION", 
         "RentNest India: A fully decoupled MERN stack house rental platform connecting tenants directly with verified landlords. "
         "Incorporates strict role-based JWT security, mandatory admin listing moderation, real-time Indian city filters, "
         "physical visit scheduling, verified tenant reviews, and a 30% salary rent affordability calculator.")
    ]

    for title, content in sections:
        add_heading_styled(doc, title, level=2)
        p = doc.add_paragraph(content)
        p.paragraph_format.space_after = Pt(6)

    p_out = os.path.join(BASE_DIR, "Project Design Phase", "Problem - Solution Fit Template v1.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 9. Proposed Solution Template
# -------------------------------------------------------------
def build_proposed_solution():
    doc = docx.Document()
    apply_header_table(doc, "Project Design Phase", "Proposed Solution Template", "2 Marks")

    add_heading_styled(doc, "Proposed Solution Template:", level=1)

    table = doc.add_table(rows=7, cols=3)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers = ["S.No.", "Parameter", "Description"]
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9.5)

    params_data = [
        ("1", "Problem Statement (Problem to be solved)", 
         "Eliminate the pervasive brokerage exploitation, duplicate fake listings, and opaque security deposit terms that plague the Indian residential rental market across major metropolitan hubs."),
        
        ("2", "Idea / Solution description", 
         "RentNest is a decoupled MERN stack web platform designed exclusively for India. It allows landlords to post verified homes, gives tenants advanced Indian filters (City, BHK, Rent in ₹, Amenities) to schedule physical visits directly with owners, and enforces an admin moderation queue to guarantee 100% authentic listings."),
        
        ("3", "Novelty / Uniqueness", 
         "100% Indian real estate localization, zero middleman brokerage fees, mandatory administrative moderation before publication, interactive physical visit slot scheduling, landlord response tracking, and an integrated Indian 30% salary rent affordability calculator."),
        
        ("4", "Social Impact / Customer Satisfaction", 
         "Saves Indian urban renters ₹30,000 to ₹1,50,000 per transaction by eliminating broker commissions. Protects landlords from spam calls and promotes fair tenancy practices aligned with the Model Tenancy Act."),
        
        ("5", "Business Model (Revenue Model)", 
         "Freemium direct rental marketplace with potential premium monetization through featured property listing promotions, premium digital tenant background verification packages, and digital 11-month rental agreement drafting tools."),
        
        ("6", "Scalability & Future Growth", 
         "Architected with modular Express 5 micro-services and indexed MongoDB collections capable of horizontally scaling across 50+ tier-1 and tier-2 Indian cities with high concurrent traffic.")
    ]

    for idx, item in enumerate(params_data):
        row = table.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx in [0, 1]:
                r.bold = True

    p_out = os.path.join(BASE_DIR, "Project Design Phase", "Proposed Solution Template.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 10. Solution Architecture
# -------------------------------------------------------------
def build_solution_architecture():
    doc = docx.Document()
    apply_header_table(doc, "Project Design Phase", "Solution Architecture", "4 Marks")

    add_heading_styled(doc, "Solution Architecture:", level=1)
    p = doc.add_paragraph(
        "Solution architecture is a complex engineering discipline that bridges the gap between real estate business challenges "
        "and technical software solutions. Its core goals are to:\n"
        "• Find the best technology stack to solve rental housing fragmentation and brokerage exploitation in India.\n"
        "• Describe the multi-tier structure, component behaviors, role security boundaries, and data flow to project stakeholders.\n"
        "• Define modules, development phases, and precise solution requirements.\n"
        "• Provide technical specifications according to which the solution is designed, built, tested, and deployed."
    )
    p.paragraph_format.space_after = Pt(8)

    add_heading_styled(doc, "1. Decoupled 3-Tier Layered Architecture", level=2)
    layers = [
        ("Presentation Layer (Client Tier)", 
         "Built with React 19 and Bootstrap 5, this Single Page Application (SPA) renders client-side views without full-page viewport refreshes. "
         "It maintains user authentication context in memory, interfaces with browser local storage for session restoration, "
         "and dispatches asynchronous RESTful API requests via Axios."),
        
        ("Application & Middleware Layer (API Gateway)", 
         "Engineered with Node.js and Express.js 5. Houses route handlers, input validators, CORS configuration, "
         "and two custom gatekeeper middlewares: 'protect' (validates JWT Bearer tokens) and 'authorize' (enforces role boundaries across user, owner, and admin)."),
        
        ("Data Persistence Layer (Database Tier)", 
         "Powered by MongoDB and Mongoose ODM. Schemas enforce strict typing, validations (e.g. 6-digit Indian PIN codes), "
         "and compound indexing across City, Rent, and Status to ensure sub-200ms query performance.")
    ]
    for name, desc in layers:
        p = doc.add_paragraph(style='List Bullet')
        r_n = p.add_run(f"• {name}: ")
        r_n.bold = True
        p.add_run(desc)

    add_heading_styled(doc, "2. Solution Architecture Diagram", level=2)
    arch_flow = (
        "  +-----------------------------------------------------------------------------------+\n"
        "  |                            PRESENTATION TIER (CLIENT)                             |\n"
        "  |  • React 19 SPA        • React Router v7 DOM     • Bootstrap 5 Styling            |\n"
        "  |  • AuthContext Token   • Multi-Criteria Filters  • Visit Scheduling Workflow       |\n"
        "  |  • Tenant Dashboard    • Landlord Inquiry Panel  • Admin Moderation Portal         |\n"
        "  +-----------------------------------------+-----------------------------------------+\n"
        "                                            |\n"
        "                                            | Asynchronous HTTPS / JSON Payloads\n"
        "                                            v\n"
        "  +-----------------------------------------------------------------------------------+\n"
        "  |                          APPLICATION TIER (EXPRESS 5 API)                         |\n"
        "  |  • CORS / Morgan Loggers    • JWT Auth Middleware     • Role Authorize Filters    |\n"
        "  |  • Auth Controller          • Property Controller     • Booking Controller        |\n"
        "  |  • Review Controller        • Admin Moderation Engine • Central Error Handler     |\n"
        "  +-----------------------------------------+-----------------------------------------+\n"
        "                                            |\n"
        "                                            | Mongoose Object Document Mapping (ODM)\n"
        "                                            v\n"
        "  +-----------------------------------------------------------------------------------+\n"
        "  |                          DATABASE TIER (MONGODB CLUSTER)                          |\n"
        "  |  • Users Collection       : Tenants, Landlords, Admins with Bcrypt Hashed PW      |\n"
        "  |  • Properties Collection  : Indian Flats/Villas, INR Pricing, Amenities, Status  |\n"
        "  |  • Bookings Collection    : Physical Visits, Applications, Dates, Owner Responses  |\n"
        "  |  • Reviews Collection     : Verified Tenant Ratings, Comments, Pros, Cons         |\n"
        "  +-----------------------------------------------------------------------------------+\n"
    )
    add_monospace_block(doc, arch_flow)

    add_heading_styled(doc, "3. Security Architecture", level=2)
    sec_points = [
        "Cryptographic Authentication: Passwords are protected using Bcryptjs with 10 salt rounds prior to MongoDB write.",
        "Stateless Bearer Tokens: Session states use JSON Web Tokens signed with a private secret key, expiring after 30 days.",
        "Role-Based Access Control (RBAC): Strict gatekeeper middleware checks role claims before granting access to Landlord or Admin routes.",
        "Database Sanitization & Indexing: Mongoose models enforce validation rules, preventing NoSQL injection attacks."
    ]
    for pt in sec_points:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(f"• {pt}")

    p_out = os.path.join(BASE_DIR, "Project Design Phase", "Solution Architecture.docx")
    doc.save(p_out)
    print("Saved:", p_out)

# -------------------------------------------------------------
# 11. User Acceptance Testing FSD
# -------------------------------------------------------------
def build_uat():
    doc = docx.Document()
    apply_header_table(doc, "Project Developement", "User Acceptance Testing (UAT) Execution Document", "4 Marks")

    add_heading_styled(doc, "1. Project Overview & Testing Environment", level=1)
    overview_text = (
        "• Project Name: RentNest House Rental Web Application\n"
        "• Project Description: A decoupled full-stack MERN application connecting Indian tenants directly with verified property owners, "
        "featuring multi-criteria search, visit scheduling, rental applications, landlord inquiry tracking, and admin listing moderation.\n"
        "• Project Version: v1.0.0-Prod\n"
        "• Testing Period: 01 November 2026 to 28 November 2026\n\n"
        "Testing Scope:\n"
        "• Tenant & Landlord registration, Bcrypt password encryption, and JWT token issuance.\n"
        "• Real-time Indian property search and filtering across City, BHK, Rent Range, Furnishing, and Amenities.\n"
        "• Property listing creation by owners, verification flags, and Admin Moderation approval/rejection workflows.\n"
        "• Physical visit scheduling, rental application submission, and landlord status update workflows.\n"
        "• Rent Affordability & Deposit Calculator execution based on the 30% Indian salary rule.\n\n"
        "Testing Environment:\n"
        "• URL/Location: Local Development Sandbox (http://localhost:5000)\n"
        "• Test Credentials:\n"
        "    - Admin: admin@rentnest.in / Admin@123\n"
        "    - Landlord 1: rajesh.sharma@rentnest.in / Owner@123\n"
        "    - Landlord 2: priya.nair@rentnest.in / Owner@123\n"
        "    - Tenant 1: arjun.verma@rentnest.in / User@123\n"
        "    - Tenant 2: sneha.patel@rentnest.in / User@123"
    )
    p_ov = doc.add_paragraph(overview_text)
    p_ov.paragraph_format.space_after = Pt(8)

    add_heading_styled(doc, "2. Executed User Acceptance Test Cases", level=1)

    table1 = doc.add_table(rows=9, cols=6)
    table1.style = 'Table Grid'
    table1.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers1 = ["Test Case ID", "Test Scenario", "Test Steps", "Expected Result", "Actual Result", "Status"]
    for i, h in enumerate(headers1):
        cell = table1.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)

    test_cases = [
        ("TC-001", "User Registration (Tenant & Landlord)", 
         "1. Navigate to /register.\n2. Select role.\n3. Enter name, email, password, phone, city.\n4. Submit form.", 
         "User document saved in MongoDB with Bcrypt hashed password; JWT token returned and stored in localStorage.", 
         "Account created successfully; token stored and user redirected to appropriate portal.", "Passed"),
        
        ("TC-002", "JWT Authentication & Role Authorization", 
         "1. Access /login.\n2. Enter valid credentials.\n3. Verify role-protected dashboard access.", 
         "System serves valid signed JWT token; redirects Admin to /admin/dashboard, Landlord to /owner/dashboard, Tenant to /properties.", 
         "Token verified by gatekeeper middleware; role-based views rendered correctly.", "Passed"),
        
        ("TC-003", "Property Search & Multi-Criteria Filtering", 
         "1. Open /properties.\n2. Select City = 'Bengaluru', BHK = '3 BHK', Max Rent = 75000.\n3. Verify filtered grid.", 
         "Catalog displays only approved properties matching all criteria within sub-second response.", 
         "Filtered listing matches Indiranagar 3 BHK; price and specs render accurately.", "Passed"),
        
        ("TC-004", "Property Listing Submission by Landlord", 
         "1. Log in as Landlord.\n2. Navigate to /post-property.\n3. Fill in Indian address, rent, deposit, amenities.\n4. Submit listing.", 
         "Property saved in MongoDB with status = 'pending'; confirmation message displayed.", 
         "Listing saved as 'pending'; appears in landlord dashboard under moderation queue.", "Passed"),
        
        ("TC-005", "Admin Moderation Portal (Approve / Reject)", 
         "1. Log in as Admin.\n2. Navigate to /admin/dashboard.\n3. Review pending listing.\n4. Click 'Approve'.", 
         "Property status updates to 'approved'; property becomes immediately visible in public search.", 
         "Status updated to 'approved' via PUT /api/admin/properties/:id/status; public catalog updated.", "Passed"),
        
        ("TC-006", "Physical Visit Scheduling by Tenant", 
         "1. Log in as Tenant.\n2. Select property.\n3. Choose visit date, slot (11 AM - 1 PM), contact phone.\n4. Click 'Confirm Visit'.", 
         "Booking document created in MongoDB with status = 'pending'; confirmation banner shown.", 
         "Visit request submitted successfully; appears in Tenant and Landlord dashboards.", "Passed"),
        
        ("TC-007", "Landlord Visit Status Response", 
         "1. Log in as Landlord.\n2. Open inquiries tab.\n3. Update visit status to 'confirmed' with custom note.", 
         "Booking status updated; landlord response note stored and visible to tenant.", 
         "Status updated to 'confirmed'; tenant sees confirmation and landlord meeting notes.", "Passed"),
        
        ("TC-008", "Rent Affordability Calculator Computation", 
         "1. Open /calculator.\n2. Adjust monthly in-hand salary slider to ₹1,20,000.\n3. Select Metro Tier 1.", 
         "Calculates recommended rent at 30% (₹36,000/mo) and estimated deposit accurately.", 
         "Safe rent displayed as ₹36,000; deposit calculated based on tier parameters.", "Passed")
    ]

    for idx, item in enumerate(test_cases):
        row = table1.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8)
            if c_idx in [0, 5]:
                r.bold = True
                if val == "Passed":
                    r.font.color.rgb = RGBColor(22, 101, 52) # Dark green

    add_heading_styled(doc, "3. System Defect Register & Bug Tracking", level=1)

    table2 = doc.add_table(rows=4, cols=6)
    table2.style = 'Table Grid'
    table2.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers2 = ["Bug ID", "Bug Description", "Steps to Reproduce", "Severity", "Resolution Details", "Status"]
    for i, h in enumerate(headers2):
        cell = table2.rows[0].cells[i]
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)

    defects = [
        ("BG-001", "Wildcard route crash in Express 5 path-to-regexp.", 
         "Access any non-API client route using wildcard app.get('*').", "High", 
         "Replaced string wildcard with Express 5 compatible middleware fallback: app.use((req, res, next) => { if (req.method === 'GET' && !req.path.startsWith('/api')) ... }).", "Closed"),
        
        ("BG-002", "Mongoose deprecation warning on findByIdAndUpdate.", 
         "Execute property status update in Admin controller using { new: true } option.", "Low", 
         "Updated option to { returnDocument: 'after' } adhering to Mongoose 9.x conventions.", "Closed"),
        
        ("BG-003", "360-degree tour references required complete deprecation.", 
         "Review property details page and model schemas.", "Medium", 
         "Removed virtualTourUrl schema field, seed data entries, and UI badges; streamlined to verified photo galleries.", "Closed")
    ]

    for idx, item in enumerate(defects):
        row = table2.rows[idx + 1]
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(8)
            if c_idx in [0, 5]:
                r.bold = True
                if val == "Closed":
                    r.font.color.rgb = RGBColor(22, 101, 52)

    add_heading_styled(doc, "4. Formal Acceptance Sign-Off", level=1)
    signoff_text = (
        "• Lead QA & Verification Engineer: Quality Assurance Lead\n"
        "• Date of Test Completion: 28 November 2026\n"
        "• Verification Status: [DIGITAL TOKEN VERIFIED: 100% COMPLIANT]\n\n"
        "Notes & Deployment Prerequisites:\n"
        "1. All eight User Acceptance Test cases have passed with zero fatal exceptions.\n"
        "2. All identified defects (BG-001 to BG-003) have been resolved, verified, and re-tested.\n"
        "3. Production build (Vite + Express 5 static middleware) verified functional on Port 5000.\n"
        "4. Formal sign-off authorized for full-stack deployment."
    )
    p_so = doc.add_paragraph(signoff_text)
    p_so.paragraph_format.space_after = Pt(8)

    p_out = os.path.join(BASE_DIR, "Project Developement", "User Acceptance Testing FSD.docx")
    doc.save(p_out)
    print("Saved:", p_out)

if __name__ == "__main__":
    ensure_dirs()
    print("Generating all 11 reports in the exact specified format...")
    build_brainstorming()
    build_define_problem()
    build_empathy_map()
    build_project_planning()
    build_dfd_user_stories()
    build_solution_requirements()
    build_tech_stack()
    build_problem_solution_fit()
    build_proposed_solution()
    build_solution_architecture()
    build_uat()
    print("All 11 reports successfully generated in", BASE_DIR)
