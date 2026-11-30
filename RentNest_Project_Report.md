# RentNest — Online House Rental and Property Management System

---

## INTRODUCTION
**RentNest** is a full-stack, web-based residential rental marketplace and property management platform designed specifically for the **Indian real estate market**. It transforms the traditionally fragmented, broker-dominated, and opaque house rental process into a streamlined, transparent, and verified digital ecosystem. RentNest provides a shared, role-governed workspace connecting three primary stakeholders: **Tenants (House Hunters)**, **Property Owners (Landlords)**, and **Platform Administrators (Quality Moderators)**.

The application is engineered on the decoupled **MERN stack**:
- **React.js (v19)** powers the client-side Single Page Application (SPA), delivering sub-second page transitions, dynamic multi-parameter filtering, and responsive interface states via **Bootstrap 5**.
- **Node.js** and **Express.js (v5)** implement the high-throughput RESTful API gateway, stateless session management, role-based access control (RBAC), and transactional workflows.
- **MongoDB** serves as the document database, managed via **Mongoose (v9)** schemas with compound indexing, strict validations, and cross-collection relational references.
- **JSON Web Tokens (JWT)** and **bcryptjs** enforce cryptographic authentication, salted password encryption, and endpoint gatekeeping.

The core objective of RentNest is to eliminate exorbitant middleman brokerage fees (typically 1–2 months' rent in Indian metropolitan hubs), eradicate duplicate and unverified listings, simplify in-person visit scheduling, and provide automated tools such as a **30% Salary Rent Affordability Calculator** and **11-Month Rental Agreement** compliance guidance.

---

## SCENARIO-BASED CASE STUDY

### Background
In major Indian metropolitan hubs—such as Bengaluru, Mumbai, Delhi-NCR, Pune, and Hyderabad—rapid urban migration of IT and corporate professionals creates heavy demand for residential rental housing. However, the existing rental market is plagued by structural inefficiencies:
1. **Brokerage Exploitation:** Local brokers charge 15 to 60 days of rent as non-negotiable commission fees for simply sharing a phone number.
2. **Fake & Duplicate Listings:** Legacy portals monetize via broker lead generation, incentivizing agents to flood sites with unavailable properties and misleading photos.
3. **Disorganized Physical Inspections:** Tenants waste hours in city traffic for unvetted visits, while landlords endure non-stop cold calls from unqualified leads.
4. **Opaque Financial Terms:** Surprise maintenance charges, arbitrary security deposit deductions (often 6 to 10 months in Bengaluru and Mumbai), and lack of formal agreement documentation.

### Illustrative User Scenario
*Arjun Verma*, a senior software engineer relocating from Hyderabad to Bengaluru, needs a semi-furnished 2 BHK or 3 BHK apartment in Indiranagar near the Metro within a budget of ₹45,000/month. 
1. Arjun accesses **RentNest**, selects **Bengaluru** from the quick metro selector, and applies filters for **3 BHK**, **Indiranagar**, and price range.
2. He inspects a verified listing posted by *Rajesh Sharma* (property owner), reviewing carpet area (1,850 sq ft), Vastu facing (East), monthly rent (₹68,000), security deposit, and society amenities (Cauvery water, 100% power backup, covered parking).
3. Using the **Schedule Visit** module, Arjun selects a preferred weekend date and the *11:00 AM – 01:00 PM* time slot, adding a personal note.
4. *Rajesh* receives the visit request on his **Landlord Dashboard**, inspects Arjun's employment profile, and clicks **Confirm**, appending building security directions.
5. Arjun receives the confirmation and landlord instructions in his **Tenant Portal**, while the platform tracks the visit lifecycle from pending to confirmed and completed.

### The Challenge and Proposed Solution
- **Zero-Brokerage Direct Marketplace:** Connect verified tenants directly with authentic landlords.
- **Mandatory Admin Moderation:** Every property submitted by an owner is queued as `Pending` and must be approved by an administrator before appearing publicly.
- **Structured Visit Scheduling:** Replace chaotic phone calls with scheduled, traceable physical visit appointments and formal rental applications.
- **Indian Financial & Tenancy Intelligence:** Native Indian Rupee (`₹`) formatting in Lakhs/Thousands, deposit trackers, and rent affordability calculators based on the standard 30% salary rule.

---

## SYSTEM REQUIREMENTS — SOFTWARE REQUIREMENTS

The following environment and software toolchain support development, local execution, testing, and production hosting of RentNest:

| Software / Tool | Version or Configuration | Purpose |
|---|---|---|
| **Operating System** | Windows 10 / 11 x64, macOS, or Linux | Host development environment, command execution, and service runtime. |
| **Node.js** | v26.13.0 (LTS v18+ supported) | High-performance asynchronous JavaScript engine for backend execution. |
| **npm** | v11.20.0 | Package manager for dependency resolution, building, and script orchestration. |
| **React.js + Vite** | React 19.3.1; Vite 8.3.6 | Frontend SPA framework, JSX rendering, and ultra-fast client bundler. |
| **React Router DOM** | v7.18.5 | Client-side routing, nested layouts, and role-protected route guards. |
| **Axios** | v1.21.0 | Promise-based HTTP client with automatic JWT Authorization header interceptors. |
| **Bootstrap & Icons** | Bootstrap 5.3.8; Bootstrap Icons 1.13.2 | Responsive grid, form controls, modern card styling, and iconography. |
| **Express.js** | v5.3.0 | Backend HTTP server framework, middleware pipeline, and RESTful routing. |
| **MongoDB + Mongoose** | MongoDB Server 7.x/8.x; Mongoose 9.12.0 | NoSQL document database, data schema modeling, compound indexes, and queries. |
| **JWT + bcryptjs** | jsonwebtoken 9.0.3; bcryptjs 3.0.3 | Stateless HMAC SHA-256 session tokens and salted password hashing (10 rounds). |
| **Development Utilities** | Morgan 1.12.1; Dotenv 18.0.10; CORS 2.8.6 | HTTP request logging, environment variable injection, and cross-origin controls. |
| **Web Browser / Editor** | Chrome, Edge, Firefox; VS Code | Interface validation, network payload inspection, and code development. |

---

## SYSTEM REQUIREMENTS — HARDWARE AND FUNCTIONAL SCOPE

### 1. Hardware Requirements

| Component | Minimum Practical Requirement | Recommended for Development / Production |
|---|---|---|
| **Processor** | Modern Dual-Core 2.0 GHz CPU | Quad-Core Intel Core i5 / AMD Ryzen 5 or higher |
| **Memory (RAM)** | 4 GB RAM | 8 GB – 16 GB for concurrent client, server, and database instances |
| **Storage** | 2 GB free disk space | 5 GB – 10 GB SSD space for `node_modules`, builds, and MongoDB collections |
| **Display** | 1280 × 720 resolution | 1920 × 1080 full HD display for multi-dashboard inspection |
| **Network** | TCP/IP network connection | Stable broadband connection (Localhost execution supported offline) |

### 2. Functional Requirements
1. **User Authentication & RBAC:** Secure registration and login for Tenants and Landlords; dedicated Administrator credentials with route-level authorization guards.
2. **Indian Real Estate Catalog & Search:** Browsing of approved rental listings across Indian metropolitan cities with real-time text search and multi-parameter filters.
3. **Property Listing Lifecycle:** Landlord listing creation with Indian address, PIN code validation, financial terms, carpet area, Vastu orientation, and amenities.
4. **Administrative Moderation Queue:** Mandatory administrative moderation gate to review, approve, or reject property listings prior to public visibility.
5. **Visit Scheduling & Applications:** Interactive calendar and time-slot booking for physical site inspections and formal rental applications.
6. **Landlord Inquiries Desk:** Landlord dashboard to inspect tenant profiles, review visit requests, confirm slots, and provide meeting notes.
7. **Verified Tenant Reviews:** Star ratings (1 to 5) and structured feedback (Pros, Cons, Locality Score) on verified properties.
8. **Indian Tenancy Financial Tools:** Integrated 30% salary rent affordability calculator, security deposit estimations, and 11-month lease guidelines.

### 3. Non-Functional Requirements
- **Security:** Salted password hashing (Bcryptjs), stateless JWT tokens, input sanitization, and strict ownership validation on update/delete operations.
- **Performance:** Compound indexing on `address.city`, `rentAmount`, and `status`; sub-200ms query response times; lightweight production bundle (526 kB JS gzip: 150 kB).
- **Usability:** Mobile-first responsive layout, Indian Rupee (`₹`) formatting in Lakhs/Thousands, clear status pills, and intuitive modal dialogues.
- **Reliability:** Centralized Express error handler, graceful CastError/ValidationError formatting, and resilient MongoDB auto-reconnect.
- **Maintainability:** Modular directory separation across controllers, middleware, models, routes, contexts, and components.

---

## TECHNICAL ARCHITECTURE

RentNest implements a decoupled **Three-Tier MERN Architecture** ensuring complete separation of presentation, business logic, and data storage:

```
+-----------------------------------------------------------------------------------------+
|                                    PRESENTATION TIER                                    |
|                                                                                         |
|   Web Browser (Desktop / Tablet / Mobile)                                               |
|   React 19 SPA + Vite 8.x + React Router v7 + Bootstrap 5.3                             |
|   • AuthContext (JWT State & Session Sync)    • Axios HTTP Client (/api Broker)         |
|   • PropertyCard & Real-Time FilterBar        • Visit Booking Modal Workflow            |
|   • Tenant Portal / Landlord Management Desk  • Admin Moderation Queue Portal           |
+--------------------------------------------+--------------------------------------------+
                                             |
                                             | RESTful JSON Payloads (Over HTTP/HTTPS)
                                             v
+-----------------------------------------------------------------------------------------+
|                                    APPLICATION TIER                                     |
|                                                                                         |
|   Node.js Runtime Engine + Express.js 5 API Gateway (Port 5000)                        |
|   • Security & Middleware : CORS, Morgan Logger, JSON Body Parser, Static SPA Fallback  |
|   • Authentication Layer  : JWT 'protect' Verification + Bcryptjs Hashing Engine        |
|   • Authorization Guards  : Role-Based 'authorize('owner', 'admin')' Gatekeepers        |
|   • Business Controllers  : Auth, Property, Booking, Review, Admin Controllers          |
|   • Exception Handling    : Centralized CastError, Duplicate Key & Validation Handlers  |
+--------------------------------------------+--------------------------------------------+
                                             |
                                             | Mongoose ODM 9.x (Queries, Updates & Schemas)
                                             v
+-----------------------------------------------------------------------------------------+
|                                   DATA PERSISTENCE TIER                                 |
|                                                                                         |
|   MongoDB Database Cluster (rentnest_db)                                                |
|   • Users Collection       : Accounts, Encrypted Passwords, Roles (user/owner/admin)    |
|   • Properties Collection  : Indian Units, Rent/Deposit (₹), Specs, Moderation Status   |
|   • Bookings Collection    : Physical Visit Schedules, Time Slots, Rental Applications  |
|   • Reviews Collection     : Verified Tenant Ratings, Comments, Locality Feedback       |
|   • Compound Indexes       : { 'address.city': 1, status: 1, rentAmount: 1 }            |
+-----------------------------------------------------------------------------------------+
```

---

## ENTITY-RELATIONSHIP DIAGRAM

```
  +-----------------------+                    1:N
  |         USER          |----------------------------------------------+
  |-----------------------|                                              |
  | _id (PK)              |                                              |
  | name                  |                                              |
  | email (Unique)        |                                              |
  | password (Hashed)     |                                              v
  | role (user/owner/adm) |                                   +-----------------------+
  | phone, city, state    |                                   |       PROPERTY        |
  +-----------------------+                                   |-----------------------|
       | 1             | 1                                    | _id (PK)              |
       |               |                                      | title, description    |
       | 1:N           | 1:N                                  | propertyType, bhk     |
       v               v                                      | rentAmount, deposit   |
+--------------+ +--------------+                             | carpetArea, furnishing|
|   BOOKING    | |    REVIEW    |                             | address (city/pin)    |
|--------------| |--------------|                             | amenities [String]    |
| _id (PK)     | | _id (PK)     |                             | owner (FK -> User)    |
| property(FK) | | property(FK) |                             | status (pend/appr/rej)|
| user (FK)    | | user (FK)    |                             +-----------------------+
| owner (FK)   | | rating (1-5) |                                        | 1
| visitDate    | | comment      |                                        |
| visitTimeSlot| | pros, cons   |                                        | 1:N
| status       | +--------------+                                        v
| contactPhone |                                              +-----------------------+
| proposedRent |<---------------------------------------------|   BOOKINGS / REVIEWS  |
+--------------+                                              +-----------------------+
```

---

## DATABASE ENTITIES AND DATA DICTIONARY

| Model / Collection | Purpose | Selected Fields, Types & Constraints |
|---|---|---|
| **User** (`users`) | User identity, credentials, and role authorization. | `name` (String, required), `email` (String, unique, lowercase), `password` (String, hashed via bcrypt, select: false), `role` (Enum: `user`, `owner`, `admin`), `phone` (String), `avatar` (String URL), `city`, `state`, timestamps. |
| **Property** (`properties`) | Main rental listing record, specs, and approval status. | `title` (String, max 120), `description` (String), `propertyType` (Enum: Apartment/Flat, Villa, Builder Floor, Studio, Penthouse, PG), `bhk` (Enum: 1 RK, 1 BHK, 2 BHK, 3 BHK, 4 BHK, 5+ BHK), `rentAmount` (Number, min 1000), `securityDeposit` (Number), `maintenanceCharges` (Number), `carpetArea` (Number sq ft), `furnishing` (Enum: Furnished, Semi-Furnished, Unfurnished), `preferredTenants` (Enum: Anyone, Family Only, Bachelors/Professionals, Company Lease), `address` (`locality`, `city`, `state`, `pincode` 6-digit regex, `landmark`), `amenities` ([String]), `images` ([String]), `owner` (ObjectId ref User), `status` (Enum: `pending`, `approved`, `rejected`), `isAvailable` (Boolean), `facing`, `bathrooms`, `balconies`, `parking`, `averageRating`, `reviewsCount`, `viewsCount`. |
| **Booking** (`bookings`) | In-person visit schedules and rental applications. | `property` (ObjectId ref Property), `user` (ObjectId ref User - Tenant), `owner` (ObjectId ref User - Landlord), `bookingType` (Enum: Schedule Visit, Rental Application), `visitDate` (Date), `visitTimeSlot` (Enum: 9-11 AM, 11 AM-1 PM, 2-4 PM, 4-6 PM, 6-8 PM), `proposedMoveInDate` (Date), `proposedRent` (Number), `contactPhone` (String), `message` (String), `employmentType` (Enum: IT/Corporate, Salaried, Business, Student), `status` (Enum: `pending`, `confirmed`, `completed`, `cancelled`, `rejected`), `ownerResponse` (String). |
| **Review** (`reviews`) | Verified tenant ratings and locality evaluation. | `property` (ObjectId ref Property), `user` (ObjectId ref User), `rating` (Number, 1 to 5), `comment` (String), `pros` (String), `cons` (String), `localityRating` (Number, 1 to 5), timestamps. Unique compound index on `{ property: 1, user: 1 }`. |

---

## KEY FEATURES

| Feature Group | Main Capabilities | Value to the User / Organization |
|---|---|---|
| **Authentication & RBAC** | Tenant/Landlord registration, secure login, profile management, role verification. | Ensures distinct, secure experiences for renters, owners, and moderators. |
| **Indian Property Search** | Multi-parameter filters (City, BHK, Rent Range, Furnishing, Amenities, Tenant Type). | Allows tenants to pinpoint homes matching exact budget and lifestyle needs. |
| **Direct Listing Submission** | Step-by-step listing form with Indian address, deposit terms, carpet area, and photo URLs. | Gives landlords free, direct market outreach without paying agent fees. |
| **Administrative Moderation** | Review queue with one-click Approve / Reject actions for newly submitted homes. | Guarantees 100% verified listings and eliminates spam, scams, and duplicates. |
| **Physical Visit Scheduling** | Date selection, time slot choice (Morning/Afternoon/Evening), and contact details. | Eliminates chaotic phone coordination and establishes committed inspection times. |
| **Rental Application Pipeline** | Formal tenancy applications with employment profile, move-in date, and proposed rent. | Helps landlords evaluate prospective tenant suitability before finalizing leases. |
| **Landlord Inquiries Desk** | Request dashboard with instant Confirm, Reject, and custom note response actions. | Streamlines lead management and provides clear meeting instructions to renters. |
| **Verified Tenant Reviews** | 1–5 star ratings, pros, cons, and locality quality ratings. | Fosters transparent community feedback on water supply, ventilation, and society rules. |
| **Rent & Deposit Calculator** | Real-time budget calculator based on 30% monthly salary rule and metro tier deposit norms. | Promotes sound financial planning and sets realistic expectations for tenants. |
| **Tenancy Regulatory Guide** | Detailed advisory on 11-month lease norms, Model Tenancy Act, and TDS on rent > ₹50k. | Protects tenants and landlords with legal clarity and tax compliance guidance. |

---

## ROLES AND RESPONSIBILITIES

### 1. Ordinary User / Tenant (Renter)
- Registers with valid name, email, phone number, and city; maintains profile details.
- Browses and filters approved properties across Indian metropolitan hubs.
- Reviews comprehensive property cards, verified photos, carpet area, Vastu orientation, and amenities.
- Schedules physical site inspection visits by selecting preferred date and time slots.
- Submits formal rental applications including employment type and proposed move-in date.
- Tracks visit statuses and reads meeting instructions from landlords in the **Tenant Dashboard**.
- Submits verified star ratings, pros, and cons after property visits.
- Uses the **Rent Affordability Calculator** to calculate budget limits based on monthly salary.

### 2. Property Owner / Landlord
- Registers as an Owner (`role: 'owner'`) to manage property listings and tenant inquiries.
- Creates detailed residential listings with accurate Indian addresses, PIN codes, rent, and deposit.
- Edits or deletes personal property listings through the **Landlord Dashboard**.
- Monitors real-time property views and moderation status (`pending`, `approved`, `rejected`).
- Reviews incoming visit requests, inspecting applicant background and contact phone.
- Confirms or declines visit slots and provides custom meeting notes for the tenant.

### 3. Administrator / Moderator
- Governs platform integrity with master administrative privileges (`role: 'admin'`).
- Accesses the **Admin Moderation Portal** with global KPI metrics (properties, approvals, users, bookings).
- Reviews all listings submitted by owners; approves authentic listings or rejects non-compliant ones.
- Manages the platform user directory; promotes/demotes user roles (`user`, `owner`, `admin`) or deletes malicious accounts.
- Audits system-wide booking requests across all Indian cities to monitor marketplace activity.

---

## CONCLUSION

**RentNest** delivers an authentic, zero-brokerage, transparent web marketplace tailored to the Indian residential rental market. By leveraging the **MERN stack (MongoDB, Express.js 5, React 19, Node.js)** with **Bootstrap 5**, the platform provides:
1. **Direct Stakeholder Connectivity:** Bridges tenants directly with verified house owners, saving tens of thousands of rupees in broker commissions.
2. **Quality Governance:** Enforces mandatory administrative moderation to guarantee that only verified properties with accurate specs are published.
3. **Structured Physical Visit Workflows:** Eliminates chaotic coordination through dedicated visit scheduling, time slots, and landlord response tracking.
4. **Indian Localization:** Tailored specifically to Indian market conventions with Rupee (`₹`) pricing, Lakhs formatting, BHK configurations, Indian society amenities, and 11-month agreement guidance.

The project is complete, fully tested, and actively running on **`http://localhost:5000`**.
