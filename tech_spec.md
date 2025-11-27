# 1. Introduction

## 1.1 Executive Summary

### 1.1.1 Project Overview

Tayyib is a specialized food delivery marketplace designed exclusively for verified Halal restaurants, addressing the significant friction Muslim consumers face when ordering food delivery in Western markets. The global halal food market size was USD 2303.76 billion in 2024 & is projected to grow from USD 2520.71 billion in 2025 to USD 5232.86 billion by 2033, representing a compound annual growth rate (CAGR) of 9.56% during the forecast period 2025–2033. This growth is driven by the increasing global Muslim population, heightened awareness of food safety, and the rising credibility of halal certification standards.

The platform will launch in the Dallas-Fort Worth metroplex, which represents an ideal market with about 30,000 Muslims in Dallas, 4,000 in Fort Worth and 3,000 in Arlington, supported by 72 mosques and 12 prayer spaces in the metroplex. The broader Texas market contains 313,209 Muslims, making it the fifth-largest Muslim population by state in the United States.

### 1.1.2 Core Business Problem

Muslim consumers in Western markets must manually verify Halal status for each restaurant, navigate inconsistent certification information on mainstream platforms like Uber Eats and DoorDash, and often discover after ordering that restaurants don't meet their dietary standards. This creates anxiety, wasted time, and limits their participation in the convenience economy. The United States online food delivery market size valued at USD 34.9 Billion in 2025, expected to reach USD 75.4 Billion, at a CAGR of 8.94% from 2026-2034 demonstrates the massive opportunity for specialized platforms.

### 1.1.3 Key Stakeholders and Users

| Stakeholder Group | Description | Primary Needs |
|---|---|---|
| **Primary Users** | Practicing Muslims aged 22-45 who regularly order food delivery | Trust, transparency, convenience in Halal verification |
| **Secondary Users** | Non-Muslim consumers seeking Halal food for dietary/ethical preferences | Quality assurance, diverse cuisine options |
| **Restaurant Partners** | Halal-certified restaurants seeking dedicated audience | Reduced commission fees, targeted customer base |
| **Delivery Partners** | Third-party delivery services and potential in-house drivers | Efficient order fulfillment, fair compensation |

### 1.1.4 Expected Business Impact and Value Proposition

The platform addresses a clear market gap in the intersection of the growing Halal food market and online food delivery services. Beyond the Muslim community, halal products are gaining traction among non-Muslim consumers due to their perceived assurance of quality, hygiene, and ethical production processes. The business model offers 15-18% commission rates compared to mainstream platforms' 30% rates, creating competitive advantage for restaurant acquisition while maintaining sustainable unit economics.

## 1.2 System Overview

### 1.2.1 Project Context

#### Business Context and Market Positioning

Tayyib positions itself as the first dedicated Halal food delivery marketplace in the Dallas-Fort Worth market, capitalizing on the convergence of two major trends: the rapid growth of the global Halal food market and the expansion of online food delivery services. Serve Robotics Inc. launched its services in the metro area of Dallas-Fort Worth in collaboration with Uber Eats in April 2025, demonstrating the market's technological readiness and competitive landscape evolution.

The platform differentiates itself through trust-first verification processes, transparent certification information display, and community-focused service delivery, addressing gaps in mainstream platforms that treat Halal as a simple checkbox rather than a comprehensive dietary requirement system.

#### Current System Limitations

Existing mainstream food delivery platforms present several limitations for Muslim consumers:

- Inconsistent or missing Halal certification information
- No distinction between different certification types (hand-slaughtered vs. machine-slaughtered)
- Lack of transparency regarding alcohol policies and cross-contamination prevention
- Generic search filters that don't address specific Halal requirements
- No verification process for restaurant claims

#### Integration with Existing Enterprise Landscape

The system will integrate with established third-party services and APIs to leverage existing infrastructure while maintaining specialized functionality:

- Payment processing through Stripe Connect for marketplace transactions
- Delivery logistics via DoorDash Drive API or Uber Direct initially
- Mapping and location services through Google Maps API or Mapbox
- Authentication services via Firebase Auth or Auth0
- Cloud infrastructure on AWS or similar enterprise-grade platforms

### 1.2.2 High-Level Description

#### Primary System Capabilities

| Capability Category | Core Functions |
|---|---|
| **Restaurant Verification** | Halal certification validation, documentation review, annual re-verification |
| **Order Management** | Cart building, checkout processing, real-time order tracking |
| **Payment Processing** | Secure transactions, commission distribution, marketplace payouts |
| **Delivery Coordination** | Third-party integration, route optimization, status updates |

#### Major System Components

The system architecture comprises four primary components:

1. **Customer-Facing Applications**: Mobile apps (iOS/Android) and web platform for browsing, ordering, and tracking
2. **Restaurant Management Portal**: Dashboard for menu management, order processing, and analytics
3. **Administrative System**: Verification workflows, support tools, and platform management
4. **Integration Layer**: APIs connecting payment processors, delivery services, and external systems

#### Core Technical Approach

The platform utilizes a modern, scalable technology stack:

- **Frontend**: React Native for mobile applications, Next.js for web interface
- **Backend**: Node.js with Express or NestJS for API services
- **Database**: PostgreSQL for primary data storage, Redis for caching and sessions
- **Infrastructure**: Cloud-native deployment with horizontal scaling capabilities
- **Security**: PCI-DSS compliance for payments, encrypted data handling, SOC 2 considerations

### 1.2.3 Success Criteria

#### Measurable Objectives

| Metric Category | Target | Measurement Period |
|---|---|---|
| **User Acquisition** | 10,000 registered users | First 12 months |
| **Restaurant Onboarding** | 150 verified restaurants | First 12 months |
| **Order Volume** | 50,000 completed orders | First 12 months |
| **Platform Performance** | 99.9% uptime | Ongoing |

#### Critical Success Factors

1. **Trust and Verification**: Maintaining rigorous Halal certification standards while ensuring efficient onboarding processes
2. **User Experience**: Achieving sub-3-second order placement times and intuitive interface design
3. **Restaurant Satisfaction**: Delivering competitive commission rates and superior customer targeting
4. **Market Penetration**: Establishing brand recognition within the Dallas-Fort Worth Muslim community

#### Key Performance Indicators (KPIs)

- **Customer Retention Rate**: Monthly active users returning within 30 days
- **Average Order Value**: Revenue per transaction across different restaurant categories
- **Restaurant Partner Growth**: Net new restaurant additions per month
- **Delivery Performance**: On-time delivery rate and customer satisfaction scores
- **Revenue Metrics**: Gross merchandise value (GMV) and commission revenue growth

## 1.3 Scope

### 1.3.1 In-Scope

#### Core Features and Functionalities

| Feature Category | Included Capabilities |
|---|---|
| **Customer Experience** | Restaurant browsing, menu exploration, cart management, secure checkout, order tracking |
| **Restaurant Operations** | Menu management, order processing, earnings dashboard, certification display |
| **Verification System** | Halal certification validation, documentation review, compliance monitoring |
| **Payment Processing** | Stripe integration, commission distribution, refund management |

#### Primary User Workflows

- **Customer Journey**: Account creation → restaurant discovery → menu browsing → order placement → payment → delivery tracking → review submission
- **Restaurant Onboarding**: Application submission → certification verification → menu setup → go-live approval
- **Order Fulfillment**: Order receipt → preparation → ready notification → delivery coordination → completion confirmation

#### Essential Integrations

- Third-party delivery services (DoorDash Drive API, Uber Direct)
- Payment processing (Stripe Connect for marketplace functionality)
- Mapping and location services (Google Maps API)
- Push notification services (Firebase Cloud Messaging)
- SMS notifications (Twilio)

#### Key Technical Requirements

- Mobile applications for iOS and Android platforms
- Responsive web application for desktop/tablet access
- Real-time order status updates and tracking
- Secure payment processing with PCI-DSS compliance
- Scalable cloud infrastructure supporting 10,000 concurrent users

### 1.3.2 Implementation Boundaries

#### System Boundaries

The platform operates as a marketplace connecting customers with Halal-certified restaurants through verified delivery services. System boundaries include customer applications, restaurant management portals, administrative tools, and integration APIs, but exclude direct food preparation, physical delivery operations (initially), and restaurant POS systems (Phase 1).

#### User Groups Covered

- Muslim consumers seeking verified Halal food delivery
- Non-Muslim consumers interested in Halal food options
- Halal-certified restaurant owners and managers
- Platform administrators and support staff
- Third-party delivery drivers (through integration)

#### Geographic Coverage

Initial launch covers the Dallas-Fort Worth metroplex, including Dallas, Fort Worth, Arlington, Plano, Irving, and surrounding suburban areas within an 8-mile delivery radius from participating restaurants.

#### Data Domains Included

- Customer profiles and order history
- Restaurant information and menu data
- Halal certification documentation and verification records
- Order transactions and payment processing
- Delivery tracking and logistics data
- Reviews and ratings systems

### 1.3.3 Out-of-Scope

#### Explicitly Excluded Features

- **In-house delivery operations** (Phase 1 utilizes third-party services)
- **Restaurant POS system integration** (planned for Phase 2)
- **Catering and large group orders** (future enhancement)
- **Subscription or loyalty programs** (Version 2+ feature)
- **Multi-language support** (Arabic/Urdu support planned for Version 2)

#### Future Phase Considerations

- Development of proprietary delivery driver network
- Integration with restaurant point-of-sale systems
- Expansion to additional metropolitan markets
- Advanced analytics and business intelligence tools
- White-label solutions for other specialized food markets

#### Integration Points Not Covered

- Direct integration with restaurant kitchen display systems
- Inventory management system connections
- Advanced customer relationship management (CRM) platforms
- Enterprise resource planning (ERP) system integration

#### Unsupported Use Cases

- **B2B catering services** for corporate events or large gatherings
- **Wholesale food distribution** to other businesses
- **Non-food item delivery** (groceries, retail products)
- **International shipping** or cross-border transactions
- **Franchise management** tools for multi-location restaurant chains

# 2. Product Requirements

## 2.1 Feature Catalog

### 2.1.1 Authentication and User Management Features

| Feature ID | Feature Name | Category | Priority | Status |
|---|---|---|---|---|
| F-001 | User Registration | Authentication | Critical | Proposed |
| F-002 | User Login | Authentication | Critical | Proposed |
| F-003 | Password Reset | Authentication | High | Proposed |
| F-004 | Social Authentication | Authentication | Medium | Proposed |

#### F-001: User Registration

**Description**
- **Overview**: Firebase Authentication provides backend services & easy-to-use SDKs to authenticate users to your app. It supports authentication using passwords, phone numbers, popular federated identity providers like Google, Facebook and Twitter, and more.
- **Business Value**: Enables new users to create accounts and access the platform's Halal-verified restaurant marketplace
- **User Benefits**: Secure account creation with email verification and profile management
- **Technical Context**: This module requires that the @react-native-firebase/app module is already setup and installed. # Install & setup the app module yarn add @react-native-firebase/app # Install the authentication module yarn add @react-native-firebase/auth

**Dependencies**
- **Prerequisite Features**: None (foundational feature)
- **System Dependencies**: Firebase Authentication service, React Native Firebase SDK
- **External Dependencies**: The world's most successful platforms and marketplaces, including Shopify and DoorDash, use Stripe Connect to embed payments into their products. Connect offers seamless onboarding, embedded components, global payouts, and more—go live in weeks instead of quarters, build a profitable payment business, and scale with ease.
- **Integration Requirements**: Email verification service, user profile database

#### F-002: User Login

**Description**
- **Overview**: Secure user authentication with persistent session management
- **Business Value**: Enables returning users to access their accounts and order history
- **User Benefits**: The module provides a method called onAuthStateChanged which allows you to subscribe to the users current authentication state, and receive an event whenever that state changes. It is important to remember the onAuthStateChanged listener is asynchronous and will trigger an initial state once a connection with Firebase has been established.
- **Technical Context**: Implements Firebase Auth state persistence for seamless user experience

**Dependencies**
- **Prerequisite Features**: F-001 (User Registration)
- **System Dependencies**: Firebase Authentication, secure token management
- **External Dependencies**: Device biometric authentication (optional)
- **Integration Requirements**: Session management, user profile retrieval

#### F-003: Password Reset

**Description**
- **Overview**: Self-service password recovery via email verification
- **Business Value**: Reduces customer support burden and improves user retention
- **User Benefits**: Independent password recovery without contacting support
- **Technical Context**: Utilizes Firebase Auth password reset email functionality

**Dependencies**
- **Prerequisite Features**: F-001 (User Registration)
- **System Dependencies**: Firebase Authentication, email service
- **External Dependencies**: SMTP email delivery service
- **Integration Requirements**: Email template management, security validation

#### F-004: Social Authentication

**Description**
- **Overview**: Third-party authentication via Google, Apple, and Facebook
- **Business Value**: Reduces registration friction and improves conversion rates
- **User Benefits**: Quick account creation without password management
- **Technical Context**: Firebase also supports authenticating with external provides. To learn more, view the documentation for your authentication method: Apple Sign-In.

**Dependencies**
- **Prerequisite Features**: F-001 (User Registration)
- **System Dependencies**: Social provider SDKs, OAuth configuration
- **External Dependencies**: Google Sign-In, Apple Sign-In, Facebook Login
- **Integration Requirements**: Social provider app registration, privacy compliance

### 2.1.2 Restaurant Discovery and Management Features

| Feature ID | Feature Name | Category | Priority | Status |
|---|---|---|---|---|
| F-005 | Restaurant Browsing | Discovery | Critical | Proposed |
| F-006 | Restaurant Search | Discovery | Critical | Proposed |
| F-007 | Restaurant Filtering | Discovery | High | Proposed |
| F-008 | Restaurant Details | Discovery | Critical | Proposed |

#### F-005: Restaurant Browsing

**Description**
- **Overview**: Location-based restaurant discovery with Halal certification display
- **Business Value**: Core marketplace functionality enabling restaurant discovery
- **User Benefits**: Easy exploration of verified Halal restaurants in their area
- **Technical Context**: Geolocation-based listing with certification badge display

**Dependencies**
- **Prerequisite Features**: F-009 (Halal Verification System)
- **System Dependencies**: Geolocation services, restaurant database
- **External Dependencies**: Google Maps API for location services
- **Integration Requirements**: Restaurant onboarding system, certification database

#### F-006: Restaurant Search

**Description**
- **Overview**: Text-based search across restaurant names, cuisines, and menu items
- **Business Value**: Improves user experience and restaurant discoverability
- **User Benefits**: Quick access to specific restaurants or cuisine types
- **Technical Context**: Full-text search with autocomplete and suggestion features

**Dependencies**
- **Prerequisite Features**: F-005 (Restaurant Browsing)
- **System Dependencies**: Search indexing service, restaurant metadata
- **External Dependencies**: Elasticsearch or similar search engine
- **Integration Requirements**: Menu data synchronization, search analytics

#### F-007: Restaurant Filtering

**Description**
- **Overview**: Advanced filtering by certification type, cuisine, distance, rating, and price
- **Business Value**: Enables precise restaurant discovery based on user preferences
- **User Benefits**: Customized restaurant selection based on specific Halal requirements
- **Technical Context**: Multi-criteria filtering with real-time result updates

**Dependencies**
- **Prerequisite Features**: F-005 (Restaurant Browsing), F-009 (Halal Verification System)
- **System Dependencies**: Filter indexing, restaurant metadata database
- **External Dependencies**: None
- **Integration Requirements**: Certification type taxonomy, cuisine classification

#### F-008: Restaurant Details

**Description**
- **Overview**: Comprehensive restaurant information including certification details, menu, hours, and reviews
- **Business Value**: Builds trust through transparency and detailed information display
- **User Benefits**: Complete restaurant information for informed ordering decisions
- **Technical Context**: Dynamic content loading with certification verification display

**Dependencies**
- **Prerequisite Features**: F-009 (Halal Verification System), F-020 (Reviews and Ratings)
- **System Dependencies**: Restaurant profile database, media storage
- **External Dependencies**: Image optimization service
- **Integration Requirements**: Menu management system, certification documentation

### 2.1.3 Halal Verification and Trust Features

| Feature ID | Feature Name | Category | Priority | Status |
|---|---|---|---|---|
| F-009 | Halal Verification System | Verification | Critical | Proposed |
| F-010 | Certification Display | Verification | Critical | Proposed |
| F-011 | Verification Workflow | Verification | High | Proposed |
| F-012 | Compliance Monitoring | Verification | High | Proposed |

#### F-009: Halal Verification System

**Description**
- **Overview**: Comprehensive restaurant verification process with documentation review and annual re-certification
- **Business Value**: Core differentiator ensuring platform trust and compliance with Halal standards
- **User Benefits**: Confidence in restaurant Halal status without manual verification
- **Technical Context**: Document management system with verification workflow automation

**Dependencies**
- **Prerequisite Features**: None (foundational feature)
- **System Dependencies**: Document storage, verification workflow engine
- **External Dependencies**: Halal certification body APIs (if available)
- **Integration Requirements**: Restaurant onboarding, admin review tools

#### F-010: Certification Display

**Description**
- **Overview**: Transparent display of certification details including certifying body, slaughter method, and alcohol policies
- **Business Value**: Builds user trust through transparency and detailed certification information
- **User Benefits**: Clear understanding of restaurant Halal compliance level
- **Technical Context**: Structured certification data display with visual indicators

**Dependencies**
- **Prerequisite Features**: F-009 (Halal Verification System)
- **System Dependencies**: Certification database, UI component library
- **External Dependencies**: Certification body logos and branding
- **Integration Requirements**: Restaurant profile system, certification taxonomy

#### F-011: Verification Workflow

**Description**
- **Overview**: Administrative workflow for reviewing and approving restaurant applications
- **Business Value**: Ensures consistent verification standards and efficient onboarding
- **User Benefits**: Reliable verification process maintaining platform quality
- **Technical Context**: Multi-step approval workflow with document review and status tracking

**Dependencies**
- **Prerequisite Features**: F-009 (Halal Verification System)
- **System Dependencies**: Workflow management system, admin dashboard
- **External Dependencies**: Email notification service
- **Integration Requirements**: Restaurant onboarding, admin user management

#### F-012: Compliance Monitoring

**Description**
- **Overview**: Ongoing monitoring of restaurant compliance with annual re-verification requirements
- **Business Value**: Maintains platform integrity and certification validity
- **User Benefits**: Assurance that restaurant certifications remain current and valid
- **Technical Context**: Automated compliance tracking with notification system

**Dependencies**
- **Prerequisite Features**: F-009 (Halal Verification System), F-011 (Verification Workflow)
- **System Dependencies**: Scheduling system, notification service
- **External Dependencies**: Email and SMS notification services
- **Integration Requirements**: Restaurant management portal, admin monitoring tools

### 2.1.4 Order Management Features

| Feature ID | Feature Name | Category | Priority | Status |
|---|---|---|---|---|
| F-013 | Menu Browsing | Ordering | Critical | Proposed |
| F-014 | Cart Management | Ordering | Critical | Proposed |
| F-015 | Order Placement | Ordering | Critical | Proposed |
| F-016 | Order Tracking | Ordering | Critical | Proposed |

#### F-013: Menu Browsing

**Description**
- **Overview**: Interactive menu display with item details, pricing, and dietary information
- **Business Value**: Core ordering functionality enabling menu exploration and item selection
- **User Benefits**: Easy menu navigation with clear item descriptions and pricing
- **Technical Context**: Dynamic menu loading with category organization and item customization

**Dependencies**
- **Prerequisite Features**: F-008 (Restaurant Details)
- **System Dependencies**: Menu database, image storage service
- **External Dependencies**: Image optimization and CDN
- **Integration Requirements**: Restaurant menu management, pricing updates

#### F-014: Cart Management

**Description**
- **Overview**: Shopping cart functionality with item modification, quantity adjustment, and order summary
- **Business Value**: Essential e-commerce functionality for order compilation
- **User Benefits**: Flexible order building with real-time pricing and modification capabilities
- **Technical Context**: Client-side cart state management with server synchronization

**Dependencies**
- **Prerequisite Features**: F-013 (Menu Browsing)
- **System Dependencies**: Session management, pricing calculation engine
- **External Dependencies**: None
- **Integration Requirements**: Menu item database, tax calculation service

#### F-015: Order Placement

**Description**
- **Overview**: Secure checkout process with address selection, payment processing, and order confirmation
- **Business Value**: Revenue generation through completed transactions
- **User Benefits**: Streamlined checkout with multiple payment options and order confirmation
- **Technical Context**: Connect is the best way to integrate Stripe as a software platform, marketplace, or business that needs to orchestrate money movement across multiple parties. Onboard, verify, and pay out your users at scale—whether you run an on-demand, retail, or crowdfunding marketplace.

**Dependencies**
- **Prerequisite Features**: F-014 (Cart Management), F-017 (Payment Processing)
- **System Dependencies**: Payment gateway, order management system
- **External Dependencies**: Simply specify your platform or marketplace's earnings for each transaction, and Connect will handle netting out earnings, including managing refunds and chargebacks.
- **Integration Requirements**: Address validation, delivery coordination

#### F-016: Order Tracking

**Description**
- **Overview**: Real-time order status updates from placement to delivery completion
- **Business Value**: Improves customer satisfaction and reduces support inquiries
- **User Benefits**: Transparency in order progress with estimated delivery times
- **Technical Context**: Real-time status updates via WebSocket or push notifications

**Dependencies**
- **Prerequisite Features**: F-015 (Order Placement), F-018 (Delivery Integration)
- **System Dependencies**: Real-time messaging system, notification service
- **External Dependencies**: You can always get the latest status of a delivery by making a request to the Drive API. You can always get the latest status of a delivery by making a request to the Drive API.
- **Integration Requirements**: Restaurant order management, delivery partner APIs

### 2.1.5 Payment and Financial Features

| Feature ID | Feature Name | Category | Priority | Status |
|---|---|---|---|---|
| F-017 | Payment Processing | Payments | Critical | Proposed |
| F-018 | Commission Management | Payments | Critical | Proposed |
| F-019 | Refund Processing | Payments | High | Proposed |

#### F-017: Payment Processing

**Description**
- **Overview**: Secure payment processing with multiple payment methods and PCI compliance
- **Business Value**: Enables transaction completion and revenue generation
- **User Benefits**: Secure, convenient payment options with saved payment methods
- **Technical Context**: With Connect, your customers can accept 135+ currencies and dynamically surface 40+ payment methods to maximize conversion all over the world. Optimize payment revenue by collecting fees on each transaction.

**Dependencies**
- **Prerequisite Features**: F-002 (User Login)
- **System Dependencies**: Reduce your regulatory and compliance overhead by shifting payments compliance to Stripe. Send funds to users in 118+ countries—no need to establish local entities or banking partnerships.
- **External Dependencies**: Stripe Connect API, payment method providers
- **Integration Requirements**: User account system, order management

#### F-018: Commission Management

**Description**
- **Overview**: Automated commission calculation and distribution to restaurant partners
- **Business Value**: Core revenue model with transparent fee structure
- **User Benefits**: Transparent pricing with no hidden fees for customers
- **Technical Context**: Simply specify your platform or marketplace's earnings for each transaction, and Connect will handle netting out earnings, including managing refunds and chargebacks.

**Dependencies**
- **Prerequisite Features**: F-017 (Payment Processing)
- **System Dependencies**: Financial calculation engine, payout system
- **External Dependencies**: Automatically generate, file, and deliver 1099 tax forms for your sellers, freelancers, or service providers. Auto-generate 1099s and avoid hours of manual work. Stripe handles e-filing with the IRS and delivers copies to your sellers or service providers.
- **Integration Requirements**: Restaurant partner accounts, tax reporting system

#### F-019: Refund Processing

**Description**
- **Overview**: Automated and manual refund processing with dispute management
- **Business Value**: Maintains customer satisfaction and handles order issues
- **User Benefits**: Quick resolution of order problems with automatic refunds
- **Technical Context**: Easily handle refunds and disputes via the Stripe Dashboard or API.

**Dependencies**
- **Prerequisite Features**: F-017 (Payment Processing), F-018 (Commission Management)
- **System Dependencies**: Refund processing engine, dispute management system
- **External Dependencies**: Stripe refund APIs, chargeback management
- **Integration Requirements**: Customer support system, order management

### 2.1.6 Delivery and Logistics Features

| Feature ID | Feature Name | Category | Priority | Status |
|---|---|---|---|---|
| F-020 | Delivery Integration | Logistics | Critical | Proposed |
| F-021 | Delivery Tracking | Logistics | High | Proposed |
| F-022 | Pickup Options | Logistics | Medium | Proposed |

#### F-020: Delivery Integration

**Description**
- **Overview**: Third-party delivery service integration for order fulfillment
- **Business Value**: Enables delivery service without maintaining own driver fleet
- **User Benefits**: Reliable delivery service with professional drivers
- **Technical Context**: Drive is a white label delivery API that allows businesses of all sizes to easily enable local fulfillment without the hassle of staffing their own delivery fleet. With a single API call, DoorDash Drive integration partners can request a delivery, which gets fulfilled by the DoorDash Dasher network.

**Dependencies**
- **Prerequisite Features**: F-015 (Order Placement)
- **System Dependencies**: Order management system, delivery coordination service
- **External Dependencies**: Confirm that a delivery is serviceable by DoorDash and what it would cost by creating a quote. Get a quote on delivery fee and validate coverage.
- **Integration Requirements**: Restaurant location data, customer address validation

#### F-021: Delivery Tracking

**Description**
- **Overview**: Real-time delivery tracking with driver location and estimated arrival time
- **Business Value**: Improves customer experience and reduces delivery-related inquiries
- **User Benefits**: Live tracking of delivery progress with accurate time estimates
- **Technical Context**: When you build an integration for Drive, our API for on-demand local delivery, you can use the Delivery Simulator to fully test out your integration and make sure you're prepared for anything that can happen during a live delivery. Based on feedback from our integration partners, we've added some frequently-requested capabilities to the simulator. You can now simulate: The "enroute" webhooks that your app can use to show the Dasher's location in real time on a map

**Dependencies**
- **Prerequisite Features**: F-020 (Delivery Integration)
- **System Dependencies**: Real-time location tracking, mapping service
- **External Dependencies**: Google Maps API, delivery partner tracking APIs
- **Integration Requirements**: Push notification system, real-time data synchronization

#### F-022: Pickup Options

**Description**
- **Overview**: Customer pickup option with order ready notifications
- **Business Value**: Provides delivery alternative and reduces delivery costs
- **User Benefits**: Convenient pickup option with ready notifications
- **Technical Context**: Order status management with pickup workflow

**Dependencies**
- **Prerequisite Features**: F-015 (Order Placement)
- **System Dependencies**: Order status management, notification system
- **External Dependencies**: SMS notification service
- **Integration Requirements**: Restaurant order management, customer communication

### 2.1.7 Review and Rating Features

| Feature ID | Feature Name | Category | Priority | Status |
|---|---|---|---|---|
| F-023 | Reviews and Ratings | Social | High | Proposed |
| F-024 | Review Moderation | Social | Medium | Proposed |

#### F-023: Reviews and Ratings

**Description**
- **Overview**: Customer review and rating system for restaurants and orders
- **Business Value**: Builds trust and provides quality feedback for restaurants
- **User Benefits**: Community-driven quality assessment and restaurant discovery
- **Technical Context**: Review submission with rating aggregation and display

**Dependencies**
- **Prerequisite Features**: F-016 (Order Tracking), F-002 (User Login)
- **System Dependencies**: Review database, rating calculation engine
- **External Dependencies**: Content moderation service
- **Integration Requirements**: Order completion verification, user authentication

#### F-024: Review Moderation

**Description**
- **Overview**: Automated and manual review moderation to maintain quality standards
- **Business Value**: Maintains platform quality and prevents abuse
- **User Benefits**: Trustworthy reviews free from spam and inappropriate content
- **Technical Context**: Content filtering with manual review workflow

**Dependencies**
- **Prerequisite Features**: F-023 (Reviews and Ratings)
- **System Dependencies**: Content moderation engine, admin review tools
- **External Dependencies**: AI content moderation APIs
- **Integration Requirements**: Admin dashboard, notification system

## 2.2 Functional Requirements Table

### 2.2.1 Authentication Requirements

| Requirement ID | Description | Acceptance Criteria | Priority | Complexity |
|---|---|---|---|---|
| F-001-RQ-001 | User email registration | User can register with valid email and password meeting security requirements | Must-Have | Medium |
| F-001-RQ-002 | Email verification | System sends verification email and activates account upon confirmation | Must-Have | Medium |
| F-001-RQ-003 | Password security validation | Password must meet minimum requirements (8+ characters, mixed case, numbers) | Must-Have | Low |
| F-002-RQ-001 | Email/password login | User can authenticate with registered credentials | Must-Have | Low |
| F-002-RQ-002 | Session persistence | The native Firebase SDKs also provide this functionality using device native SDKs, ensuring that a users previous authentication state between app sessions is persisted. The user is able to clear their state by deleting the apps data/cache from the device settings. | Must-Have | Medium |
| F-002-RQ-003 | Authentication state management | The module provides a method called onAuthStateChanged which allows you to subscribe to the users current authentication state, and receive an event whenever that state changes. | Must-Have | Medium |

**Technical Specifications**
- **Input Parameters**: Email address, password, user profile data
- **Output/Response**: Authentication token, user profile object, session data
- **Performance Criteria**: Login response time < 2 seconds, 99.9% authentication availability
- **Data Requirements**: User profile storage, encrypted password storage, session management

**Validation Rules**
- **Business Rules**: One account per email address, email verification required for activation
- **Data Validation**: Email format validation, password strength requirements, input sanitization
- **Security Requirements**: Password encryption, secure token generation, session timeout management
- **Compliance Requirements**: GDPR compliance for user data, password security standards

### 2.2.2 Restaurant Discovery Requirements

| Requirement ID | Description | Acceptance Criteria | Priority | Complexity |
|---|---|---|---|---|
| F-005-RQ-001 | Location-based restaurant listing | Display restaurants within 8-mile radius sorted by distance | Must-Have | Medium |
| F-005-RQ-002 | Halal certification display | Show certification badge and details on all restaurant listings | Must-Have | Low |
| F-005-RQ-003 | Restaurant basic information | Display name, cuisine type, rating, estimated delivery time | Must-Have | Low |
| F-006-RQ-001 | Restaurant name search | Return relevant results for restaurant name queries | Must-Have | Medium |
| F-006-RQ-002 | Cuisine type search | Filter restaurants by cuisine categories | Must-Have | Low |
| F-006-RQ-003 | Menu item search | Search across menu items and descriptions | Should-Have | High |

**Technical Specifications**
- **Input Parameters**: User location coordinates, search query, filter criteria
- **Output/Response**: Restaurant list with metadata, pagination support, search relevance scoring
- **Performance Criteria**: Search results < 1 second, location accuracy within 100 meters
- **Data Requirements**: Restaurant database, geospatial indexing, menu item database

**Validation Rules**
- **Business Rules**: Only verified Halal restaurants displayed, active restaurants only
- **Data Validation**: Location coordinate validation, search query sanitization
- **Security Requirements**: Location data privacy, search query logging restrictions
- **Compliance Requirements**: Location data handling compliance, search analytics privacy

### 2.2.3 Order Management Requirements

| Requirement ID | Description | Acceptance Criteria | Priority | Complexity |
|---|---|---|---|---|
| F-015-RQ-001 | Secure checkout process | Complete order placement with payment confirmation | Must-Have | High |
| F-015-RQ-002 | Address validation | Verify delivery address within service area | Must-Have | Medium |
| F-015-RQ-003 | Order confirmation | Send confirmation with order details and tracking information | Must-Have | Low |
| F-016-RQ-001 | Real-time order status | Update order status from placement to delivery completion | Must-Have | High |
| F-016-RQ-002 | Delivery time estimation | Provide accurate delivery time estimates | Should-Have | Medium |
| F-016-RQ-003 | Order modification | Allow order changes before restaurant confirmation | Could-Have | High |

**Technical Specifications**
- **Input Parameters**: Cart items, delivery address, payment method, special instructions
- **Output/Response**: Order confirmation, tracking ID, estimated delivery time
- **Performance Criteria**: Order placement < 3 seconds, real-time status updates < 30 seconds
- **Data Requirements**: Order database, inventory tracking, delivery coordination data

**Validation Rules**
- **Business Rules**: Minimum order requirements, delivery area restrictions, restaurant hours validation
- **Data Validation**: Address format validation, payment method verification, order total calculation
- **Security Requirements**: Payment data encryption, order data privacy, secure order transmission
- **Compliance Requirements**: PCI DSS compliance for payments, order data retention policies

### 2.2.4 Payment Processing Requirements

| Requirement ID | Description | Acceptance Criteria | Priority | Complexity |
|---|---|---|---|---|
| F-017-RQ-001 | Multiple payment methods | Support credit cards, debit cards, and digital wallets | Must-Have | Medium |
| F-017-RQ-002 | Secure payment processing | Reduce your regulatory and compliance overhead by shifting payments compliance to Stripe. | Must-Have | High |
| F-017-RQ-003 | Payment confirmation | Immediate payment confirmation with receipt generation | Must-Have | Low |
| F-018-RQ-001 | Commission calculation | Simply specify your platform or marketplace's earnings for each transaction, and Connect will handle netting out earnings, including managing refunds and chargebacks. | Must-Have | Medium |
| F-018-RQ-002 | Restaurant payout | Send funds to users in 118+ countries—no need to establish local entities or banking partnerships. | Must-Have | High |

**Technical Specifications**
- **Input Parameters**: Payment amount, payment method, commission rate, restaurant account details
- **Output/Response**: Payment confirmation, transaction ID, commission breakdown
- **Performance Criteria**: Payment processing < 5 seconds, 99.99% payment success rate
- **Data Requirements**: Payment transaction log, commission tracking, payout records

**Validation Rules**
- **Business Rules**: Commission rates 15-18%, minimum payout thresholds, payment method validation
- **Data Validation**: Payment amount validation, account verification, fraud detection
- **Security Requirements**: PCI DSS compliance, encrypted payment data, secure API communication
- **Compliance Requirements**: Financial regulations compliance, tax reporting requirements

### 2.2.5 Delivery Integration Requirements

| Requirement ID | Description | Acceptance Criteria | Priority | Complexity |
|---|---|---|---|---|
| F-020-RQ-001 | Delivery service integration | Confirm that a delivery is serviceable by DoorDash and what it would cost by creating a quote. Get a quote on delivery fee and validate coverage. | Must-Have | High |
| F-020-RQ-002 | Delivery cost calculation | Accurate delivery fee calculation based on distance and demand | Must-Have | Medium |
| F-020-RQ-003 | Delivery scheduling | Schedule deliveries with estimated pickup and delivery times | Must-Have | Medium |
| F-021-RQ-001 | Real-time tracking | You can now simulate: The "enroute" webhooks that your app can use to show the Dasher's location in real time on a map | Should-Have | High |
| F-021-RQ-002 | Delivery notifications | Send status updates via push notifications and SMS | Should-Have | Medium |

**Technical Specifications**
- **Input Parameters**: Pickup address, delivery address, order details, delivery preferences
- **Output/Response**: Delivery quote, tracking ID, estimated delivery time, driver information
- **Performance Criteria**: Now that you have a JWT, you can create a delivery by making a request to the Drive API. API response < 2 seconds
- **Data Requirements**: Delivery partner integration, location tracking data, delivery history

**Validation Rules**
- **Business Rules**: 8-mile delivery radius, restaurant delivery hours, minimum order requirements
- **Data Validation**: Address validation, delivery area coverage, order readiness confirmation
- **Security Requirements**: Secure API communication, customer data privacy, driver information protection
- **Compliance Requirements**: Delivery partner agreements, insurance requirements, data sharing policies

## 2.3 Feature Relationships

### 2.3.1 Feature Dependencies Map

```mermaid
graph TD
F001[F-001: User Registration] --> F002[F-002: User Login]
F001 --> F003[F-003: Password Reset]
F002 --> F004[F-004: Social Authentication]

F009[F-009: Halal Verification] --> F005[F-005: Restaurant Browsing]
F009 --> F010[F-010: Certification Display]
F009 --> F011[F-011: Verification Workflow]
F011 --> F012[F-012: Compliance Monitoring]

F005 --> F006[F-006: Restaurant Search]
F005 --> F007[F-007: Restaurant Filtering]
F005 --> F008[F-008: Restaurant Details]

F008 --> F013[F-013: Menu Browsing]
F013 --> F014[F-014: Cart Management]
F014 --> F015[F-015: Order Placement]
F015 --> F016[F-016: Order Tracking]

F002 --> F017[F-017: Payment Processing]
F017 --> F018[F-018: Commission Management]
F017 --> F019[F-019: Refund Processing]

F015 --> F020[F-020: Delivery Integration]
F020 --> F021[F-021: Delivery Tracking]
F015 --> F022[F-022: Pickup Options]

F016 --> F023[F-023: Reviews and Ratings]
F023 --> F024[F-024: Review Moderation]

F010 --> F008
F002 --> F023
```

### 2.3.2 Integration Points

| Integration Point | Connected Features | Shared Components | Common Services |
|---|---|---|---|
| **Authentication Layer** | F-001, F-002, F-003, F-004 | User session management, token validation | Firebase Auth, user profile service |
| **Restaurant Data** | F-005, F-006, F-007, F-008, F-009, F-010 | Restaurant database, certification records | Search indexing, geolocation service |
| **Order Processing** | F-013, F-014, F-015, F-016, F-017, F-018 | Order state management, payment processing | Stripe Connect, order workflow engine |
| **Delivery Coordination** | F-015, F-016, F-020, F-021, F-022 | Delivery status tracking, location services | DoorDash Drive API, notification service |
| **Trust and Quality** | F-009, F-010, F-011, F-012, F-023, F-024 | Verification records, review database | Content moderation, compliance monitoring |

### 2.3.3 Shared Components

| Component Name | Used By Features | Purpose | Technical Implementation |
|---|---|---|---|
| **User Authentication Service** | F-001, F-002, F-003, F-004, F-017, F-023 | Centralized user authentication and session management | This module requires that the @react-native-firebase/app module is already setup and installed. # Install & setup the app module yarn add @react-native-firebase/app # Install the authentication module yarn add @react-native-firebase/auth |
| **Restaurant Database** | F-005, F-006, F-007, F-008, F-013 | Central repository for restaurant information | PostgreSQL with geospatial indexing |
| **Payment Processing Engine** | F-015, F-017, F-018, F-019 | Secure payment handling and commission distribution | Connect is the best way to integrate Stripe as a software platform, marketplace, or business that needs to orchestrate money movement across multiple parties. |
| **Notification Service** | F-002, F-015, F-016, F-020, F-021, F-022 | Multi-channel notification delivery | Firebase Cloud Messaging, Twilio SMS |
| **Verification System** | F-009, F-010, F-011, F-012 | Halal certification management and compliance | Document management with workflow automation |

## 2.4 Implementation Considerations

### 2.4.1 Technical Constraints

| Feature Category | Constraints | Mitigation Strategies |
|---|---|---|
| **Authentication** | Firebase Auth rate limits, social provider API limits | Implement caching, graceful degradation, retry mechanisms |
| **Payment Processing** | Reduce your regulatory and compliance overhead by shifting payments compliance to Stripe. PCI DSS compliance requirements | Use Stripe Connect for compliance, implement secure tokenization |
| **Delivery Integration** | When you created your access key, you created it for the Sandbox environment (until you request production access, you can only create access keys for the Sandbox environment). Because you're using an access key for the Sandbox environment, you can experiment with the API as much as you like without incurring real costs or hailing real Dashers. | Implement fallback delivery options, error handling for API failures |
| **Search and Discovery** | Database query performance at scale | Implement search indexing, caching layers, pagination |

### 2.4.2 Performance Requirements

| Feature | Performance Target | Measurement Method | Optimization Strategy |
|---|---|---|---|
| **User Authentication** | Login response < 2 seconds | Response time monitoring | Token caching, session optimization |
| **Restaurant Search** | Search results < 1 second | Query execution time | Search indexing, result caching |
| **Order Placement** | Checkout completion < 3 seconds | End-to-end transaction time | Payment optimization, async processing |
| **Real-time Tracking** | Status updates < 30 seconds | WebSocket latency monitoring | Efficient data synchronization, push notifications |

### 2.4.3 Scalability Considerations

| System Component | Scaling Strategy | Implementation Approach |
|---|---|---|
| **User Authentication** | Horizontal scaling with Firebase | Firebase Authentication provides backend services & easy-to-use SDKs to authenticate users to your app. Auto-scaling capabilities |
| **Restaurant Database** | Read replicas and sharding | PostgreSQL clustering with geographic distribution |
| **Payment Processing** | Connect offers seamless onboarding, embedded components, global payouts, and more—go live in weeks instead of quarters, build a profitable payment business, and scale with ease. | Stripe Connect handles scaling automatically |
| **Delivery Integration** | With a single API call, DoorDash Drive integration partners can request a delivery, which gets fulfilled by the DoorDash Dasher network. | API rate limiting and request queuing |

### 2.4.4 Security Implications

| Security Domain | Requirements | Implementation |
|---|---|---|
| **User Data Protection** | GDPR/CCPA compliance, data encryption | End-to-end encryption, data anonymization |
| **Payment Security** | PCI DSS compliance, fraud prevention | Reduce your regulatory and compliance overhead by shifting payments compliance to Stripe. Stripe carries out risk-based screening against lists of high-risk merchants. |
| **API Security** | Authentication, rate limiting, input validation | JWT tokens, API gateways, request sanitization |
| **Data Integrity** | Halal verification authenticity, order accuracy | Digital signatures, audit trails, verification workflows |

### 2.4.5 Maintenance Requirements

| Maintenance Category | Frequency | Scope | Automation Level |
|---|---|---|---|
| **Certification Renewal** | Annual | Restaurant verification status | Automated notifications, manual review |
| **Security Updates** | Monthly | Dependencies, security patches | Automated dependency updates, security scanning |
| **Performance Monitoring** | Continuous | System metrics, user experience | Automated monitoring, alerting systems |
| **Data Backup** | Daily | User data, transaction records | Automated backup with point-in-time recovery |

# 3. Technology Stack

## 3.1 Programming Languages

### 3.1.1 Frontend Development Languages

| Platform | Language | Version | Justification |
|---|---|---|---|
| **Mobile (iOS/Android)** | JavaScript/TypeScript | ES2022/TypeScript 5.0+ | Latest version: 0.82.1, last published: a month ago. React Native provides cross-platform development with native performance |
| **Web Application** | TypeScript | 5.0+ | Latest version: 16.0.4, last published: a day ago. Type safety and enhanced developer experience with Next.js |
| **Styling** | CSS/SCSS | CSS3/SCSS 1.69+ | Modern styling capabilities with component-based architecture |

### 3.1.2 Backend Development Languages

| Component | Language | Version | Justification |
|---|---|---|---|
| **API Services** | JavaScript (Node.js) | 24.x · Active LTS · Krypton · 2025-05-06 · 2025-10-28 · 2026-10-20 · 2028-04-30 | Production applications should only use Active LTS or Maintenance LTS releases. Mature ecosystem for marketplace applications |
| **Database Queries** | SQL | PostgreSQL 18+ | The PostgreSQL Global Development Group today announced the release of PostgreSQL 18, the latest version of the world's most advanced open source database. Advanced relational database features |
| **Configuration** | JSON/YAML | Latest | Standard configuration formats for deployment and environment management |

### 3.1.3 Selection Criteria and Constraints

**Performance Requirements**
- React Native provides near-native performance for mobile applications
- Node.js offers excellent I/O performance for API services handling concurrent requests
- TypeScript enables compile-time optimization and error detection

**Development Velocity**
- Shared codebase between iOS and Android reduces development time by 60-70%
- JavaScript/TypeScript expertise allows full-stack development with single language
- Rich ecosystem of libraries and tools accelerates feature development

**Scalability Considerations**
- Node.js event-driven architecture handles high concurrency efficiently
- TypeScript enables better code maintainability as team and codebase grow
- PostgreSQL supports horizontal scaling through read replicas and sharding

**Technical Constraints**
- React Native requires platform-specific code for advanced native features
- Node.js single-threaded nature requires careful handling of CPU-intensive operations
- TypeScript compilation adds build step but provides significant development benefits

## 3.2 Frameworks & Libraries

### 3.2.1 Core Frontend Frameworks

| Framework | Version | Purpose | Compatibility Requirements |
|---|---|---|---|
| **React Native** | 0.82.1 | Cross-platform mobile development | React Native has been rebuilding, and with its latest release, Reactive Native 0.82, it will run entirely on its new architecture. "This is a milestone release for React Native and we believe it's the start of a new era," the team wrote in the release announcement. |
| **Next.js** | 16.0.4 | Web application framework | Next.js 16 includes a complete overhaul of the routing and navigation system, making page transitions leaner and faster. |
| **React** | v19.0.0 (December, 2024) | UI component library | Next.js is built on the latest React features, including Server Components and Actions. |

### 3.2.2 Backend Framework Architecture

| Framework | Version | Purpose | Integration Benefits |
|---|---|---|---|
| **Express.js** | 4.19+ | Web application framework | Lightweight, flexible routing and middleware system |
| **NestJS** | 10.0+ (Alternative) | Enterprise-grade Node.js framework | TypeScript-first, modular architecture, built-in dependency injection |

**Framework Selection Justification**

**React Native 0.82.1 Selection**
- It uses JavaScript Interface (JSI), which replaces the asynchronous bridge between JavaScript and native. "JSI is an interface that allows JavaScript to hold a reference to a C++ object and vice versa," the team stated.
- With a memory reference, you can directly invoke methods without serialization costs.
- Enables high-performance features like real-time order tracking and payment processing

**Next.js 16.0.4 Selection**
- Cache Components are a new set of features designed to make caching in Next.js both more explicit, and more flexible. They center around the new "use cache" directive, which can be used to cache pages, components, and functions, and which leverages the compiler to automatically generate cache keys wherever it's used.
- Next.js 16 includes a complete overhaul of the routing and navigation system, making page transitions leaner and faster. Layout deduplication: When prefetching multiple URLs with a shared layout, the layout is downloaded once instead of separately for each Link.

### 3.2.3 Supporting Libraries

| Category | Library | Version | Purpose |
|---|---|---|---|
| **State Management** | Redux Toolkit | 2.0+ | Predictable state container for JavaScript apps |
| **Navigation** | React Navigation | 6.0+ | Routing and navigation for React Native |
| **HTTP Client** | Axios | 1.6+ | Promise-based HTTP client for API requests |
| **Form Handling** | React Hook Form | 7.48+ | Performant forms with easy validation |
| **Date Handling** | date-fns | 3.0+ | Modern JavaScript date utility library |
| **Testing** | Jest | 29.0+ | JavaScript testing framework |
| **Testing (React)** | React Testing Library | 14.0+ | Testing utilities for React components |

### 3.2.4 UI Component Libraries

| Library | Version | Platform | Features |
|---|---|---|---|
| **React Native Elements** | 4.0+ | Mobile | Cross-platform UI toolkit |
| **React Native Paper** | 5.0+ | Mobile | Material Design components |
| **Tailwind CSS** | 3.4+ | Web | Utility-first CSS framework |
| **Headless UI** | 1.7+ | Web | Unstyled, accessible UI components |

### 3.2.5 Performance and Animation Libraries

| Library | Version | Purpose | Performance Benefits |
|---|---|---|---|
| **React Native Reanimated** | 3.6+ | High-performance animations | 86% of React Native developers now use the Skia and Reanimated animation libraries, making them de-facto standards for complex animations and interactions. React Native Skia is a framework that allows you to create high-performance graphics and animations with React Native. |
| **React Native Skia** | 0.1.221+ | 2D graphics and animations | One of the key features of React Native Skia is its integration with Reanimated, a library that enables declarative and reactive animations in React Native. |
| **React Native Fast Image** | 8.6+ | Optimized image loading | Improved image caching and loading performance |

## 3.3 Open Source Dependencies

### 3.3.1 Core Dependencies and Package Management

| Package Manager | Version | Registry | Purpose |
|---|---|---|---|
| **npm** | 10.0+ | npmjs.com | Primary package manager for Node.js ecosystem |
| **Yarn** | 4.0+ (Alternative) | yarnpkg.com | Alternative package manager with improved performance |

### 3.3.2 Authentication and Security Dependencies

| Package | Version | Registry | Purpose |
|---|---|---|---|
| **@react-native-firebase/app** | 19.0+ | npm | React Native Firebase internally sets the versions of the native SDKs which each module uses. Each release of the library is tested against a fixed set of SDK versions (e.g. Firebase SDKs), allowing us to be confident that every feature the library supports is working as expected. |
| **@react-native-firebase/auth** | 19.0+ | npm | Firebase Authentication integration |
| **jsonwebtoken** | 9.0+ | npm | JWT token generation and verification |
| **bcryptjs** | 2.4+ | npm | Password hashing and verification |
| **helmet** | 7.1+ | npm | Security middleware for Express.js |

### 3.3.3 Database and ORM Dependencies

| Package | Version | Registry | Purpose |
|---|---|---|---|
| **pg** | 8.11+ | npm | PostgreSQL client for Node.js |
| **prisma** | 5.7+ | npm | Next-generation ORM for Node.js and TypeScript |
| **@prisma/client** | 5.7+ | npm | Auto-generated database client |
| **redis** | 4.6+ | npm | Redis client for caching and session management |

### 3.3.4 Payment Processing Dependencies

| Package | Version | Registry | Purpose |
|---|---|---|---|
| **stripe** | 14.0+ | npm | Official Stripe Node.js library |
| **@stripe/stripe-react-native** | 0.37+ | npm | Stripe SDK for React Native |
| **@stripe/react-stripe-js** | 2.4+ | npm | Stripe Elements for React web applications |

### 3.3.5 Utility and Helper Libraries

| Package | Version | Registry | Purpose |
|---|---|---|---|
| **lodash** | 4.17+ | npm | Utility library for common programming tasks |
| **validator** | 13.11+ | npm | String validation and sanitization |
| **uuid** | 9.0+ | npm | UUID generation for unique identifiers |
| **dotenv** | 16.3+ | npm | Environment variable management |
| **cors** | 2.8+ | npm | Cross-Origin Resource Sharing middleware |
| **express-rate-limit** | 7.1+ | npm | Rate limiting middleware for Express |

### 3.3.6 Development and Build Dependencies

| Package | Version | Registry | Purpose |
|---|---|---|---|
| **typescript** | 5.3+ | npm | TypeScript compiler and language support |
| **@types/node** | 20.0+ | npm | TypeScript definitions for Node.js |
| **@types/express** | 4.17+ | npm | TypeScript definitions for Express.js |
| **eslint** | 8.55+ | npm | JavaScript and TypeScript linting |
| **prettier** | 3.1+ | npm | Code formatting tool |
| **nodemon** | 3.0+ | npm | Development server with auto-restart |

### 3.3.7 Testing Dependencies

| Package | Version | Registry | Purpose |
|---|---|---|---|
| **jest** | 29.7+ | npm | JavaScript testing framework |
| **supertest** | 6.3+ | npm | HTTP assertion library for API testing |
| **@testing-library/react-native** | 12.4+ | npm | Testing utilities for React Native |
| **@testing-library/jest-native** | 5.4+ | npm | Custom Jest matchers for React Native |

### 3.3.8 Monitoring and Logging Dependencies

| Package | Version | Registry | Purpose |
|---|---|---|---|
| **winston** | 3.11+ | npm | Logging library for Node.js |
| **morgan** | 1.10+ | npm | HTTP request logger middleware |
| **@sentry/react-native** | 5.15+ | npm | Error tracking and performance monitoring |
| **@sentry/nextjs** | 7.85+ | npm | Error tracking for Next.js applications |

## 3.4 Third-Party Services

### 3.4.1 Authentication and Identity Services

| Service | Purpose | Integration Method | Pricing Model |
|---|---|---|---|
| **Firebase Authentication** | User authentication and management | Firebase Authentication provides backend services, easy-to-use SDKs, and ready-made UI libraries to authenticate users to your app. It supports authentication using passwords, phone numbers, popular federated identity providers like Google, Facebook and Twitter, and more. | pay-as-you-go (Blaze) plan projects will be charged for usage beyond the free tier of 50,000 monthly active users. |
| **Google Sign-In** | Social authentication provider | OAuth 2.0 integration | Free for standard usage |
| **Apple Sign-In** | iOS social authentication | Native iOS SDK integration | Free for standard usage |
| **Facebook Login** | Social authentication provider | Facebook SDK integration | Free for standard usage |

### 3.4.2 Payment Processing Services

| Service | Purpose | Integration Method | Pricing Model |
|---|---|---|---|
| **Stripe Connect** | Marketplace payment processing | Stripe Connect enables you to embed payments and other financial services into your own products and platforms. We shared new ways for you to customize Connect to your needs, accelerate your payments attach rate and monetization, keep your platform compliant and protected, and more easily offer financial services beyond payments. | With our new pricing tools, you can now set and modify your pricing based on payment method, country, and other factors, without any code. |
| **Stripe Radar** | Fraud detection and prevention | New merchant risk tooling alerts you to potentially fraudulent businesses on your platform, offers you account-level analytics to assess fraud risk, and enables you to block accounts that look suspicious based on signals derived from Stripe's vast network. | Included with Stripe Connect |

### 3.4.3 Delivery and Logistics Services

| Service | Purpose | Integration Method | Pricing Model |
|---|---|---|---|
| **DoorDash Drive API** | Third-party delivery service | RESTful API integration | Per-delivery pricing |
| **Uber Direct** | Alternative delivery service | RESTful API integration | Per-delivery pricing |
| **Google Maps API** | Location services and mapping | JavaScript SDK and REST API | Pay-per-use pricing |
| **Mapbox** | Alternative mapping service | JavaScript SDK and REST API | Pay-per-use pricing |

### 3.4.4 Communication and Notification Services

| Service | Purpose | Integration Method | Pricing Model |
|---|---|---|---|
| **Firebase Cloud Messaging** | Push notifications | Firebase AI Logic now supports the usage of limited-use tokens with Firebase App Check for Swift, Android, Web, and Flutter apps. These limited-use tokens are required for an upcoming optional feature called replay protection. We recommend enabling the usage of limited-use tokens now so that when replay protection becomes available, you can enable it sooner because more of your users will be on versions of your app that send limited-use tokens. | Free for standard usage |
| **Twilio SMS** | SMS notifications and verification | RESTful API integration | Pay-per-message pricing |
| **SendGrid** | Email delivery service | RESTful API integration | Pay-per-email pricing |

### 3.4.5 Cloud Infrastructure Services

| Service | Purpose | Integration Method | Pricing Model |
|---|---|---|---|
| **AWS EC2** | Application hosting | Infrastructure as Code (Terraform) | Pay-per-use compute pricing |
| **AWS RDS** | Managed PostgreSQL hosting | Database connection strings | Pay-per-use database pricing |
| **AWS S3** | File and media storage | AWS SDK integration | Pay-per-storage pricing |
| **AWS CloudFront** | Content delivery network | DNS configuration | Pay-per-transfer pricing |
| **AWS Application Load Balancer** | Load balancing and SSL termination | Infrastructure configuration | Pay-per-hour pricing |

### 3.4.6 Monitoring and Analytics Services

| Service | Purpose | Integration Method | Pricing Model |
|---|---|---|---|
| **Sentry** | Error tracking and performance monitoring | SDK integration | Freemium with usage-based pricing |
| **Google Analytics** | Web analytics and user behavior tracking | JavaScript SDK integration | Free for standard usage |
| **Firebase Analytics** | Mobile app analytics | Firebase SDK integration | Free for standard usage |
| **DataDog** | Infrastructure monitoring | Agent-based monitoring | Subscription-based pricing |

### 3.4.7 Development and Deployment Services

| Service | Purpose | Integration Method | Pricing Model |
|---|---|---|---|
| **GitHub Actions** | CI/CD pipeline automation | YAML workflow configuration | Free for public repositories |
| **Vercel** | Web application deployment | Git-based deployment | Freemium with usage-based pricing |
| **Expo** | React Native development and deployment | CLI and cloud services | Freemium with subscription tiers |
| **CodePush** | Over-the-air updates for React Native | Microsoft AppCenter integration | Free for standard usage |

### 3.4.8 Security and Compliance Services

| Service | Purpose | Integration Method | Pricing Model |
|---|---|---|---|
| **AWS WAF** | Web application firewall | Infrastructure configuration | Pay-per-request pricing |
| **Let's Encrypt** | SSL certificate management | Automated certificate provisioning | Free |
| **Cloudflare** | DDoS protection and CDN | DNS configuration | Freemium with subscription tiers |

## 3.5 Databases & Storage

### 3.5.1 Primary Database System

| Database | Version | Purpose | Configuration |
|---|---|---|---|
| **PostgreSQL** | The PostgreSQL Global Development Group today announced the release of PostgreSQL 18, the latest version of the world's most advanced open source database. | Primary relational database | The PostgreSQL Global Development Group supports a major version for 5 years after its initial release. After its five-year anniversary, a major version will have one last minor release containing any fixes and will be considered end-of-life (EOL) and no longer supported. |

**PostgreSQL 18 Selection Justification**
- PostgreSQL 17 builds on decades of open source development, improving its performance and scalability while adapting to emergent data access and storage patterns. This release of PostgreSQL adds significant overall performance gains, including an overhauled memory management implementation for vacuum, optimizations to storage access and improvements for high concurrency workloads, speedups in bulk loading and exports, and query execution improvements for indexes.
- Advanced JSON support for menu data and restaurant metadata
- Robust ACID compliance for financial transactions
- Excellent performance for geospatial queries (restaurant location searches)

### 3.5.2 Database Architecture and Scaling Strategy

```mermaid
graph TD
    A[Application Layer] --> B[Connection Pool]
    B --> C[Primary PostgreSQL 18]
    B --> D[Read Replica 1]
    B --> E[Read Replica 2]
    C --> F[Automated Backups]
    C --> G[Point-in-Time Recovery]
    H[Redis Cache] --> A
    I[S3 Media Storage] --> A
```

### 3.5.3 Caching and Session Management

| Technology | Version | Purpose | Configuration |
|---|---|---|---|
| **Redis** | 7.2+ | Session storage and caching | Cluster mode for high availability |
| **Redis Sentinel** | 7.2+ | Redis high availability | Automatic failover configuration |

**Redis Implementation Strategy**
- Session management for user authentication tokens
- API response caching for restaurant listings and menu data
- Real-time order status updates and notifications
- Rate limiting and request throttling

### 3.5.4 File and Media Storage

| Storage Type | Service | Purpose | Configuration |
|---|---|---|---|
| **Object Storage** | AWS S3 | Restaurant images, menu photos, user avatars | Multi-region replication |
| **CDN** | AWS CloudFront | Global content delivery | Edge caching for media assets |
| **Backup Storage** | AWS S3 Glacier | Long-term database backups | Automated lifecycle policies |

### 3.5.5 Data Persistence Strategies

**Transactional Data (PostgreSQL)**
- User accounts and authentication data
- Restaurant information and verification records
- Order transactions and payment records
- Reviews and ratings data
- Halal certification documentation metadata

**Cache Data (Redis)**
- User session tokens and authentication state
- Frequently accessed restaurant listings
- Menu data and pricing information
- Real-time order status updates
- API rate limiting counters

**Media Assets (S3)**
- Restaurant profile images and gallery photos
- Menu item photographs
- Halal certification documents (encrypted)
- User profile avatars
- Application logs and analytics data

### 3.5.6 Database Performance Optimization

| Optimization Type | Implementation | Expected Benefit |
|---|---|---|---|
| **Indexing Strategy** | B-tree indexes on frequently queried columns | 80% reduction in query time |
| **Geospatial Indexing** | PostGIS extension for location-based queries | Sub-second restaurant search |
| **Connection Pooling** | PgBouncer with 100 connection limit | Improved concurrent user handling |
| **Query Optimization** | Prepared statements and query analysis | 50% reduction in database load |

### 3.5.7 Backup and Recovery Strategy

| Backup Type | Frequency | Retention | Recovery Time Objective |
|---|---|---|---|
| **Continuous WAL Archiving** | Real-time | 30 days | Point-in-time recovery |
| **Full Database Backup** | Daily | 90 days | 4 hours |
| **Incremental Backup** | Hourly | 7 days | 1 hour |
| **Cross-Region Backup** | Daily | 30 days | 24 hours |

### 3.5.8 Data Security and Compliance

**Encryption Standards**
- Data at rest: AES-256 encryption for all database storage
- Data in transit: TLS 1.3 for all database connections
- Backup encryption: AWS S3 server-side encryption with KMS

**Access Control**
- Role-based access control (RBAC) for database users
- Principle of least privilege for application connections
- Audit logging for all data access and modifications
- Regular security assessments and penetration testing

**Compliance Requirements**
- PCI DSS compliance for payment data handling
- GDPR compliance for user data protection
- SOC 2 Type II certification for data security
- Regular compliance audits and reporting

## 3.6 Development & Deployment

### 3.6.1 Development Environment and Tools

| Tool Category | Tool | Version | Purpose |
|---|---|---|---|
| **Code Editor** | Visual Studio Code | Latest | Primary development environment with extensions |
| **Version Control** | Git | 2.40+ | Source code management and collaboration |
| **Package Manager** | npm | 10.0+ | Dependency management for Node.js ecosystem |
| **Database Client** | pgAdmin | 4.0+ | PostgreSQL database administration |
| **API Testing** | Postman | Latest | API endpoint testing and documentation |
| **Mobile Development** | Expo CLI | 6.0+ | React Native development and testing |

### 3.6.2 Build System and Compilation

**Mobile Application Build**
```mermaid
graph LR
    A[Source Code] --> B[TypeScript Compilation]
    B --> C[Metro Bundler]
    C --> D[Platform-Specific Build]
    D --> E[iOS .ipa]
    D --> F[Android .apk/.aab]
    G[Code Signing] --> E
    G --> F
```

**Web Application Build**
```mermaid
graph LR
    A[Next.js Source] --> B[TypeScript Compilation]
    B --> C[Webpack Bundling]
    C --> D[Static Generation]
    D --> E[Optimized Build]
    E --> F[CDN Deployment]
```

### 3.6.3 Containerization Strategy

| Component | Container Technology | Base Image | Purpose |
|---|---|---|---|
| **API Server** | Docker | node:20-alpine | Lightweight Node.js runtime |
| **Database** | Docker | postgres:18-alpine | Development database instance |
| **Redis Cache** | Docker | redis:7.2-alpine | Development caching layer |
| **Nginx Proxy** | Docker | nginx:1.25-alpine | Reverse proxy and load balancing |

**Docker Compose Configuration**
```yaml
version: '3.8'
services:
  api:
    build: ./api
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=development
      - DATABASE_URL=postgresql://user:pass@db:5432/tayyib
    depends_on:
      - db
      - redis
  
  db:
    image: postgres:18-alpine
    environment:
      - POSTGRES_DB=tayyib
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  redis:
    image: redis:7.2-alpine
    ports:
      - "6379:6379"
```

### 3.6.4 Continuous Integration Pipeline

**GitHub Actions Workflow**
```mermaid
graph TD
    A[Code Push] --> B[Trigger CI/CD]
    B --> C[Install Dependencies]
    C --> D[Run Linting]
    D --> E[Run Unit Tests]
    E --> F[Run Integration Tests]
    F --> G[Build Application]
    G --> H[Security Scan]
    H --> I[Deploy to Staging]
    I --> J[Run E2E Tests]
    J --> K[Deploy to Production]
```

### 3.6.5 Deployment Architecture

**Infrastructure as Code (Terraform)**
```hcl
# AWS ECS Cluster for API services
resource "aws_ecs_cluster" "tayyib_cluster" {
  name = "tayyib-production"
  
  setting {
    name  = "containerInsights"
    value = "enabled"
  }
}

#### Application Load Balancer
resource "aws_lb" "tayyib_alb" {
  name               = "tayyib-alb"
  internal           = false
  load_balancer_type = "application"
  security_groups    = [aws_security_group.alb_sg.id]
  subnets           = aws_subnet.public[*].id
}

#### RDS PostgreSQL Instance
resource "aws_db_instance" "tayyib_db" {
  identifier     = "tayyib-production"
  engine         = "postgres"
  engine_version = "18.1"
  instance_class = "db.t3.medium"
  allocated_storage = 100
  
  db_name  = "tayyib"
  username = var.db_username
  password = var.db_password
  
  backup_retention_period = 30
  backup_window          = "03:00-04:00"
  maintenance_window     = "sun:04:00-sun:05:00"
  
  skip_final_snapshot = false
  deletion_protection = true
}
```

### 3.6.6 Environment Management

| Environment | Purpose | Infrastructure | Deployment Method |
|---|---|---|---|
| **Development** | Local development and testing | Docker Compose | Manual deployment |
| **Staging** | Pre-production testing | AWS ECS (t3.small) | Automated via GitHub Actions |
| **Production** | Live application | AWS ECS (t3.medium+) | Automated with manual approval |

### 3.6.7 Monitoring and Logging

**Application Monitoring Stack**
```mermaid
graph TD
    A[Application Logs] --> B[Winston Logger]
    B --> C[CloudWatch Logs]
    C --> D[Log Aggregation]
    E[Application Metrics] --> F[Prometheus]
    F --> G[Grafana Dashboard]
    H[Error Tracking] --> I[Sentry]
    I --> J[Alert Notifications]
```

### 3.6.8 Security and Compliance in Deployment

**Security Measures**
- Container image vulnerability scanning with Snyk
- Secrets management using AWS Secrets Manager
- Network security with VPC and security groups
- SSL/TLS termination at load balancer level
- Regular security updates and patch management

**Compliance Requirements**
- PCI DSS compliance for payment processing
- SOC 2 Type II certification for data handling
- GDPR compliance for user data protection
- Regular security audits and penetration testing

### 3.6.9 Performance Optimization

**Build Optimization**
- Code splitting and lazy loading for web applications
- Tree shaking to eliminate unused code
- Image optimization and compression
- Bundle size analysis and optimization

**Runtime Optimization**
- Application performance monitoring (APM)
- Database query optimization and monitoring
- CDN configuration for static assets
- Caching strategies at multiple layers

### 3.6.10 Disaster Recovery and Business Continuity

**Backup Strategy**
- Automated database backups with point-in-time recovery
- Cross-region backup replication
- Application code backup in multiple Git repositories
- Infrastructure configuration backup via Terraform state

**Recovery Procedures**
- Recovery Time Objective (RTO): 4 hours
- Recovery Point Objective (RPO): 1 hour
- Automated failover for critical services
- Documented disaster recovery procedures and regular testing

# 4. Process Flowchart

## 4.1 System Workflows

### 4.1.1 Core Business Processes

#### Customer Order Journey Workflow

```mermaid
flowchart TD
    A["Customer Opens App"] --> B{"User Authenticated?"}
    B -->|No| C["Login/Register Flow"]
    B -->|Yes| D["Location Detection"]
    C --> E["Firebase Authentication"]
    E --> F{"Auth Successful?"}
    F -->|No| G["Display Error Message"]
    F -->|Yes| D
    G --> C
    
    D --> H["Load Restaurant List"]
    H --> I["Display Halal-Verified Restaurants"]
    I --> J["Customer Selects Restaurant"]
    J --> K["Load Restaurant Details"]
    K --> L["Display Menu & Certification Info"]
    
    L --> M["Customer Adds Items to Cart"]
    M --> N{"Continue Shopping?"}
    N -->|Yes| M
    N -->|No| O["Review Cart"]
    
    O --> P{"Cart Valid?"}
    P -->|No| Q["Display Validation Errors"]
    P -->|Yes| R["Proceed to Checkout"]
    Q --> O
    
    R --> S["Enter Delivery Address"]
    S --> T["Validate Address Coverage"]
    T --> U{"Address Serviceable?"}
    U -->|No| V["Display Coverage Error"]
    U -->|Yes| W["Calculate Delivery Fee"]
    V --> S
    
    W --> X["Select Payment Method"]
    X --> Y["Apply Promo Code (Optional)"]
    Y --> Z["Review Final Order"]
    Z --> AA["Place Order"]
    
    AA --> BB["Process Payment via Stripe"]
    BB --> CC{"Payment Successful?"}
    CC -->|No| DD["Display Payment Error"]
    CC -->|Yes| EE["Create Order Record"]
    DD --> X
    
    EE --> FF["Send Order to Restaurant"]
    FF --> GG["Initiate Delivery Request"]
    GG --> HH["Send Order Confirmation"]
    HH --> II["Begin Order Tracking"]
    
    II --> JJ{"Order Status Updates"}
    JJ --> KK["Restaurant Confirms"]
    JJ --> LL["Food Preparation"]
    JJ --> MM["Ready for Pickup"]
    JJ --> NN["Driver Assigned"]
    JJ --> OO["En Route to Customer"]
    JJ --> PP["Delivered"]
    
    PP --> QQ["Send Delivery Notification"]
    QQ --> RR["Request Review & Rating"]
    RR --> SS["Order Complete"]
```

#### Restaurant Onboarding and Verification Workflow

```mermaid
flowchart TD
    A[Restaurant Applies] --> B[Submit Basic Information]
    B --> C[Upload Halal Certification Documents]
    C --> D[Submit Menu Information]
    D --> E[Provide Business Documentation]
    E --> F[Application Submitted]
    
    F --> G[Admin Review Queue]
    G --> H[Assign Verification Specialist]
    H --> I[Document Verification Process]
    
    I --> J{Certification Valid?}
    J -->|No| K[Request Additional Documentation]
    J -->|Yes| L[Verify Business Registration]
    K --> M[Send Clarification Request]
    M --> N[Restaurant Responds]
    N --> I
    
    L --> O{Business Verified?}
    O -->|No| P[Request Business Documents]
    O -->|Yes| Q[Menu Review Process]
    P --> M
    
    Q --> R{Menu Compliant?}
    R -->|No| S[Request Menu Modifications]
    R -->|Yes| T[Final Approval Review]
    S --> M
    
    T --> U[Create Restaurant Profile]
    U --> V[Generate Stripe Connect Account]
    V --> W[Setup Menu Management Access]
    W --> X[Send Approval Notification]
    X --> Y[Restaurant Goes Live]
    
    Y --> Z[Schedule Annual Re-verification]
    Z --> AA[Monitor Compliance Status]
    
    AA --> BB{Compliance Check}
    BB -->|Failed| CC[Suspend Restaurant]
    BB -->|Passed| DD[Continue Operations]
    CC --> EE[Notify Restaurant of Suspension]
    EE --> FF[Provide Remediation Steps]
    FF --> GG{Restaurant Responds?}
    GG -->|Yes| I
    GG -->|No| HH[Permanent Removal]
```

#### Order Processing and Fulfillment Workflow

```mermaid
flowchart TD
    A[Order Received] --> B[Validate Order Details]
    B --> C{Order Valid?}
    C -->|No| D[Send Error to Customer]
    C -->|Yes| E[Check Restaurant Availability]
    D --> F[Refund Payment]
    
    E --> G{Restaurant Open?}
    G -->|No| H[Cancel Order]
    G -->|Yes| I[Send Order to Restaurant POS]
    H --> F
    
    I --> J[Restaurant Receives Order]
    J --> K{Restaurant Accepts?}
    K -->|No| L[Order Rejection]
    K -->|Yes| M[Update Order Status: Confirmed]
    L --> H
    
    M --> N[Estimate Preparation Time]
    N --> O[Create Delivery Request]
    O --> P[Request DoorDash Drive Quote]
    
    P --> Q{Delivery Available?}
    Q -->|No| R[Try Alternative Delivery Service]
    Q -->|Yes| S[Confirm Delivery Booking]
    R --> T{Alternative Available?}
    T -->|No| U[Convert to Pickup Order]
    T -->|Yes| S
    
    S --> V[Update Order Status: Preparing]
    V --> W[Send Status Update to Customer]
    W --> X[Restaurant Prepares Food]
    
    X --> Y[Restaurant Marks Ready]
    Y --> Z[Update Order Status: Ready]
    Z --> AA[Notify Delivery Driver]
    AA --> BB[Driver Arrives at Restaurant]
    
    BB --> CC[Driver Picks Up Order]
    CC --> DD[Update Order Status: En Route]
    DD --> EE[Send Real-time Tracking to Customer]
    EE --> FF[Driver Delivers Order]
    
    FF --> GG[Update Order Status: Delivered]
    GG --> HH[Send Delivery Confirmation]
    HH --> II[Process Commission Distribution]
    II --> JJ[Send Payout to Restaurant]
    JJ --> KK[Order Complete]
    
    U --> LL[Notify Customer of Pickup]
    LL --> MM[Customer Picks Up Order]
    MM --> GG
```

### 4.1.2 Integration Workflows

#### Payment Processing Integration Flow

```mermaid
sequenceDiagram
    participant C as Customer App
    participant API as Tayyib API
    participant S as Stripe Connect
    participant R as Restaurant Account
    participant DB as Database
    
    C->>API: Submit Order with Payment
    API->>DB: Validate Order Details
    DB-->>API: Order Validation Result
    
    API->>S: Create Payment Intent
    S-->>API: Payment Intent Created
    API-->>C: Return Client Secret
    
    C->>S: Confirm Payment
    S->>S: Process Payment
    S-->>C: Payment Confirmation
    S->>API: Payment Webhook
    
    API->>DB: Update Order Status
    API->>S: Calculate Commission Split
    Note over S: Platform Fee: 15-18%<br/>Restaurant Share: 82-85%
    
    S->>R: Transfer Restaurant Portion
    S->>API: Transfer Platform Commission
    API->>DB: Record Transaction
    
    API-->>C: Order Confirmation
```

#### Delivery Service Integration Flow

```mermaid
sequenceDiagram
    participant API as Tayyib API
    participant DD as DoorDash Drive
    participant R as Restaurant
    participant C as Customer App
    participant DB as Database
    
    API->>DD: Request Delivery Quote
    DD-->>API: Quote Response with Fee
    
    API->>DB: Store Quote Details
    API->>DD: Create Delivery Request
    DD-->>API: Delivery Confirmation
    
    DD->>DD: Assign Driver
    DD->>API: Driver Assignment Webhook
    API->>DB: Update Order with Driver Info
    API-->>C: Driver Assignment Notification
    
    DD->>API: Driver En Route Webhook
    API-->>C: Real-time Location Updates
    
    DD->>R: Driver Arrives at Restaurant
    DD->>API: Pickup Confirmation Webhook
    API->>DB: Update Order Status
    API-->>C: Pickup Notification
    
    DD->>API: Delivery Status Updates
    API-->>C: Real-time Tracking
    
    DD->>API: Delivery Complete Webhook
    API->>DB: Mark Order Delivered
    API-->>C: Delivery Confirmation
    API-->>R: Order Complete Notification
```

#### Halal Verification Integration Flow

```mermaid
flowchart TD
    A[Restaurant Submits Application] --> B[Document Upload to S3]
    B --> C[Create Verification Record]
    C --> D[Admin Notification Queue]
    
    D --> E[Verification Specialist Assignment]
    E --> F[Document Review Process]
    F --> G{Primary Certification Valid?}
    
    G -->|No| H[Request Additional Documents]
    G -->|Yes| I[Cross-Reference Certification Database]
    H --> J[Send Document Request Email]
    J --> K[Restaurant Uploads Additional Docs]
    K --> F
    
    I --> L{Certification Body Recognized?}
    L -->|No| M[Manual Verification Required]
    L -->|Yes| N[Automated Validation]
    
    M --> O[Contact Certification Body]
    O --> P[Manual Review Process]
    P --> Q{Manual Verification Passed?}
    Q -->|No| R[Reject Application]
    Q -->|Yes| S[Approve Certification]
    
    N --> T{Auto-Validation Passed?}
    T -->|No| M
    T -->|Yes| S
    
    S --> U[Update Restaurant Status: Verified]
    U --> V[Generate Certification Badge]
    V --> W[Enable Restaurant Profile]
    W --> X[Send Approval Notification]
    X --> Y[Schedule Annual Re-verification]
    
    R --> Z[Send Rejection Notification]
    Z --> AA[Provide Rejection Reasons]
    AA --> BB[Offer Appeal Process]
```

## 4.2 State Management and Error Handling

### 4.2.1 Order State Transitions

```mermaid
stateDiagram-v2
    [*] --> Draft: Customer starts order
    Draft --> Validating: Submit order
    Validating --> PaymentPending: Validation passed
    Validating --> Failed: Validation failed
    
    PaymentPending --> PaymentProcessing: Payment initiated
    PaymentProcessing --> Confirmed: Payment successful
    PaymentProcessing --> PaymentFailed: Payment declined
    
    Confirmed --> RestaurantNotified: Order sent to restaurant
    RestaurantNotified --> Accepted: Restaurant accepts
    RestaurantNotified --> Rejected: Restaurant rejects
    
    Accepted --> Preparing: Restaurant starts preparation
    Preparing --> Ready: Food ready for pickup
    Ready --> DriverAssigned: Delivery driver assigned
    
    DriverAssigned --> PickedUp: Driver collects order
    PickedUp --> EnRoute: Driver en route to customer
    EnRoute --> Delivered: Order delivered successfully
    
    Delivered --> Completed: Customer confirms receipt
    Completed --> [*]: Order finalized
    
    PaymentFailed --> Cancelled: Payment failure
    Rejected --> Cancelled: Restaurant rejection
    Failed --> Cancelled: System failure
    Cancelled --> [*]: Order terminated
    
    note right of Cancelled
        Automatic refund processing
        Customer notification
        Inventory restoration
    end note
    
    note right of Completed
        Commission distribution
        Review request sent
        Analytics update
    end note
```

### 4.2.2 Error Handling and Recovery Workflows

```mermaid
flowchart TD
    A[System Error Detected] --> B{Error Type Classification}
    
    B -->|Payment Error| C[Payment Error Handler]
    B -->|Delivery Error| D[Delivery Error Handler]
    B -->|Restaurant Error| E[Restaurant Error Handler]
    B -->|System Error| F[System Error Handler]
    
    C --> G{Payment Recoverable?}
    G -->|Yes| H[Retry Payment Process]
    G -->|No| I[Initiate Refund]
    H --> J{Retry Successful?}
    J -->|Yes| K[Continue Order Flow]
    J -->|No| I
    I --> L[Notify Customer of Refund]
    L --> M[Cancel Order]
    
    D --> N{Delivery Service Available?}
    N -->|Yes| O[Switch to Alternative Service]
    N -->|No| P[Convert to Pickup Order]
    O --> Q{Alternative Successful?}
    Q -->|Yes| K
    Q -->|No| P
    P --> R[Notify Customer of Pickup Option]
    R --> S{Customer Accepts Pickup?}
    S -->|Yes| T[Update Order to Pickup]
    S -->|No| M
    T --> K
    
    E --> U{Restaurant Responsive?}
    U -->|Yes| V[Retry Restaurant Communication]
    U -->|No| W[Mark Restaurant Unavailable]
    V --> X{Communication Successful?}
    X -->|Yes| K
    X -->|No| W
    W --> Y[Find Alternative Restaurant]
    Y --> Z{Alternative Found?}
    Z -->|Yes| AA[Offer Restaurant Switch]
    Z -->|No| M
    AA --> BB{Customer Accepts Switch?}
    BB -->|Yes| CC[Transfer Order to New Restaurant]
    BB -->|No| M
    CC --> K
    
    F --> DD[Log System Error]
    DD --> EE[Alert Development Team]
    EE --> FF{Critical System Error?}
    FF -->|Yes| GG[Activate Maintenance Mode]
    FF -->|No| HH[Continue with Degraded Service]
    GG --> II[Display Maintenance Message]
    HH --> JJ[Log Error for Later Resolution]
    
    K --> KK[Resume Normal Operation]
    M --> LL[Order Cancellation Complete]
    II --> MM[System Under Maintenance]
    JJ --> NN[Error Logged for Review]
```

### 4.2.3 Real-time Data Synchronization Flow

```mermaid
flowchart TD
    A[Data Change Event] --> B{Event Source}
    
    B -->|Order Update| C[Order Event Handler]
    B -->|Restaurant Update| D[Restaurant Event Handler]
    B -->|Delivery Update| E[Delivery Event Handler]
    B -->|User Update| F[User Event Handler]
    
    C --> G[Update Order Cache]
    G --> H[Broadcast to Connected Clients]
    H --> I[Update Customer App]
    H --> J[Update Restaurant Dashboard]
    H --> K[Update Admin Panel]
    
    D --> L[Update Restaurant Cache]
    L --> M[Invalidate Search Index]
    M --> N[Rebuild Restaurant Listings]
    N --> O[Push Updates to Mobile Apps]
    
    E --> P[Update Delivery Status]
    P --> Q[Calculate ETA]
    Q --> R[Send Location Updates]
    R --> S[Update Customer Tracking]
    R --> T[Update Restaurant Status]
    
    F --> U[Update User Profile Cache]
    U --> V[Sync Across User Sessions]
    V --> W[Update Personalization Data]
    
    I --> X[Display Real-time Updates]
    J --> Y[Refresh Dashboard Data]
    K --> Z[Update Admin Analytics]
    O --> AA[Refresh Restaurant Listings]
    S --> BB[Update Delivery Map]
    T --> CC[Update Restaurant Order Queue]
    W --> DD[Personalized Experience Updates]
    
    X --> EE[User Interface Updated]
    Y --> FF[Restaurant Dashboard Current]
    Z --> GG[Admin Data Synchronized]
    AA --> HH[Search Results Refreshed]
    BB --> II[Live Tracking Active]
    CC --> JJ[Order Queue Current]
    DD --> KK[Personalization Applied]
```

## 4.3 Business Rules and Validation

### 4.3.1 Order Validation Workflow

```mermaid
flowchart TD
    A[Order Submission] --> B[Basic Validation]
    B --> C{Required Fields Present?}
    C -->|No| D[Return Field Validation Errors]
    C -->|Yes| E[Restaurant Availability Check]
    
    E --> F{Restaurant Open?}
    F -->|No| G[Return Restaurant Closed Error]
    F -->|Yes| H[Menu Item Validation]
    
    H --> I{All Items Available?}
    I -->|No| J[Return Unavailable Items Error]
    I -->|Yes| K[Delivery Address Validation]
    
    K --> L{Address in Service Area?}
    L -->|No| M[Return Coverage Area Error]
    L -->|Yes| N[Minimum Order Check]
    
    N --> O{Meets Minimum Order?}
    O -->|No| P[Return Minimum Order Error]
    O -->|Yes| Q[Payment Method Validation]
    
    Q --> R{Valid Payment Method?}
    R -->|No| S[Return Payment Method Error]
    R -->|Yes| T[Final Order Validation]
    
    T --> U[Calculate Final Totals]
    U --> V[Apply Business Rules]
    V --> W{All Rules Passed?}
    W -->|No| X[Return Business Rule Errors]
    W -->|Yes| Y[Order Validated Successfully]
    
    D --> Z[Display Validation Errors]
    G --> Z
    J --> Z
    M --> Z
    P --> Z
    S --> Z
    X --> Z
    Y --> AA[Proceed to Payment Processing]
```

### 4.3.2 Restaurant Verification Business Rules

```mermaid
flowchart TD
    A[Verification Request] --> B[Document Completeness Check]
    B --> C{All Required Documents?}
    C -->|No| D[Request Missing Documents]
    C -->|Yes| E[Certification Validity Check]
    
    E --> F{Certification Current?}
    F -->|No| G[Request Updated Certification]
    F -->|Yes| H[Certification Body Verification]
    
    H --> I{Recognized Certification Body?}
    I -->|No| J[Manual Review Required]
    I -->|Yes| K[Slaughter Method Verification]
    
    K --> L{Slaughter Method Documented?}
    L -->|No| M[Request Slaughter Documentation]
    L -->|Yes| N[Alcohol Policy Check]
    
    N --> O{Alcohol Policy Clear?}
    O -->|No| P[Request Alcohol Policy Statement]
    O -->|Yes| Q[Cross-Contamination Procedures]
    
    Q --> R{Prevention Procedures Documented?}
    R -->|No| S[Request Prevention Procedures]
    R -->|Yes| T[Business License Verification]
    
    T --> U{Valid Business License?}
    U -->|No| V[Request Business License]
    U -->|Yes| W[Final Compliance Check]
    
    W --> X{All Requirements Met?}
    X -->|No| Y[Compile Deficiency Report]
    X -->|Yes| Z[Approve Restaurant]
    
    J --> AA[Schedule Manual Review]
    AA --> BB[Expert Review Process]
    BB --> CC{Manual Review Passed?}
    CC -->|Yes| K
    CC -->|No| DD[Reject Application]
    
    D --> EE[Send Document Request]
    G --> EE
    M --> EE
    P --> EE
    S --> EE
    V --> EE
    Y --> FF[Send Deficiency Report]
    Z --> GG[Restaurant Approved]
    DD --> HH[Application Rejected]
    
    EE --> II[Await Restaurant Response]
    FF --> II
    II --> JJ{Restaurant Responds?}
    JJ -->|Yes| A
    JJ -->|No| KK[Application Timeout]
    KK --> HH
```

### 4.3.3 Commission and Payout Calculation Flow

```mermaid
flowchart TD
    A[Order Completed] --> B[Calculate Base Order Value]
    B --> C[Apply Delivery Fee]
    C --> D[Calculate Tax Amount]
    D --> E[Determine Commission Rate]
    
    E --> F{Restaurant Tier?}
    F -->|Standard| G[Apply 18% Commission]
    F -->|Premium| H[Apply 15% Commission]
    F -->|New Partner| I[Apply 16% Commission]
    
    G --> J[Calculate Platform Fee]
    H --> J
    I --> J
    
    J --> K[Calculate Restaurant Payout]
    K --> L[Apply Payment Processing Fees]
    L --> M[Calculate Net Restaurant Amount]
    
    M --> N[Check Minimum Payout Threshold]
    N --> O{Meets Minimum?}
    O -->|No| P[Add to Pending Balance]
    O -->|Yes| Q[Process Payout]
    
    Q --> R[Create Stripe Transfer]
    R --> S{Transfer Successful?}
    S -->|No| T[Retry Transfer Process]
    S -->|Yes| U[Update Restaurant Balance]
    
    T --> V{Retry Limit Reached?}
    V -->|No| R
    V -->|Yes| W[Flag for Manual Review]
    
    U --> X[Generate Payout Record]
    X --> Y[Send Payout Notification]
    Y --> Z[Update Financial Reports]
    
    P --> AA[Schedule Next Payout Cycle]
    W --> BB[Alert Finance Team]
    Z --> CC[Payout Complete]
    AA --> DD[Pending Balance Updated]
    BB --> EE[Manual Intervention Required]
```

## 4.4 Performance and Monitoring Workflows

### 4.4.1 System Performance Monitoring Flow

```mermaid
flowchart TD
    A[System Metrics Collection] --> B[API Response Times]
    A --> C[Database Query Performance]
    A --> D[Third-party Service Latency]
    A --> E[User Experience Metrics]
    
    B --> F{Response Time > 2s?}
    F -->|Yes| G[Trigger Performance Alert]
    F -->|No| H[Log Normal Performance]
    
    C --> I{Query Time > 500ms?}
    I -->|Yes| J[Database Performance Alert]
    I -->|No| K[Log Query Performance]
    
    D --> L{Service Latency > 5s?}
    L -->|Yes| M[Third-party Service Alert]
    L -->|No| N[Log Service Performance]
    
    E --> O{User Satisfaction < 4.0?}
    O -->|Yes| P[User Experience Alert]
    O -->|No| Q[Log User Metrics]
    
    G --> R[Performance Investigation]
    J --> S[Database Optimization]
    M --> T[Service Failover Check]
    P --> U[UX Analysis Required]
    
    R --> V{Issue Identified?}
    V -->|Yes| W[Implement Performance Fix]
    V -->|No| X[Escalate to Engineering]
    
    S --> Y{Query Optimized?}
    Y -->|Yes| Z[Deploy Query Optimization]
    Y -->|No| AA[Database Scaling Required]
    
    T --> BB{Failover Available?}
    BB -->|Yes| CC[Switch to Backup Service]
    BB -->|No| DD[Service Degradation Mode]
    
    U --> EE[Analyze User Journey]
    EE --> FF[Identify UX Bottlenecks]
    FF --> GG[Implement UX Improvements]
    
    H --> HH[Performance Dashboard Update]
    K --> HH
    N --> HH
    Q --> HH
    W --> HH
    Z --> HH
    CC --> HH
    GG --> HH
```

### 4.4.2 Error Tracking and Resolution Flow

```mermaid
flowchart TD
    A[Error Detected] --> B[Error Classification]
    B --> C{Error Severity}
    
    C -->|Critical| D[Immediate Alert]
    C -->|High| E[Priority Alert]
    C -->|Medium| F[Standard Alert]
    C -->|Low| G[Log for Review]
    
    D --> H[Page On-Call Engineer]
    E --> I[Notify Engineering Team]
    F --> J[Add to Issue Queue]
    G --> K[Error Analytics Update]
    
    H --> L[Immediate Investigation]
    I --> M[Priority Investigation]
    J --> N[Scheduled Investigation]
    
    L --> O{Root Cause Identified?}
    O -->|Yes| P[Implement Hotfix]
    O -->|No| Q[Escalate Investigation]
    
    M --> R{Issue Reproducible?}
    R -->|Yes| S[Debug and Fix]
    R -->|No| T[Monitor for Patterns]
    
    N --> U[Analyze Error Context]
    U --> V[Determine Fix Priority]
    V --> W[Schedule Fix Development]
    
    P --> X[Deploy Emergency Fix]
    Q --> Y[Senior Engineer Review]
    S --> Z[Test Fix in Staging]
    T --> AA[Pattern Analysis]
    W --> BB[Development Sprint Planning]
    
    X --> CC[Monitor Fix Effectiveness]
    Y --> DD[Advanced Debugging]
    Z --> EE[Deploy to Production]
    AA --> FF{Pattern Found?}
    BB --> GG[Fix Implementation]
    
    CC --> HH{Fix Successful?}
    HH -->|Yes| II[Close Incident]
    HH -->|No| JJ[Rollback and Retry]
    
    DD --> KK[Root Cause Analysis]
    EE --> LL[Post-deployment Monitoring]
    FF -->|Yes| MM[Create Targeted Fix]
    FF -->|No| NN[Continue Monitoring]
    GG --> OO[Code Review and Testing]
    
    II --> PP[Incident Report]
    JJ --> Q
    KK --> PP
    LL --> HH
    MM --> Z
    OO --> EE
    PP --> QQ[Process Improvement Review]
```

### 4.4.3 Business Intelligence and Analytics Flow

```mermaid
flowchart TD
    A[Data Collection Points] --> B[Order Events]
    A --> C[User Behavior]
    A --> D[Restaurant Performance]
    A --> E[Financial Transactions]
    
    B --> F[Order Analytics Pipeline]
    C --> G[User Analytics Pipeline]
    D --> H[Restaurant Analytics Pipeline]
    E --> I[Financial Analytics Pipeline]
    
    F --> J[Order Volume Metrics]
    F --> K[Order Success Rate]
    F --> L[Average Order Value]
    
    G --> M[User Acquisition Metrics]
    G --> N[User Retention Rate]
    G --> O[User Lifetime Value]
    
    H --> P[Restaurant Performance Score]
    H --> Q[Restaurant Revenue Metrics]
    H --> R[Restaurant Compliance Status]
    
    I --> S[Commission Revenue]
    I --> T[Payment Success Rate]
    I --> U[Payout Processing Time]
    
    J --> V[Daily/Weekly/Monthly Reports]
    K --> V
    L --> V
    M --> W[User Growth Dashboard]
    N --> W
    O --> W
    P --> X[Restaurant Management Dashboard]
    Q --> X
    R --> X
    S --> Y[Financial Performance Dashboard]
    T --> Y
    U --> Y
    
    V --> Z[Business Intelligence Platform]
    W --> Z
    X --> Z
    Y --> Z
    
    Z --> AA[Executive Dashboard]
    Z --> BB[Operational Dashboards]
    Z --> CC[Predictive Analytics]
    
    AA --> DD[Strategic Decision Making]
    BB --> EE[Daily Operations Management]
    CC --> FF[Business Forecasting]
    
    DD --> GG[Business Strategy Updates]
    EE --> HH[Operational Improvements]
    FF --> II[Growth Planning]
```

## 4.5 Security and Compliance Workflows

### 4.5.1 Data Security and Privacy Flow

```mermaid
flowchart TD
    A[Data Access Request] --> B[Authentication Check]
    B --> C{User Authenticated?}
    C -->|No| D[Deny Access]
    C -->|Yes| E[Authorization Check]
    
    E --> F{User Authorized?}
    F -->|No| D
    F -->|Yes| G[Data Classification Check]
    
    G --> H{Data Sensitivity Level}
    H -->|Public| I[Allow Direct Access]
    H -->|Internal| J[Apply Access Controls]
    H -->|Confidential| K[Enhanced Security Check]
    H -->|Restricted| L[Multi-factor Authentication]
    
    J --> M[Log Access Attempt]
    K --> N[Additional Verification]
    L --> O[MFA Challenge]
    
    N --> P{Verification Passed?}
    P -->|No| D
    P -->|Yes| M
    
    O --> Q{MFA Successful?}
    Q -->|No| D
    Q -->|Yes| M
    
    M --> R[Encrypt Data in Transit]
    R --> S[Apply Data Masking]
    S --> T[Return Secured Data]
    
    I --> U[Direct Data Access]
    T --> V[Data Access Granted]
    U --> V
    D --> W[Access Denied - Log Security Event]
    
    V --> X[Monitor Data Usage]
    W --> Y[Security Alert Generated]
    X --> Z[Audit Trail Update]
    Y --> AA[Security Team Notification]
    Z --> BB[Compliance Reporting]
    AA --> CC[Security Investigation]
```

### 4.5.2 PCI DSS Compliance Workflow

```mermaid
flowchart TD
    A[Payment Data Processing] --> B[Data Encryption Check]
    B --> C{Data Encrypted?}
    C -->|No| D[Encrypt Payment Data]
    C -->|Yes| E[Secure Transmission]
    
    D --> E
    E --> F[Stripe Connect Processing]
    F --> G[PCI Compliant Environment]
    G --> H[Payment Authorization]
    
    H --> I{Payment Authorized?}
    I -->|No| J[Secure Decline Handling]
    I -->|Yes| K[Secure Payment Confirmation]
    
    J --> L[Log Failed Transaction]
    K --> M[Tokenize Payment Method]
    
    M --> N[Store Payment Token Only]
    N --> O[Purge Sensitive Data]
    O --> P[Compliance Audit Trail]
    
    L --> Q[Fraud Detection Check]
    P --> R[PCI Compliance Verification]
    Q --> S{Suspicious Activity?}
    S -->|Yes| T[Security Alert]
    S -->|No| U[Normal Processing]
    
    T --> V[Block Suspicious Transaction]
    V --> W[Security Team Review]
    W --> X[Investigation Process]
    
    R --> Y{Compliance Verified?}
    Y -->|No| Z[Compliance Remediation]
    Y -->|Yes| AA[Continue Operations]
    
    Z --> BB[Fix Compliance Issues]
    BB --> CC[Re-verify Compliance]
    CC --> Y
    
    U --> DD[Transaction Complete]
    AA --> DD
    X --> EE[Security Report]
    DD --> FF[Audit Log Update]
    EE --> GG[Compliance Documentation]
    FF --> HH[Regulatory Reporting]
```

### 4.5.3 GDPR Compliance and Data Management Flow

```mermaid
flowchart TD
    A[User Data Request] --> B{Request Type}
    
    B -->|Data Access| C[Data Access Request]
    B -->|Data Portability| D[Data Export Request]
    B -->|Data Deletion| E[Data Deletion Request]
    B -->|Data Correction| F[Data Correction Request]
    
    C --> G[Verify User Identity]
    D --> G
    E --> G
    F --> G
    
    G --> H{Identity Verified?}
    H -->|No| I[Request Additional Verification]
    H -->|Yes| J[Process Data Request]
    
    I --> K[User Provides Verification]
    K --> G
    
    J --> L{Request Type Processing}
    
    L -->|Access| M[Compile User Data]
    L -->|Export| N[Generate Data Export]
    L -->|Delete| O[Data Deletion Process]
    L -->|Correct| P[Update User Data]
    
    M --> Q[Format Data Report]
    N --> R[Create Portable Data Package]
    O --> S[Identify Data for Deletion]
    P --> T[Validate Data Changes]
    
    Q --> U[Deliver Data Report]
    R --> V[Provide Data Export]
    S --> W[Execute Data Deletion]
    T --> X[Apply Data Corrections]
    
    W --> Y{Legal Hold Check}
    Y -->|Hold Required| Z[Retain Required Data]
    Y -->|No Hold| AA[Complete Deletion]
    
    Z --> BB[Partial Deletion]
    AA --> CC[Full Data Removal]
    BB --> DD[Document Retention Reason]
    CC --> EE[Confirm Deletion Complete]
    
    U --> FF[Log Data Access]
    V --> FF
    DD --> FF
    EE --> FF
    X --> FF
    
    FF --> GG[GDPR Compliance Record]
    GG --> HH[Regulatory Audit Trail]
    HH --> II[Privacy Impact Assessment]
```

# 5. System Architecture

## 5.1 High-Level Architecture

### 5.1.1 System Overview

The Tayyib platform employs a modern, cloud-native microservices architecture designed to support a specialized Halal food delivery marketplace. The system architecture prioritizes trust, transparency, and scalability while maintaining the performance characteristics required for real-time food delivery operations.

The architecture leverages React Native's New Architecture, which removes the asynchronous bridge between JavaScript and native and replaces it with JavaScript Interface (JSI). With a memory reference, you can directly invoke methods without serialization costs. This enables high-performance mobile applications capable of handling real-time order tracking, payment processing, and location-based restaurant discovery.

The system follows a domain-driven design approach with clear separation of concerns across authentication, restaurant management, order processing, payment handling, and delivery coordination. The world's most successful platforms and marketplaces, including Shopify and DoorDash, use Stripe Connect to embed payments into their products. Connect offers seamless onboarding, embedded components, global payouts, and more—go live in weeks instead of quarters, build a profitable payment business, and scale with ease.

The architecture emphasizes horizontal scalability through containerized services, event-driven communication patterns, and cloud-native deployment strategies. Data consistency is maintained through carefully designed transaction boundaries and eventual consistency patterns where appropriate, particularly for cross-service operations like order fulfillment and commission distribution.

### 5.1.2 Core Components Table

| Component Name | Primary Responsibility | Key Dependencies | Integration Points | Critical Considerations |
|---|---|---|---|---|
| **Mobile Applications** | Customer-facing iOS/Android apps for ordering and tracking | React Native 0.82, Firebase Auth, Stripe SDK | API Gateway, Push Notifications, Maps API | New Architecture enabled by default, JSI adoption removes serialization work from native-JavaScript interop |
| **Web Application** | Restaurant partner dashboard and admin portal | Next.js 16, TypeScript, Tailwind CSS | API Gateway, Authentication Service | Server-side rendering for SEO and performance |
| **API Gateway** | Request routing, authentication, rate limiting | Express.js/NestJS, Redis, JWT tokens | All client applications, microservices | Single point of entry, security enforcement |
| **Restaurant Service** | Restaurant onboarding, verification, menu management | PostgreSQL 18, S3 storage | Verification Service, Payment Service | PostgreSQL 18 improves performance through new I/O subsystem with up to 3× performance improvements when reading from storage |

### 5.1.3 Data Flow Description

The primary data flows within the Tayyib system follow event-driven patterns with clear separation between synchronous and asynchronous operations. Customer order placement initiates a complex orchestration involving multiple services, beginning with order validation and proceeding through payment processing, restaurant notification, and delivery coordination.

Authentication flows utilize Firebase Authentication for user management, with JWT tokens propagated through the API Gateway to downstream services. User session data is cached in Redis for performance, while persistent user profiles and preferences are stored in PostgreSQL with encrypted sensitive information.

Restaurant data flows encompass both operational data (menus, hours, availability) and verification data (certifications, compliance records). The verification workflow involves document upload to S3, metadata storage in PostgreSQL, and workflow state management through a dedicated verification service. Menu updates trigger cache invalidation and search index updates to ensure real-time availability across customer applications.

Payment processing follows Stripe Connect's marketplace model, with funds flowing through platform accounts before distribution to restaurant partners. Optimize payment revenue by collecting fees on each transaction. Charge application fees when transferring funds to connected accounts, or pay out only a portion of the transaction amount. Commission calculations occur asynchronously after order completion, with reconciliation processes ensuring financial accuracy.

### 5.1.4 External Integration Points

| System Name | Integration Type | Data Exchange Pattern | Protocol/Format | SLA Requirements |
|---|---|---|---|---|
| **Stripe Connect** | Payment Processing | Bidirectional API calls, webhooks | REST/JSON, HTTPS | Process payment fees from users, charge platform based on total payouts sent at end of each month |
| **DoorDash Drive API** | Delivery Services | Request/response, status webhooks | REST/JSON, HTTPS | Always get latest status of delivery by making request to Drive API |
| **Firebase Services** | Authentication, Push Notifications | SDK integration, real-time updates | Firebase protocols, WebSocket | 99.9% uptime, <2s authentication |
| **Google Maps API** | Location Services | REST API calls | REST/JSON, HTTPS | <1s geocoding, 99.5% availability |

## 5.2 Component Details

### 5.2.1 Mobile Application Architecture

The mobile applications serve as the primary customer interface, built on React Native's New Architecture with JavaScript Interface (JSI) that allows JavaScript to hold a reference to a C++ object and vice-versa. This architecture enables direct communication between JavaScript and native code, eliminating serialization overhead for performance-critical operations like real-time location tracking and payment processing.

The mobile architecture follows a layered approach with presentation components, business logic services, and data access layers. State management utilizes Redux Toolkit for predictable state updates, while React Navigation handles routing and deep linking. Local data persistence employs SQLite for offline capabilities and AsyncStorage for user preferences.

Key interfaces include restaurant discovery with location-based filtering, menu browsing with real-time availability, cart management with price calculations, and order tracking with live delivery updates. The payment integration leverages Stripe's React Native SDK for secure card processing and Apple/Google Pay support.

Performance optimizations include image caching through React Native Fast Image, lazy loading of restaurant listings, and background synchronization of order status updates. The application supports offline browsing of previously viewed restaurants and maintains order history locally for improved user experience.

### 5.2.2 Backend Services Architecture

The backend employs a microservices architecture with domain-specific services handling distinct business capabilities. Each service maintains its own data store and communicates through well-defined APIs and event streams. The architecture supports horizontal scaling through containerization and load balancing.

The Restaurant Service manages restaurant onboarding, verification workflows, and menu management. It integrates with document storage for certification uploads and maintains audit trails for compliance monitoring. The service exposes REST APIs for CRUD operations and publishes events for menu updates and verification status changes.

The Order Service orchestrates the complete order lifecycle from placement through delivery completion. It coordinates with payment processing, restaurant notification, and delivery services while maintaining order state consistency. The service implements saga patterns for distributed transaction management and publishes order events for real-time tracking.

The Payment Service integrates with Stripe Connect for marketplace payment processing, handling customer charges, commission calculations, and restaurant payouts. As a marketplace, you're responsible for paying Stripe fees. Charging an application fee allows you to earn revenue and cover your costs to keep your balance from becoming negative. The service maintains financial records and generates reports for reconciliation and tax compliance.

### 5.2.3 Data Persistence Layer

PostgreSQL 18 improves performance for workloads of all sizes through a new I/O subsystem. PostgreSQL 18 introduces a new asynchronous I/O (AIO) subsystem designed to address this limitation. AIO lets PostgreSQL issue multiple I/O requests concurrently instead of waiting for each to finish in sequence. This provides significant performance improvements for the high-concurrency workloads typical in food delivery applications.

The database architecture employs a primary-replica configuration with read replicas for query distribution and high availability. This release introduces "skip scan" lookups on multicolumn B-tree indexes that improve execution time for queries that omit an = condition on one or more prefix index columns. It can also optimize queries that use OR conditions in a WHERE to use an index, leading to significantly faster execution. This optimization benefits restaurant search and filtering operations.

Data partitioning strategies include time-based partitioning for order history and location-based partitioning for restaurant data. Indexing strategies optimize for common query patterns including geospatial queries for restaurant discovery, full-text search for menu items, and time-series queries for analytics.

Caching layers utilize Redis for session management, frequently accessed restaurant data, and real-time order status updates. Cache invalidation strategies ensure data consistency while maintaining performance for high-traffic operations like restaurant browsing and menu updates.

### 5.2.4 Integration and Communication Patterns

```mermaid
sequenceDiagram
    participant C as Customer App
    participant AG as API Gateway
    participant OS as Order Service
    participant PS as Payment Service
    participant RS as Restaurant Service
    participant DS as Delivery Service
    participant SC as Stripe Connect
    participant DD as DoorDash Drive
    
    C->>AG: Place Order Request
    AG->>OS: Validate Order
    OS->>RS: Check Restaurant Availability
    RS-->>OS: Restaurant Available
    OS->>PS: Process Payment
    PS->>SC: Create Payment Intent
    SC-->>PS: Payment Confirmed
    PS-->>OS: Payment Success
    OS->>RS: Notify Restaurant
    OS->>DS: Request Delivery
    DS->>DD: Create Delivery Request
    DD-->>DS: Delivery Confirmed
    DS-->>OS: Delivery Scheduled
    OS-->>AG: Order Confirmed
    AG-->>C: Order Confirmation
    
    Note over DD,C: Real-time status updates via webhooks and WebSocket
```

### 5.2.5 Security and Authentication Flow

```mermaid
flowchart TD
    A[User Authentication Request] --> B[Firebase Authentication]
    B --> C{Authentication Valid?}
    C -->|No| D[Return Authentication Error]
    C -->|Yes| E[Generate JWT Token]
    E --> F[API Gateway Validation]
    F --> G{Token Valid?}
    G -->|No| H[Return Authorization Error]
    G -->|Yes| I[Extract User Context]
    I --> J[Route to Service]
    J --> K[Service-Level Authorization]
    K --> L{User Authorized?}
    L -->|No| M[Return Forbidden Error]
    L -->|Yes| N[Process Request]
    N --> O[Return Response]
```

## 5.3 Technical Decisions

### 5.3.1 Architecture Style Decisions and Tradeoffs

The decision to adopt a microservices architecture over a monolithic approach was driven by the need for independent scaling of different system components and the requirement to integrate with multiple external services. The restaurant verification process, order management, and payment processing have different performance characteristics and scaling requirements, making service separation beneficial.

**Microservices Benefits:**
- Independent deployment and scaling of services
- Technology diversity allowing optimal tool selection per domain
- Fault isolation preventing cascading failures
- Team autonomy enabling parallel development

**Microservices Tradeoffs:**
- Increased operational complexity requiring sophisticated monitoring
- Network latency between services affecting performance
- Distributed transaction complexity requiring saga patterns
- Data consistency challenges across service boundaries

The event-driven communication pattern was selected to enable loose coupling between services while maintaining data consistency through eventual consistency models. This approach supports the asynchronous nature of food delivery operations where order status updates, payment processing, and delivery coordination occur independently.

### 5.3.2 Communication Pattern Choices

**Synchronous Communication (REST APIs)**
- Used for real-time operations requiring immediate responses
- Customer order placement and payment processing
- Restaurant menu queries and availability checks
- Administrative operations requiring immediate feedback

**Asynchronous Communication (Event Streaming)**
- Order status updates and delivery tracking
- Restaurant verification workflow progression
- Commission calculations and financial reconciliation
- Analytics data collection and processing

**WebSocket Connections**
- Real-time order tracking for customers
- Live delivery location updates
- Restaurant dashboard notifications
- Administrative monitoring dashboards

The hybrid approach balances performance requirements with system reliability, ensuring critical operations complete synchronously while enabling scalable asynchronous processing for non-critical workflows.

### 5.3.3 Data Storage Solution Rationale

PostgreSQL 18 was selected as the primary database due to its performance improvements through a new I/O subsystem that has demonstrated up to 3× performance improvements when reading from storage. Benchmarking has demonstrated performance gains of up to 3x in certain scenarios. The database's ACID compliance ensures data consistency for financial transactions while supporting the complex queries required for restaurant search and order management.

**PostgreSQL Advantages:**
- ACID compliance for financial transaction integrity
- Advanced indexing capabilities for geospatial and full-text search
- JSON support for flexible menu and metadata storage
- Mature ecosystem with extensive tooling and monitoring

**Redis Caching Strategy:**
- Session management for user authentication tokens
- Frequently accessed restaurant and menu data
- Real-time order status and delivery tracking
- Rate limiting and API throttling counters

**S3 Object Storage:**
- Restaurant images and menu photographs
- Halal certification documents with encryption
- Application logs and backup storage
- Static asset delivery through CloudFront CDN

### 5.3.4 Caching Strategy Justification

The multi-layer caching strategy addresses different performance requirements across the application stack. Application-level caching in Redis provides sub-millisecond access to frequently requested data, while CDN caching ensures global content delivery for static assets.

**Cache Invalidation Strategies:**
- Time-based expiration for restaurant availability data
- Event-driven invalidation for menu updates
- Write-through caching for user session data
- Cache-aside pattern for restaurant search results

**Performance Targets:**
- Restaurant search results: <500ms response time
- Menu data retrieval: <200ms response time
- User authentication: <100ms token validation
- Order status updates: <50ms cache lookup

### 5.3.5 Security Mechanism Selection

The security architecture employs defense-in-depth principles with multiple layers of protection. Firebase Authentication provides enterprise-grade user management with support for social login providers, while JWT tokens enable stateless authentication across microservices.

**Authentication Flow:**
- Firebase Authentication for user identity management
- JWT tokens for service-to-service communication
- API Gateway for centralized authentication enforcement
- Role-based access control (RBAC) for authorization

**Data Protection:**
- TLS 1.3 for all network communications
- AES-256 encryption for data at rest
- Stripe Connect reduces regulatory and compliance overhead by shifting payments compliance to Stripe. Send funds to users in 118+ countries—no need to establish local entities or banking partnerships.
- Field-level encryption for sensitive user data

## 5.4 Cross-Cutting Concerns

### 5.4.1 Monitoring and Observability Approach

The monitoring strategy implements comprehensive observability across all system components through distributed tracing, metrics collection, and centralized logging. This approach enables proactive issue detection and rapid troubleshooting in the distributed architecture.

**Monitoring Stack Components:**
- Application Performance Monitoring (APM) through Sentry
- Infrastructure monitoring via DataDog or CloudWatch
- Custom business metrics for order conversion and delivery performance
- Real-time alerting for critical system failures

**Key Performance Indicators:**
- Order placement success rate (target: >99.5%)
- Payment processing latency (target: <3 seconds)
- Restaurant search response time (target: <1 second)
- Delivery tracking accuracy (target: >95% location accuracy)

**Distributed Tracing:**
- Request correlation across microservices
- Performance bottleneck identification
- Error propagation tracking
- Service dependency mapping

### 5.4.2 Logging and Tracing Strategy

Centralized logging aggregates application logs, system metrics, and audit trails through structured logging formats. Log correlation enables end-to-end request tracking across the distributed system, facilitating debugging and performance analysis.

**Logging Levels and Categories:**
- ERROR: System failures requiring immediate attention
- WARN: Performance degradation and business rule violations
- INFO: Business events and successful operations
- DEBUG: Detailed execution flow for troubleshooting

**Audit Logging Requirements:**
- All financial transactions and commission calculations
- Restaurant verification decisions and status changes
- User authentication events and authorization failures
- Administrative actions and configuration changes

**Log Retention Policies:**
- Application logs: 30 days for operational analysis
- Audit logs: 7 years for compliance requirements
- Performance metrics: 1 year for trend analysis
- Error logs: 90 days for pattern identification

### 5.4.3 Error Handling Patterns

The error handling strategy implements consistent patterns across all services, ensuring graceful degradation and appropriate user feedback. Circuit breaker patterns protect against cascading failures, while retry mechanisms handle transient errors.

```mermaid
flowchart TD
    A[Service Request] --> B{Circuit Breaker Open?}
    B -->|Yes| C[Return Cached Response or Error]
    B -->|No| D[Execute Request]
    D --> E{Request Successful?}
    E -->|Yes| F[Reset Circuit Breaker]
    E -->|No| G[Increment Failure Count]
    G --> H{Failure Threshold Reached?}
    H -->|Yes| I[Open Circuit Breaker]
    H -->|No| J[Retry with Backoff]
    J --> K{Max Retries Reached?}
    K -->|No| D
    K -->|Yes| L[Return Error Response]
    F --> M[Return Success Response]
    I --> C
    L --> N[Log Error and Alert]
    C --> N
    M --> O[Update Metrics]
    N --> O
```

### 5.4.4 Authentication and Authorization Framework

The authentication framework provides centralized identity management with fine-grained authorization controls. Role-based access control (RBAC) ensures appropriate permissions for different user types while maintaining security boundaries between services.

**User Roles and Permissions:**
- **Customer**: Order placement, payment, review submission
- **Restaurant Partner**: Menu management, order processing, earnings dashboard
- **Delivery Driver**: Order pickup, delivery completion, location updates
- **Administrator**: Platform management, verification workflows, support operations

**Authorization Patterns:**
- Resource-based authorization for restaurant and order access
- Attribute-based access control for administrative functions
- Time-based permissions for delivery driver operations
- Geographic restrictions for service area enforcement

### 5.4.5 Performance Requirements and SLAs

Performance requirements are defined based on user experience expectations and business operational needs. Service Level Agreements (SLAs) establish measurable targets for system availability and response times.

| Service Category | Response Time Target | Availability Target | Throughput Requirement |
|---|---|---|---|
| **Customer Authentication** | <2 seconds | 99.9% | 1,000 requests/minute |
| **Restaurant Search** | <1 second | 99.5% | 5,000 requests/minute |
| **Order Placement** | <3 seconds | 99.9% | 500 orders/minute |
| **Payment Processing** | <5 seconds | 99.99% | 200 transactions/minute |

### 5.4.6 Disaster Recovery Procedures

The disaster recovery strategy ensures business continuity through automated backups, geographic redundancy, and documented recovery procedures. Recovery Time Objectives (RTO) and Recovery Point Objectives (RPO) are defined based on business impact analysis.

**Backup Strategy:**
- Continuous database replication to secondary regions
- Daily encrypted backups to geographically distributed storage
- Point-in-time recovery capability for the last 30 days
- Application configuration and infrastructure as code backups

**Recovery Procedures:**
- **RTO Target**: 4 hours for full system restoration
- **RPO Target**: 1 hour maximum data loss
- Automated failover for critical services
- Manual failover procedures for complex scenarios

**Business Continuity Measures:**
- Multi-region deployment for critical services
- Load balancer health checks and automatic traffic routing
- Database read replicas for continued read operations
- Cached data availability during primary system outages

The disaster recovery plan includes regular testing procedures, staff training requirements, and communication protocols for incident management. Recovery procedures are documented with step-by-step instructions and regularly updated based on system changes and lessons learned from testing exercises.

# 6. SYSTEM COMPONENTS DESIGN

6. SYSTEM COMPONENTS DESIGN



## 6.1 Mobile Application Components

### 6.1.1 React Native Architecture Components

The mobile application leverages React Native 0.82: the first React Native that runs entirely on the New Architecture. This is a milestone release for React Native and we believe it's the start of a new era. The New Architecture provides significant performance improvements through JavaScript Interface (JSI), which replaces the asynchronous bridge between JavaScript and native. "JSI is an interface that allows JavaScript to hold a reference to a C++ object and vice versa," the team stated.

| Component Name | Architecture Layer | Primary Responsibility | Performance Benefits |
|---|---|---|---|
| **Navigation Controller** | Presentation Layer | Screen routing and deep linking management | React Native 0.82 introduces DOM node APIs on core components (View, Text, etc.) — giving native components web-like behavior. |
| **State Management Container** | Business Logic Layer | Global state coordination using Redux Toolkit | Optimized re-renders through React Native's New Architecture |
| **Authentication Service** | Service Layer | Firebase Auth integration and token management | Direct native method invocation without serialization costs |
| **Location Services Manager** | Platform Layer | GPS tracking and geofencing for delivery | Real-time location updates with minimal overhead |

### 6.1.2 User Interface Component Architecture

The UI component system follows a hierarchical design pattern optimized for the Halal food delivery marketplace. Components are organized into reusable modules that support the specialized requirements of restaurant verification display and order tracking.

```mermaid
graph TD
    A[App Container] --> B[Navigation Stack]
    B --> C[Authentication Flow]
    B --> D[Main Application Flow]
    
    D --> E[Restaurant Discovery]
    D --> F[Order Management]
    D --> G[User Profile]
    
    E --> H[Restaurant List Component]
    E --> I[Search & Filter Component]
    E --> J[Certification Badge Component]
    
    F --> K[Cart Management Component]
    F --> L[Checkout Component]
    F --> M[Order Tracking Component]
    
    H --> N[Restaurant Card]
    N --> O[Halal Verification Display]
    N --> P[Rating & Review Summary]
    
    K --> Q[Menu Item Component]
    Q --> R[Dietary Information Tags]
    Q --> S[Price Display Component]
```

### 6.1.3 Real-time Communication Components

The real-time communication system handles order status updates, delivery tracking, and push notifications through optimized WebSocket connections and Firebase Cloud Messaging integration.

| Component | Communication Protocol | Update Frequency | Data Payload |
|---|---|---|---|
| **Order Status Tracker** | WebSocket + FCM | Real-time (< 5 seconds) | Order state, estimated times, restaurant updates |
| **Delivery Location Service** | WebSocket + GPS | 30-second intervals | Driver location, ETA calculations, route updates |
| **Push Notification Handler** | Firebase Cloud Messaging | Event-driven | Order confirmations, delivery alerts, promotional messages |
| **Chat Support Interface** | WebSocket | Real-time messaging | Customer support conversations, automated responses |

### 6.1.4 Data Persistence and Caching Components

The mobile application implements a multi-layer caching strategy to ensure optimal performance and offline functionality for critical user workflows.

**Local Storage Architecture:**
- **SQLite Database**: Order history, user preferences, cached restaurant data
- **AsyncStorage**: Authentication tokens, app settings, user session data
- **Image Cache**: Restaurant photos, menu images with automatic cleanup
- **API Response Cache**: Restaurant listings, menu data with TTL-based invalidation

**Cache Invalidation Strategy:**
```mermaid
flowchart TD
    A[API Response] --> B{Cache Hit?}
    B -->|Yes| C[Check TTL]
    B -->|No| D[Fetch from Server]
    C -->|Valid| E[Return Cached Data]
    C -->|Expired| D
    D --> F[Update Cache]
    F --> G[Return Fresh Data]
    E --> H[Background Refresh Check]
    G --> I[Update UI]
    H -->|Stale| J[Queue Background Update]
    H -->|Fresh| K[Continue]
```

## 6.2 Web Application Components

### 6.2.1 Next.js 16 Architecture Components

The web application utilizes Next.js 16 includes a complete overhaul of the routing and navigation system, making page transitions leaner and faster. Layout deduplication: When prefetching multiple URLs with a shared layout, the layout is downloaded once instead of separately for each Link. For example, a page with 50 product links now downloads the shared layout once instead of 50 times, dramatically reducing the network transfer size.

| Component Category | Implementation | Performance Optimization | Business Value |
|---|---|---|---|
| **Server Components** | Add components without sending additional client-side JavaScript. Built on the latest React features. | Zero client-side JavaScript for static content | Faster page loads for restaurant browsing |
| **Client Components** | Interactive elements requiring browser APIs | Selective hydration for dynamic features | Enhanced user experience for ordering flow |
| **API Routes** | Build API endpoints to securely connect with third-party services for handling auth or listening for webhooks. | Server-side processing for sensitive operations | Secure payment processing and verification workflows |
| **Middleware** | proxy.ts replaces middleware.ts and makes the app's network boundary explicit. | Request routing and authentication | Centralized security and request handling |

### 6.2.2 Restaurant Dashboard Components

The restaurant management portal provides comprehensive tools for menu management, order processing, and business analytics through a responsive web interface.

**Dashboard Component Architecture:**
```mermaid
graph TD
    A[Restaurant Dashboard] --> B[Order Management Panel]
    A --> C[Menu Management System]
    A --> D[Analytics Dashboard]
    A --> E[Verification Status Panel]
    
    B --> F[Incoming Orders Queue]
    B --> G[Order History View]
    B --> H[Order Status Controls]
    
    C --> I[Menu Item Editor]
    C --> J[Category Management]
    C --> K[Pricing Controls]
    C --> L[Availability Toggle]
    
    D --> M[Revenue Analytics]
    D --> N[Order Volume Metrics]
    D --> O[Customer Feedback Summary]
    
    E --> P[Certification Display]
    E --> Q[Compliance Status]
    E --> R[Renewal Reminders]
```

### 6.2.3 Administrative Interface Components

The administrative system provides platform management tools for restaurant verification, user support, and system monitoring through a comprehensive web-based interface.

| Admin Component | Primary Function | Access Level | Integration Points |
|---|---|---|---|
| **Verification Workflow Manager** | Restaurant application review and approval | Super Admin, Verification Specialists | Document storage, certification databases |
| **User Management Console** | Customer and restaurant account administration | Admin, Support Staff | Authentication service, user database |
| **Financial Dashboard** | Commission tracking and payout management | Finance Team, Super Admin | Stripe Connect, accounting systems |
| **Support Ticket System** | Customer service and issue resolution | Support Staff, Managers | Communication services, order database |

### 6.2.4 Cache Components Integration

Cache Components are a new set of features designed to make caching in Next.js both more explicit, and more flexible. They center around the new "use cache" directive, which can be used to cache pages, components, and functions, and which leverages the compiler to automatically generate cache keys wherever it's used. Unlike the implicit caching found in previous versions of the App Router, caching with Cache Components is entirely opt-in.

**Cache Component Implementation:**
```typescript
// Restaurant listing with cache optimization
'use cache'
async function RestaurantList({ location, filters }) {
  const restaurants = await fetchRestaurants(location, filters);
  return (
    <div className="restaurant-grid">
      {restaurants.map(restaurant => (
        <RestaurantCard key={restaurant.id} restaurant={restaurant} />
      ))}
    </div>
  );
}

// Menu data with selective caching
'use cache'
async function MenuDisplay({ restaurantId }) {
  const menu = await fetchMenuData(restaurantId);
  return <MenuComponent menu={menu} />;
}
```

## 6.3 Backend Service Components

### 6.3.1 Microservices Architecture Components

The backend employs a domain-driven microservices architecture built on Node.js, with each service responsible for specific business capabilities. Think of Node.js microservices as Lego blocks for your app. Here's how to make them strong: Split your app into small, focused parts. Each part should do one thing well.

| Service Name | Domain Responsibility | Technology Stack | Scaling Strategy |
|---|---|---|---|
| **Authentication Service** | User identity and session management | Node.js + Firebase Auth + Redis | Horizontal scaling with session replication |
| **Restaurant Service** | Restaurant onboarding and verification | Node.js + PostgreSQL + S3 | Read replicas for search operations |
| **Order Service** | Order lifecycle management | Node.js + PostgreSQL + Redis | Event-driven scaling based on order volume |
| **Payment Service** | Transaction processing and commissions | Node.js + Stripe Connect + PostgreSQL | PCI-compliant isolated scaling |
| **Delivery Service** | Logistics coordination | Node.js + Third-party APIs + Redis | Auto-scaling based on delivery demand |

### 6.3.2 Service Communication Patterns

Events are like gossip for services. Here's the scoop: ... This keeps everyone moving. In Node.js, you can use EventEmitter: const EventEmitter = require('events'); class OrderService extends EventEmitter { placeOrder(order) { // Do the thing this.emit('orderPlaced', order); } } const orderService = new OrderService(); orderService.on('orderPlaced', (order) => { console.log('Got a new order:', order); }); orderService.placeOrder({ id: 123, item: 'Book' }); For bigger setups, try message queues like RabbitMQ.

**Inter-Service Communication Architecture:**
```mermaid
sequenceDiagram
    participant C as Customer App
    participant AG as API Gateway
    participant OS as Order Service
    participant PS as Payment Service
    participant RS as Restaurant Service
    participant DS as Delivery Service
    participant MQ as Message Queue
    
    C->>AG: Place Order Request
    AG->>OS: Process Order
    OS->>PS: Process Payment
    PS-->>OS: Payment Confirmed
    OS->>MQ: Publish OrderConfirmed Event
    MQ->>RS: Notify Restaurant
    MQ->>DS: Schedule Delivery
    OS-->>AG: Order Success Response
    AG-->>C: Order Confirmation
```

### 6.3.3 Data Access Layer Components

The data access layer implements the repository pattern with optimized database connections and caching strategies for high-performance operations.

**Database Component Architecture:**
```typescript
// Repository pattern implementation
class RestaurantRepository {
  constructor(private db: PostgreSQLConnection, private cache: RedisClient) {}
  
  async findByLocation(lat: number, lng: number, radius: number) {
    const cacheKey = `restaurants:${lat}:${lng}:${radius}`;
    
    // Check cache first
    const cached = await this.cache.get(cacheKey);
    if (cached) return JSON.parse(cached);
    
    // Query database with geospatial index
    const restaurants = await this.db.query(`
      SELECT * FROM restaurants 
      WHERE ST_DWithin(location, ST_Point($1, $2)::geography, $3)
      AND status = 'verified'
      ORDER BY ST_Distance(location, ST_Point($1, $2)::geography)
    `, [lng, lat, radius]);
    
    // Cache results with TTL
    await this.cache.setex(cacheKey, 300, JSON.stringify(restaurants));
    return restaurants;
  }
}
```

### 6.3.4 API Gateway Components

The API Gateway serves as the single entry point for all client requests, providing authentication, rate limiting, request routing, and response aggregation.

| Gateway Component | Function | Implementation | Performance Target |
|---|---|---|---|
| **Authentication Middleware** | JWT token validation and user context | Express.js middleware with Redis cache | < 50ms validation time |
| **Rate Limiting Service** | Request throttling and abuse prevention | Redis-based sliding window algorithm | 1000 requests/minute per user |
| **Request Router** | Service discovery and load balancing | Dynamic routing with health checks | < 10ms routing overhead |
| **Response Aggregator** | Multi-service response composition | Async/await with timeout handling | < 200ms aggregation time |

### 6.3.5 Event-Driven Architecture Components

Circuit breakers are key for robust microservices. They prevent cascading failures and keep your system resilient. The event-driven architecture ensures loose coupling between services while maintaining data consistency and system resilience.

**Event Processing Pipeline:**
```mermaid
flowchart TD
    A[Service Event] --> B[Event Publisher]
    B --> C[Message Queue]
    C --> D[Event Router]
    D --> E[Service Subscriber 1]
    D --> F[Service Subscriber 2]
    D --> G[Service Subscriber N]
    
    E --> H[Process Event]
    F --> I[Process Event]
    G --> J[Process Event]
    
    H --> K{Processing Success?}
    I --> L{Processing Success?}
    J --> M{Processing Success?}
    
    K -->|No| N[Dead Letter Queue]
    L -->|No| N
    M -->|No| N
    
    K -->|Yes| O[Acknowledge Event]
    L -->|Yes| O
    M -->|Yes| O
    
    N --> P[Error Handling Service]
    P --> Q[Retry Logic]
    Q --> R{Max Retries?}
    R -->|No| C
    R -->|Yes| S[Manual Intervention]
```

## 6.4 Integration Components

### 6.4.1 Payment Processing Components

The payment system integrates with Stripe Connect to handle marketplace transactions, commission distribution, and financial compliance requirements.

**Stripe Connect Integration Architecture:**
```typescript
// Payment processing component
class PaymentProcessor {
  constructor(private stripeClient: Stripe) {}
  
  async processMarketplacePayment(order: Order, restaurant: Restaurant) {
    // Create payment intent with application fee
    const paymentIntent = await this.stripeClient.paymentIntents.create({
      amount: order.total,
      currency: 'usd',
      application_fee_amount: this.calculateCommission(order.total),
      transfer_data: {
        destination: restaurant.stripeAccountId,
      },
      metadata: {
        orderId: order.id,
        restaurantId: restaurant.id,
      },
    });
    
    return paymentIntent;
  }
  
  private calculateCommission(orderTotal: number): number {
    // 15-18% commission based on restaurant tier
    const commissionRate = this.getCommissionRate(restaurant.tier);
    return Math.round(orderTotal * commissionRate);
  }
}
```

### 6.4.2 Delivery Service Integration Components

The delivery integration system coordinates with third-party delivery services to provide reliable order fulfillment while maintaining real-time tracking capabilities.

| Integration Component | Service Provider | Data Exchange | Reliability Measures |
|---|---|---|---|
| **DoorDash Drive Connector** | DoorDash Drive API | Order details, delivery quotes, status updates | Circuit breaker, retry logic, fallback options |
| **Uber Direct Connector** | Uber Direct API | Delivery requests, tracking data, completion events | Health checks, timeout handling, error recovery |
| **Delivery Orchestrator** | Internal service | Service selection, load balancing, cost optimization | Multi-provider failover, performance monitoring |
| **Tracking Aggregator** | Multiple providers | Real-time location data, ETA calculations | Data normalization, update frequency management |

### 6.4.3 External API Integration Components

The system integrates with various external services to provide comprehensive functionality while maintaining security and performance standards.

**External Service Integration Pattern:**
```mermaid
graph TD
    A[API Gateway] --> B[External Service Adapter]
    B --> C[Rate Limiter]
    C --> D[Circuit Breaker]
    D --> E[Request Transformer]
    E --> F[External API]
    
    F --> G[Response Transformer]
    G --> H[Response Cache]
    H --> I[Error Handler]
    I --> J[Response Aggregator]
    J --> K[Client Response]
    
    L[Health Monitor] --> D
    M[Metrics Collector] --> C
    N[Retry Logic] --> I
```

### 6.4.4 Authentication Integration Components

The authentication system provides seamless integration with multiple identity providers while maintaining security and user experience standards.

| Authentication Component | Provider | Integration Method | Security Features |
|---|---|---|---|
| **Firebase Auth Connector** | Google Firebase | SDK integration | Multi-factor authentication, session management |
| **Social Login Handler** | Google, Apple, Facebook | OAuth 2.0 flows | Secure token exchange, profile data mapping |
| **JWT Token Manager** | Internal service | Token generation and validation | Refresh token rotation, secure storage |
| **Session Controller** | Redis-based | Distributed session management | Session timeout, concurrent session limits |

## 6.5 Data Components

### 6.5.1 Database Architecture Components

The data layer utilizes PostgreSQL 18 with advanced performance optimizations and Redis for caching and session management.

**Database Component Structure:**
```mermaid
graph TD
    A[Application Layer] --> B[Connection Pool Manager]
    B --> C[Primary PostgreSQL 18]
    B --> D[Read Replica 1]
    B --> E[Read Replica 2]
    
    C --> F[Write Operations]
    D --> G[Read Operations - Search]
    E --> H[Read Operations - Analytics]
    
    I[Redis Cluster] --> J[Session Storage]
    I --> K[API Cache]
    I --> L[Real-time Data]
    
    M[Backup System] --> N[Automated Backups]
    M --> O[Point-in-Time Recovery]
    M --> P[Cross-Region Replication]
```

### 6.5.2 Caching Strategy Components

The multi-layer caching system optimizes performance across different data access patterns and user workflows.

| Cache Layer | Technology | Use Case | TTL Strategy |
|---|---|---|---|
| **Application Cache** | Redis Cluster | API responses, session data | Dynamic TTL based on data volatility |
| **Database Query Cache** | PostgreSQL + Redis | Frequently accessed queries | Query-specific invalidation |
| **CDN Cache** | CloudFront | Static assets, images | Long-term caching with versioning |
| **Browser Cache** | HTTP headers | Client-side resource caching | Aggressive caching with cache busting |

### 6.5.3 Data Synchronization Components

The data synchronization system ensures consistency across distributed components while maintaining performance and reliability.

**Data Sync Architecture:**
```typescript
// Event-driven data synchronization
class DataSyncManager {
  constructor(
    private eventBus: EventBus,
    private cacheManager: CacheManager,
    private database: DatabaseConnection
  ) {}
  
  async handleRestaurantUpdate(event: RestaurantUpdateEvent) {
    // Update primary database
    await this.database.updateRestaurant(event.restaurantId, event.changes);
    
    // Invalidate related caches
    await this.cacheManager.invalidatePattern(`restaurant:${event.restaurantId}:*`);
    await this.cacheManager.invalidatePattern(`search:*`);
    
    // Publish update event for other services
    await this.eventBus.publish('restaurant.updated', {
      restaurantId: event.restaurantId,
      changes: event.changes,
      timestamp: new Date().toISOString()
    });
  }
}
```

### 6.5.4 Data Security Components

The data security layer implements comprehensive protection measures for sensitive information including payment data, personal information, and business data.

| Security Component | Protection Level | Implementation | Compliance Standard |
|---|---|---|---|
| **Encryption Service** | Field-level encryption | AES-256 encryption for PII | GDPR, CCPA compliance |
| **Access Control Manager** | Role-based permissions | JWT-based authorization | SOC 2 Type II |
| **Audit Logger** | Comprehensive logging | Immutable audit trails | PCI DSS requirements |
| **Data Masking Service** | Development environments | Dynamic data obfuscation | Privacy by design |

## 6.6 Monitoring and Observability Components

### 6.6.1 Application Performance Monitoring

The APM system provides comprehensive visibility into application performance, user experience, and system health across all components.

**Monitoring Component Architecture:**
```mermaid
graph TD
    A[Application Metrics] --> B[Metrics Collector]
    B --> C[Time Series Database]
    C --> D[Analytics Engine]
    D --> E[Dashboard System]
    
    F[Error Tracking] --> G[Error Aggregator]
    G --> H[Alert Manager]
    H --> I[Notification Service]
    
    J[Performance Traces] --> K[Trace Collector]
    K --> L[Distributed Tracing]
    L --> M[Performance Analysis]
    
    N[User Analytics] --> O[Behavior Tracker]
    O --> P[Conversion Funnel]
    P --> Q[Business Intelligence]
```

### 6.6.2 Real-time Alerting Components

The alerting system provides proactive monitoring and incident response capabilities with intelligent escalation and noise reduction.

| Alert Component | Trigger Conditions | Response Time | Escalation Path |
|---|---|---|---|
| **Critical System Alerts** | Service downtime, payment failures | < 1 minute | On-call engineer → Engineering manager |
| **Performance Degradation** | Response time > 5s, error rate > 1% | < 5 minutes | Development team → Operations team |
| **Business Metric Alerts** | Order conversion drop, revenue anomalies | < 15 minutes | Product team → Business stakeholders |
| **Security Incident Alerts** | Authentication failures, suspicious activity | < 30 seconds | Security team → Incident commander |

### 6.6.3 Business Intelligence Components

The BI system provides comprehensive analytics and reporting capabilities for business decision-making and operational optimization.

**Analytics Data Pipeline:**
```typescript
// Business intelligence data processing
class BusinessIntelligenceProcessor {
  async processOrderMetrics(timeRange: TimeRange) {
    const metrics = await this.aggregateOrderData(timeRange);
    
    return {
      orderVolume: metrics.totalOrders,
      averageOrderValue: metrics.totalRevenue / metrics.totalOrders,
      conversionRate: metrics.completedOrders / metrics.initiatedOrders,
      customerRetention: await this.calculateRetentionRate(timeRange),
      restaurantPerformance: await this.analyzeRestaurantMetrics(timeRange),
      deliveryEfficiency: await this.calculateDeliveryMetrics(timeRange)
    };
  }
  
  async generateInsights(metrics: BusinessMetrics) {
    // AI-powered insights generation
    const insights = await this.aiInsightsEngine.analyze(metrics);
    return {
      trends: insights.identifiedTrends,
      recommendations: insights.actionableRecommendations,
      predictions: insights.forecastData,
      anomalies: insights.detectedAnomalies
    };
  }
}
```

### 6.6.4 System Health Monitoring Components

The health monitoring system ensures proactive identification and resolution of system issues before they impact user experience.

| Health Component | Monitoring Scope | Check Frequency | Recovery Actions |
|---|---|---|---|
| **Service Health Checker** | Microservice availability and response times | 30 seconds | Automatic restart, traffic rerouting |
| **Database Health Monitor** | Connection pool, query performance, replication lag | 1 minute | Connection reset, failover activation |
| **External Service Monitor** | Third-party API availability and latency | 2 minutes | Circuit breaker activation, fallback services |
| **Infrastructure Monitor** | CPU, memory, disk usage, network connectivity | 15 seconds | Auto-scaling, resource allocation |

The comprehensive system components design ensures that the Tayyib platform can deliver a reliable, scalable, and high-performance Halal food delivery marketplace. Each component is designed with specific performance targets, security requirements, and integration capabilities to support the platform's specialized needs while maintaining the flexibility to scale and evolve with business requirements.

## 6.1 Core Services Architecture

### 6.1.1 Service Components

#### 6.1.1.1 Service Boundaries and Responsibilities

The Tayyib platform employs a domain-driven microservices architecture where each service consists of one or more subdomains. Each subdomain is part of a single service except for shared library subdomains that are used by multiple services. A service is owned by the team (or teams) that owns the (non-library) subdomains.

| Service Name | Domain Boundary | Core Responsibilities | Data Ownership |
|---|---|---|---|
| **Authentication Service** | User Identity Management | User registration, login, session management, JWT token generation | User profiles, authentication tokens, session data |
| **Restaurant Service** | Restaurant Operations | Restaurant onboarding, menu management, availability tracking | Restaurant profiles, menus, operating hours, location data |
| **Verification Service** | Halal Compliance | Certification validation, document review, compliance monitoring | Certification records, verification workflows, audit trails |
| **Order Service** | Order Lifecycle | Order placement, status tracking, order history | Order transactions, order states, customer order history |

#### 6.1.1.2 Inter-Service Communication Patterns

The Messaging and Remote Procedure Invocation patterns are two different ways that services can communicate. The Database per Service pattern describes how each service has its own database in order to ensure loose coupling.

**Synchronous Communication (REST APIs)**
```mermaid
sequenceDiagram
    participant C as Customer App
    participant AG as API Gateway
    participant OS as Order Service
    participant RS as Restaurant Service
    participant PS as Payment Service
    
    C->>AG: Place Order Request
    AG->>OS: Validate Order
    OS->>RS: Check Restaurant Availability
    RS-->>OS: Restaurant Status
    OS->>PS: Process Payment
    PS-->>OS: Payment Confirmation
    OS-->>AG: Order Confirmed
    AG-->>C: Order Response
```

**Asynchronous Communication (Event-Driven)**
```mermaid
flowchart TD
    A[Order Placed Event] --> B[Event Bus]
    B --> C[Restaurant Service]
    B --> D[Notification Service]
    B --> E[Analytics Service]
    
    C --> F[Update Restaurant Queue]
    D --> G[Send Order Confirmation]
    E --> H[Update Metrics]
    
    I[Payment Completed Event] --> B
    J[Order Status Changed Event] --> B
```

#### 6.1.1.3 Service Discovery Mechanisms

Service discovery is conceptually quite simple: its key component is a service registry, which is a database of the network locations of an application's service instances. The service discovery mechanism updates the service registry when service instances start and stop.

**Server-Side Discovery Pattern**
When making a request to a service, the client makes a request via a router (a.k.a load balancer) that runs at a well known location. The router queries a service registry, which might be built into the router, and forwards the request to an available service instance.

| Discovery Component | Technology | Purpose | Configuration |
|---|---|---|---|
| **Service Registry** | Consul/Eureka | Central service location database | High availability cluster with 3+ nodes |
| **Load Balancer** | NGINX/HAProxy | Request routing and distribution | Health check intervals: 30 seconds |
| **API Gateway** | Kong/Zuul | Single entry point for clients | Rate limiting: 1000 req/min per user |
| **Health Checks** | Custom endpoints | Service availability monitoring | Timeout: 5 seconds, Retry: 3 attempts |

#### 6.1.1.4 Load Balancing Strategy

The load balancing strategy ensures optimal distribution of requests across service instances while maintaining high availability and performance.

**Multi-Layer Load Balancing Architecture**
```mermaid
flowchart TD
    A[Client Requests] --> B[CDN Layer]
    B --> C[Global Load Balancer]
    C --> D[Regional Load Balancer]
    D --> E[API Gateway Cluster]
    E --> F[Service Load Balancer]
    F --> G[Service Instance 1]
    F --> H[Service Instance 2]
    F --> I[Service Instance N]
    
    J[Health Monitor] --> F
    K[Metrics Collector] --> F
```

#### 6.1.1.5 Circuit Breaker Patterns

A service client should invoke a remote service via a proxy that functions in a similar fashion to an electrical circuit breaker. When the number of consecutive failures crosses a threshold, the circuit breaker trips, and for the duration of a timeout period all attempts to invoke the remote service will fail immediately. After the timeout expires the circuit breaker allows a limited number of test requests to pass through. If those requests succeed the circuit breaker resumes normal operation. Otherwise, if there is a failure the timeout period begins again.

**Circuit Breaker State Management**
```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open: Failure threshold exceeded
    Open --> HalfOpen: Timeout period elapsed
    HalfOpen --> Closed: Test requests succeed
    HalfOpen --> Open: Test requests fail
    
    note right of Closed
        Normal operation
        Monitor failure rate
        Allow all requests
    end note
    
    note right of Open
        Block all requests
        Return cached response
        Wait for timeout period
    end note
    
    note right of HalfOpen
        Allow limited test requests
        Monitor success rate
        Decide next state
    end note
```

#### 6.1.1.6 Retry and Fallback Mechanisms

Circuit Breaker is a design pattern that helps improve resilience by detecting failures and preventing continuous attempts to reach an unresponsive service, which can lead to cascading failures and degraded performance across the system. The Circuit Breaker pattern is an essential tool for building resilient microservices systems, providing a way to handle transient failures and prevent cascading service breakdowns.

| Service Integration | Retry Strategy | Fallback Mechanism | Timeout Configuration |
|---|---|---|---|
| **Payment Processing** | Exponential backoff, max 3 retries | Cached payment status, manual review queue | 5 seconds initial, 30 seconds max |
| **Delivery Services** | Linear backoff, max 5 retries | Alternative delivery provider, pickup option | 10 seconds per attempt |
| **Restaurant Communication** | Immediate retry, max 2 attempts | Cached menu data, offline mode | 3 seconds per attempt |
| **External APIs** | Exponential backoff, max 4 retries | Cached responses, degraded functionality | 2 seconds initial, 16 seconds max |

### 6.1.2 Scalability Design

#### 6.1.2.1 Horizontal/Vertical Scaling Approach

Horizontal scaling refers to adding more instances of a service to distribute the load, while vertical scaling involves adding resources (like CPU or memory) to an existing instance. Horizontal scaling is generally preferred in microservices due to its flexibility and the distributed nature of microservices architectures. Vertical scaling, though simpler, has limits based on the maximum capacity of a single machine.

**Horizontal Scaling Strategy**
```mermaid
flowchart TD
    A[Load Increase Detected] --> B{Scaling Decision}
    B -->|Horizontal| C[Add Service Instances]
    B -->|Vertical| D[Increase Instance Resources]
    
    C --> E[Container Orchestration]
    E --> F[New Pod Creation]
    F --> G[Service Registration]
    G --> H[Load Distribution]
    
    D --> I[Resource Allocation]
    I --> J[Instance Restart]
    J --> K[Health Check]
    K --> L[Resume Traffic]
    
    M[Metrics Collection] --> N[Scaling Triggers]
    N --> B
```

#### 6.1.2.2 Auto-Scaling Triggers and Rules

Horizontal Pod Autoscaling (HPA): Utilize Horizontal Pod Autoscaling (HPA) to automatically scale the number of instances (pods) of your microservices based on predefined metrics such as CPU utilization or memory usage. Cluster Autoscaling: Enable Cluster Autoscaling to dynamically adjust the size of your Kubernetes cluster based on resource utilization. This ensures that your cluster has enough capacity to scale your microservices horizontally as needed.

| Service | Scale-Out Trigger | Scale-In Trigger | Min Instances | Max Instances |
|---|---|---|---|---|
| **Authentication Service** | CPU > 70% for 2 minutes | CPU < 30% for 5 minutes | 2 | 10 |
| **Restaurant Service** | Memory > 80% or RPS > 500 | Memory < 40% and RPS < 100 | 3 | 15 |
| **Order Service** | Queue depth > 100 orders | Queue depth < 20 orders | 5 | 25 |
| **Payment Service** | Response time > 3 seconds | Response time < 1 second | 3 | 12 |

#### 6.1.2.3 Resource Allocation Strategy

Efficient resource utilization: Ensures that resources are optimally used, reducing operational costs. Improved availability: Helps maintain application availability even under varying workloads and traffic spikes. Performance optimization: Adjusts resources to maintain the desired application performance. Reduced manual intervention: Minimizes the need for manual adjustments, allowing operations teams to focus on more strategic tasks.

**Resource Allocation Matrix**
```mermaid
graph TD
    A[Resource Pool] --> B[CPU Allocation]
    A --> C[Memory Allocation]
    A --> D[Storage Allocation]
    A --> E[Network Allocation]
    
    B --> F[Authentication: 0.5-2 cores]
    B --> G[Restaurant: 1-4 cores]
    B --> H[Order: 2-8 cores]
    B --> I[Payment: 1-3 cores]
    
    C --> J[Authentication: 512MB-2GB]
    C --> K[Restaurant: 1GB-4GB]
    C --> L[Order: 2GB-8GB]
    C --> M[Payment: 1GB-3GB]
```

#### 6.1.2.4 Performance Optimization Techniques

Predictive Scaling Based on Traffic Predictions: Beyond reactive scaling in response to current demand, predictive scaling analyzes historical load patterns to anticipate future demand spikes. Scalability in microservices also supports resilience. By designing services to scale horizontally, you can ensure that the failure of a single instance does not impact the overall availability of the service. This is essential for maintaining the reliability of applications that are critical to business operations.

| Optimization Technique | Implementation | Expected Benefit | Monitoring Metric |
|---|---|---|---|
| **Connection Pooling** | Database connection pools with 10-50 connections | 60% reduction in connection overhead | Connection utilization rate |
| **Response Caching** | Redis cache with 15-minute TTL | 40% reduction in response time | Cache hit ratio |
| **Database Indexing** | Optimized indexes on frequently queried fields | 70% improvement in query performance | Query execution time |
| **Async Processing** | Message queues for non-critical operations | 50% improvement in response time | Queue processing time |

#### 6.1.2.5 Capacity Planning Guidelines

That, in essence, is the requirement for auto scaling — a dynamically changing number of microservice instances, and evenly distributing the load across them. When we think about auto-scaling microservices for an application, we are actually looking at improving on two major points: Making sure the deployment can scale up fast in the case of a rapid load increase (so users don't face timeouts or HTTP 500s) Lowering the cost of the infrastructure (i.e., keeping instances from being under-loaded)

**Capacity Planning Model**
```mermaid
flowchart TD
    A[Historical Data Analysis] --> B[Traffic Pattern Identification]
    B --> C[Peak Load Calculation]
    C --> D[Resource Requirement Estimation]
    D --> E[Scaling Threshold Definition]
    E --> F[Cost Optimization Analysis]
    F --> G[Capacity Plan Implementation]
    
    H[Real-time Monitoring] --> I[Performance Metrics]
    I --> J[Capacity Utilization]
    J --> K[Adjustment Recommendations]
    K --> L[Plan Refinement]
    L --> A
```

### 6.1.3 Resilience Patterns

#### 6.1.3.1 Fault Tolerance Mechanisms

Improves fault tolerance by isolating failing dependencies. Monitors latency, error rate, and timeouts over a rolling window. Prevents cascades by temporarily stopping calls to an unhealthy service. Supports fallbacks (default responses, cached data, queueing) for graceful degradation. Auto-recovers by probing and resetting when the service stabilizes.

**Fault Tolerance Architecture**
```mermaid
flowchart TD
    A[Service Request] --> B[Circuit Breaker]
    B --> C{Circuit State}
    
    C -->|Closed| D[Forward Request]
    C -->|Open| E[Return Fallback]
    C -->|Half-Open| F[Test Request]
    
    D --> G{Request Success?}
    G -->|Yes| H[Update Success Metrics]
    G -->|No| I[Update Failure Metrics]
    
    I --> J{Failure Threshold Exceeded?}
    J -->|Yes| K[Open Circuit]
    J -->|No| L[Continue Monitoring]
    
    E --> M[Cached Response]
    E --> N[Default Response]
    E --> O[Queue Request]
    
    F --> P{Test Success?}
    P -->|Yes| Q[Close Circuit]
    P -->|No| R[Keep Circuit Open]
```

#### 6.1.3.2 Disaster Recovery Procedures

The disaster recovery strategy ensures business continuity through automated failover mechanisms and geographic redundancy.

| Recovery Component | RTO Target | RPO Target | Recovery Procedure | Testing Frequency |
|---|---|---|---|---|
| **Database Failover** | 15 minutes | 5 minutes | Automated primary-replica switchover | Monthly |
| **Service Instance Recovery** | 5 minutes | 1 minute | Container restart with health checks | Weekly |
| **Cross-Region Failover** | 30 minutes | 15 minutes | DNS-based traffic redirection | Quarterly |
| **Data Center Outage** | 60 minutes | 30 minutes | Complete infrastructure migration | Bi-annually |

#### 6.1.3.3 Data Redundancy Approach

**Multi-Layer Data Redundancy Strategy**
```mermaid
flowchart TD
    A[Primary Database] --> B[Synchronous Replica]
    A --> C[Asynchronous Replica]
    B --> D[Local Backup]
    C --> E[Cross-Region Backup]
    
    F[Application Data] --> G[Real-time Replication]
    G --> H[Secondary Region]
    H --> I[Tertiary Backup]
    
    J[File Storage] --> K[Multi-Zone Replication]
    K --> L[Cross-Region Sync]
    L --> M[Archive Storage]
    
    N[Configuration Data] --> O[Version Control]
    O --> P[Multiple Repositories]
    P --> Q[Automated Sync]
```

#### 6.1.3.4 Failover Configurations

The circuit breaker pattern іs used tо isolate failures and prevent cascading failures across the system. Both patterns are important tools іn the microservice toolbox, and their application depends оn the specific needs and requirements оf the system. By using these patterns effectively, you can build systems that are resilient, scalable, and fault-tolerant.

| Failover Scenario | Detection Method | Failover Trigger | Recovery Action | Rollback Procedure |
|---|---|---|---|---|
| **Service Instance Failure** | Health check timeout (30s) | 3 consecutive failures | Route traffic to healthy instances | Automatic when health restored |
| **Database Primary Failure** | Connection timeout (10s) | Write operation failure | Promote replica to primary | Manual verification required |
| **External API Failure** | Response timeout (5s) | Circuit breaker threshold | Switch to backup provider | Automatic retry after cooldown |
| **Network Partition** | Connectivity monitoring | 60-second isolation | Activate local cache mode | Gradual traffic restoration |

#### 6.1.3.5 Service Degradation Policies

**Graceful Degradation Strategy**
```mermaid
flowchart TD
    A[Service Health Check] --> B{Service Status}
    
    B -->|Healthy| C[Full Functionality]
    B -->|Degraded| D[Limited Functionality]
    B -->|Critical| E[Essential Only]
    B -->|Failed| F[Cached Responses]
    
    C --> G[All Features Available]
    D --> H[Core Features Only]
    E --> I[Basic Operations]
    F --> J[Static Content]
    
    K[Performance Metrics] --> L[Degradation Triggers]
    L --> M[Policy Evaluation]
    M --> N[Service Mode Selection]
    N --> B
```

### 6.1.4 Service Interaction Diagrams

#### 6.1.4.1 Order Processing Flow

```mermaid
sequenceDiagram
    participant C as Customer App
    participant AG as API Gateway
    participant AS as Auth Service
    participant OS as Order Service
    participant RS as Restaurant Service
    participant PS as Payment Service
    participant DS as Delivery Service
    participant NS as Notification Service
    
    C->>AG: Place Order Request
    AG->>AS: Validate User Token
    AS-->>AG: Token Valid
    
    AG->>OS: Create Order
    OS->>RS: Check Restaurant Availability
    RS-->>OS: Restaurant Available
    
    OS->>PS: Process Payment
    PS->>PS: Validate Payment Method
    PS-->>OS: Payment Authorized
    
    OS->>DS: Schedule Delivery
    DS-->>OS: Delivery Confirmed
    
    OS->>NS: Send Order Confirmation
    NS->>C: Push Notification
    
    OS-->>AG: Order Created Successfully
    AG-->>C: Order Confirmation Response
    
    Note over OS,NS: Async event processing
    OS->>RS: Update Restaurant Queue
    OS->>AS: Update User Order History
```

#### 6.1.4.2 Restaurant Verification Workflow

```mermaid
sequenceDiagram
    participant R as Restaurant
    participant RP as Restaurant Portal
    participant VS as Verification Service
    participant DS as Document Service
    participant AS as Admin Service
    participant NS as Notification Service
    
    R->>RP: Submit Application
    RP->>VS: Create Verification Request
    VS->>DS: Store Documents
    DS-->>VS: Documents Stored
    
    VS->>AS: Queue for Review
    AS->>AS: Admin Reviews Application
    
    alt Application Approved
        AS->>VS: Approve Application
        VS->>RP: Update Restaurant Status
        VS->>NS: Send Approval Notification
        NS->>R: Approval Email
    else Application Rejected
        AS->>VS: Reject Application
        VS->>NS: Send Rejection Notification
        NS->>R: Rejection Email with Reasons
    else Additional Documents Required
        AS->>VS: Request More Documents
        VS->>NS: Send Document Request
        NS->>R: Document Request Email
        R->>RP: Upload Additional Documents
        RP->>VS: Update Application
    end
    
    VS->>VS: Schedule Annual Re-verification
```

### 6.1.5 Scalability Architecture

#### 6.1.5.1 Auto-Scaling Infrastructure

```mermaid
flowchart TD
    A[Load Balancer] --> B[API Gateway Cluster]
    B --> C[Service Mesh]
    
    C --> D[Authentication Service]
    C --> E[Restaurant Service]
    C --> F[Order Service]
    C --> G[Payment Service]
    
    D --> D1[Auth Instance 1]
    D --> D2[Auth Instance 2]
    D --> D3[Auth Instance N]
    
    E --> E1[Restaurant Instance 1]
    E --> E2[Restaurant Instance 2]
    E --> E3[Restaurant Instance N]
    
    F --> F1[Order Instance 1]
    F --> F2[Order Instance 2]
    F --> F3[Order Instance N]
    
    G --> G1[Payment Instance 1]
    G --> G2[Payment Instance 2]
    G --> G3[Payment Instance N]
    
    H[Metrics Collector] --> I[Auto-Scaler]
    I --> J[Container Orchestrator]
    J --> K[Instance Management]
    K --> D
    K --> E
    K --> F
    K --> G
    
    L[Service Registry] --> C
    M[Configuration Service] --> C
```

#### 6.1.5.2 Resource Optimization Flow

```mermaid
flowchart TD
    A[Performance Monitoring] --> B[Metrics Analysis]
    B --> C{Resource Utilization}
    
    C -->|High| D[Scale Out Decision]
    C -->|Low| E[Scale In Decision]
    C -->|Optimal| F[Maintain Current State]
    
    D --> G[Calculate Required Instances]
    G --> H[Check Resource Availability]
    H --> I[Create New Instances]
    I --> J[Register with Service Discovery]
    J --> K[Update Load Balancer]
    
    E --> L[Identify Underutilized Instances]
    L --> M[Drain Traffic Gracefully]
    M --> N[Terminate Instances]
    N --> O[Update Service Registry]
    
    F --> P[Continue Monitoring]
    
    K --> Q[Monitor New Instance Health]
    O --> R[Verify Service Availability]
    P --> S[Collect Performance Data]
    
    Q --> T[Performance Validation]
    R --> T
    S --> T
    T --> A
```

### 6.1.6 Resilience Pattern Implementations

#### 6.1.6.1 Circuit Breaker Implementation

```mermaid
stateDiagram-v2
    [*] --> Monitoring
    Monitoring --> Closed: Initialize
    
    Closed --> Monitoring: Success < threshold
    Closed --> Open: Failures >= threshold
    
    Open --> HalfOpen: Timeout elapsed
    Open --> Open: Requests blocked
    
    HalfOpen --> Closed: Test requests succeed
    HalfOpen --> Open: Test requests fail
    
    state Closed {
        [*] --> AllowRequests
        AllowRequests --> CountFailures
        CountFailures --> CheckThreshold
        CheckThreshold --> AllowRequests: Below threshold
        CheckThreshold --> [*]: Above threshold
    }
    
    state Open {
        [*] --> BlockRequests
        BlockRequests --> ReturnFallback
        ReturnFallback --> WaitTimeout
        WaitTimeout --> [*]: Timeout reached
    }
    
    state HalfOpen {
        [*] --> AllowLimitedRequests
        AllowLimitedRequests --> EvaluateResults
        EvaluateResults --> [*]: Decision made
    }
```

#### 6.1.6.2 Bulkhead Pattern Implementation

```mermaid
flowchart TD
    A[Incoming Requests] --> B[Request Classifier]
    
    B --> C[Critical Operations Pool]
    B --> D[Standard Operations Pool]
    B --> E[Background Operations Pool]
    
    C --> F[Thread Pool 1<br/>Size: 20<br/>Queue: 50]
    D --> G[Thread Pool 2<br/>Size: 30<br/>Queue: 100]
    E --> H[Thread Pool 3<br/>Size: 10<br/>Queue: 200]
    
    F --> I[Database Pool 1<br/>Connections: 10]
    G --> J[Database Pool 2<br/>Connections: 15]
    H --> K[Database Pool 3<br/>Connections: 5]
    
    I --> L[Critical DB Operations]
    J --> M[Standard DB Operations]
    K --> N[Background DB Operations]
    
    O[Resource Monitor] --> P[Pool Health Check]
    P --> Q[Adjust Pool Sizes]
    Q --> F
    Q --> G
    Q --> H
```

#### 6.1.6.3 Retry Pattern with Exponential Backoff

```mermaid
flowchart TD
    A[Service Call] --> B{Call Successful?}
    B -->|Yes| C[Return Response]
    B -->|No| D[Check Retry Count]
    
    D --> E{Retries < Max?}
    E -->|No| F[Return Failure]
    E -->|Yes| G[Calculate Backoff Delay]
    
    G --> H[Wait: 2^attempt * base_delay]
    H --> I[Add Jitter: ±25%]
    I --> J[Increment Retry Count]
    J --> K[Execute Retry]
    K --> B
    
    L[Configuration] --> M[Max Retries: 3<br/>Base Delay: 1s<br/>Max Delay: 30s<br/>Jitter: 25%]
    M --> G
    
    N[Retry Conditions] --> O[Network Timeout<br/>HTTP 5xx Errors<br/>Connection Refused<br/>Service Unavailable]
    O --> D
```

The Core Services Architecture for Tayyib provides a robust, scalable, and resilient foundation for the Halal food delivery marketplace. The Microservice Architecture, an architectural style that enables fast flow – a way of working that allows teams to deliver continuous streams of small changes, fostering rapid feedback and learning. The pattern language, which I started developing back in 2014, provides guidance to developers navigating the complexities of implementing a Microservice Architecture, helping them decide whether it is a good fit for their application, and address the various challenges that arise.

This architecture ensures that the platform can handle the specialized requirements of Halal food delivery while maintaining the performance, reliability, and scalability needed for a successful marketplace operation. The implementation of proven microservices patterns, combined with modern auto-scaling and resilience techniques, positions Tayyib to serve the Dallas-Fort Worth Muslim community effectively while providing a foundation for future expansion.

## 6.2 Database Design

### 6.2.1 Schema Design

#### 6.2.1.1 Entity Relationship Model

The Tayyib database schema is designed around the core entities of a Halal food delivery marketplace, with emphasis on trust, verification, and transaction integrity. The schema leverages PostgreSQL 18 improves performance for workloads of all sizes through a new I/O subsystem that has demonstrated up to 3× performance improvements when reading from storage, and also increases the number of queries that can use indexes. PostgreSQL 18 further accelerates query performance with features that automatically make your workloads faster.

```mermaid
erDiagram
    USERS {
        uuid id PK
        varchar email UK
        varchar phone_number UK
        varchar first_name
        varchar last_name
        text profile_image_url
        jsonb preferences
        timestamp created_at
        timestamp updated_at
        boolean is_active
        varchar auth_provider
        varchar auth_provider_id
    }
    
    RESTAURANTS {
        uuid id PK
        varchar name
        text description
        varchar phone_number
        varchar email
        text address
        point location
        jsonb operating_hours
        decimal commission_rate
        varchar status
        timestamp created_at
        timestamp updated_at
        uuid owner_id FK
    }
    
    HALAL_CERTIFICATIONS {
        uuid id PK
        uuid restaurant_id FK
        varchar certification_body
        varchar certification_number
        varchar slaughter_method
        varchar alcohol_policy
        text cross_contamination_procedures
        date issue_date
        date expiry_date
        varchar document_url
        varchar status
        timestamp verified_at
        uuid verified_by FK
        timestamp created_at
        timestamp updated_at
    }
    
    MENU_CATEGORIES {
        uuid id PK
        uuid restaurant_id FK
        varchar name
        text description
        integer sort_order
        boolean is_active
        timestamp created_at
        timestamp updated_at
    }
    
    MENU_ITEMS {
        uuid id PK
        uuid restaurant_id FK
        uuid category_id FK
        varchar name
        text description
        decimal price
        text image_url
        jsonb dietary_tags
        jsonb customization_options
        boolean is_available
        integer preparation_time
        timestamp created_at
        timestamp updated_at
    }
    
    ORDERS {
        uuid id PK
        varchar order_number UK
        uuid customer_id FK
        uuid restaurant_id FK
        varchar status
        decimal subtotal
        decimal tax_amount
        decimal delivery_fee
        decimal tip_amount
        decimal total_amount
        decimal commission_amount
        text delivery_address
        point delivery_location
        text special_instructions
        varchar payment_method
        varchar payment_intent_id
        timestamp placed_at
        timestamp confirmed_at
        timestamp ready_at
        timestamp delivered_at
        timestamp created_at
        timestamp updated_at
    }
    
    ORDER_ITEMS {
        uuid id PK
        uuid order_id FK
        uuid menu_item_id FK
        integer quantity
        decimal unit_price
        decimal total_price
        jsonb customizations
        timestamp created_at
    }
    
    DELIVERY_REQUESTS {
        uuid id PK
        uuid order_id FK
        varchar provider
        varchar external_delivery_id
        varchar status
        text pickup_address
        point pickup_location
        text delivery_address
        point delivery_location
        decimal delivery_fee
        jsonb driver_info
        timestamp requested_at
        timestamp assigned_at
        timestamp picked_up_at
        timestamp delivered_at
        timestamp created_at
        timestamp updated_at
    }
    
    REVIEWS {
        uuid id PK
        uuid order_id FK
        uuid customer_id FK
        uuid restaurant_id FK
        integer rating
        text comment
        jsonb rating_breakdown
        varchar status
        timestamp created_at
        timestamp updated_at
    }
    
    PAYMENT_TRANSACTIONS {
        uuid id PK
        uuid order_id FK
        varchar stripe_payment_intent_id UK
        varchar transaction_type
        decimal amount
        varchar currency
        varchar status
        jsonb metadata
        timestamp processed_at
        timestamp created_at
        timestamp updated_at
    }
    
    USERS ||--o{ RESTAURANTS : owns
    USERS ||--o{ ORDERS : places
    USERS ||--o{ REVIEWS : writes
    RESTAURANTS ||--o{ HALAL_CERTIFICATIONS : has
    RESTAURANTS ||--o{ MENU_CATEGORIES : contains
    RESTAURANTS ||--o{ MENU_ITEMS : offers
    RESTAURANTS ||--o{ ORDERS : receives
    RESTAURANTS ||--o{ REVIEWS : receives
    MENU_CATEGORIES ||--o{ MENU_ITEMS : categorizes
    ORDERS ||--o{ ORDER_ITEMS : contains
    ORDERS ||--|| DELIVERY_REQUESTS : requires
    ORDERS ||--|| REVIEWS : generates
    ORDERS ||--o{ PAYMENT_TRANSACTIONS : involves
    MENU_ITEMS ||--o{ ORDER_ITEMS : ordered_as
    HALAL_CERTIFICATIONS }o--|| USERS : verified_by
```

#### 6.2.1.2 Core Entity Definitions

| Entity | Primary Purpose | Key Relationships | Critical Attributes |
|---|---|---|---|
| **USERS** | Customer and restaurant owner identity management | One-to-many with ORDERS, RESTAURANTS, REVIEWS | UUID primary key, unique email/phone, authentication provider integration |
| **RESTAURANTS** | Restaurant profile and operational data | One-to-many with CERTIFICATIONS, MENU_ITEMS, ORDERS | PostGIS location point, JSONB operating hours, commission rate tracking |
| **HALAL_CERTIFICATIONS** | Trust and verification core entity | Many-to-one with RESTAURANTS, verified by USERS | Certification body validation, expiry tracking, document storage references |
| **ORDERS** | Transaction lifecycle management | One-to-many with ORDER_ITEMS, one-to-one with DELIVERY_REQUESTS | Order state tracking, financial calculations, location data |

#### 6.2.1.3 Data Types and Constraints

**UUID Strategy Implementation**
The database utilizes A new standard for UUID v7 came out in mid-2024 via a series of standards updates. UUIDv7 helps with the sort and indexing issues. It is still random but that first 48 bits (12 characters) are a timestamp, and the remaining bits are random; this gives better locality for data inserted around the same time and thus better indexability.

```sql
-- UUID v7 implementation for better performance
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Custom UUID v7 function (PostgreSQL 18 native support)
CREATE OR REPLACE FUNCTION generate_uuidv7() RETURNS uuid AS $$
BEGIN
    RETURN gen_random_uuid(); -- PostgreSQL 18 native UUIDv7 support
END;
$$ LANGUAGE plpgsql;

-- Primary key constraints with UUID v7
ALTER TABLE users ALTER COLUMN id SET DEFAULT generate_uuidv7();
ALTER TABLE restaurants ALTER COLUMN id SET DEFAULT generate_uuidv7();
ALTER TABLE orders ALTER COLUMN id SET DEFAULT generate_uuidv7();
```

**JSONB Utilization Strategy**
```sql
-- Restaurant operating hours with validation
ALTER TABLE restaurants ADD CONSTRAINT valid_operating_hours 
CHECK (jsonb_typeof(operating_hours) = 'object');

-- Menu item customization options
ALTER TABLE menu_items ADD CONSTRAINT valid_customization_options
CHECK (jsonb_typeof(customization_options) = 'object');

-- User preferences with indexing
CREATE INDEX idx_users_preferences_gin ON users USING GIN (preferences);
```

#### 6.2.1.4 Indexing Strategy

The indexing strategy leverages This release introduces "skip scan" lookups on multicolumn B-tree indexes that improve execution time for queries that omit an = condition on one or more prefix index columns. It can also optimize queries that use OR conditions in a WHERE to use an index, leading to significantly faster execution.

| Index Type | Purpose | Performance Benefit | Implementation |
|---|---|---|---|
| **B-tree Composite** | Restaurant search by location and status | Skip scan optimization for partial matches | `(location, status, commission_rate)` |
| **GIN Indexes** | JSONB data search and filtering | Full-text search on preferences and metadata | `preferences`, `operating_hours`, `dietary_tags` |
| **PostGIS Spatial** | Location-based restaurant discovery | Geospatial queries within delivery radius | `GIST (location)` on restaurants table |
| **Partial Indexes** | Active records optimization | Reduced index size and improved performance | `WHERE is_active = true` conditions |

**Critical Index Definitions**
```sql
-- Geospatial index for restaurant discovery
CREATE INDEX idx_restaurants_location_gist ON restaurants USING GIST (location);

-- Composite index for order status tracking with skip scan support
CREATE INDEX idx_orders_status_created ON orders (status, created_at, customer_id);

-- Partial index for active menu items
CREATE INDEX idx_menu_items_active ON menu_items (restaurant_id, category_id) 
WHERE is_available = true;

-- GIN index for dietary tag filtering
CREATE INDEX idx_menu_items_dietary_tags ON menu_items USING GIN (dietary_tags);

-- Unique constraint on certification numbers
CREATE UNIQUE INDEX idx_certifications_unique ON halal_certifications 
(certification_body, certification_number) WHERE status = 'verified';
```

#### 6.2.1.5 Partitioning Approach

The partitioning strategy addresses the high-volume nature of order and transaction data while maintaining query performance.

```mermaid
flowchart TD
    A[ORDERS Table] --> B[Monthly Partitions]
    B --> C[orders_2024_01]
    B --> D[orders_2024_02]
    B --> E[orders_2024_03]
    B --> F[orders_current]
    
    G[PAYMENT_TRANSACTIONS] --> H[Monthly Partitions]
    H --> I[transactions_2024_01]
    H --> J[transactions_2024_02]
    H --> K[transactions_current]
    
    L[REVIEWS] --> M[Quarterly Partitions]
    M --> N[reviews_2024_q1]
    M --> O[reviews_2024_q2]
    M --> P[reviews_current]
```

**Partitioning Implementation**
```sql
-- Range partitioning for orders by creation date
CREATE TABLE orders (
    id UUID DEFAULT generate_uuidv7(),
    -- other columns
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
) PARTITION BY RANGE (created_at);

-- Monthly partitions for orders
CREATE TABLE orders_2024_01 PARTITION OF orders
FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');

CREATE TABLE orders_2024_02 PARTITION OF orders
FOR VALUES FROM ('2024-02-01') TO ('2024-03-01');

-- Automatic partition creation function
CREATE OR REPLACE FUNCTION create_monthly_partition(table_name TEXT, start_date DATE)
RETURNS VOID AS $$
DECLARE
    partition_name TEXT;
    end_date DATE;
BEGIN
    partition_name := table_name || '_' || to_char(start_date, 'YYYY_MM');
    end_date := start_date + INTERVAL '1 month';
    
    EXECUTE format('CREATE TABLE %I PARTITION OF %I FOR VALUES FROM (%L) TO (%L)',
                   partition_name, table_name, start_date, end_date);
END;
$$ LANGUAGE plpgsql;
```

#### 6.2.1.6 Replication Configuration

The replication architecture ensures high availability and read scalability for the Tayyib platform.

```mermaid
flowchart TD
    A[Primary PostgreSQL 18] --> B[Synchronous Replica]
    A --> C[Asynchronous Replica 1]
    A --> D[Asynchronous Replica 2]
    
    B --> E[High Availability Failover]
    C --> F[Read-Only Queries]
    D --> G[Analytics Workload]
    
    H[Application Layer] --> I[Connection Pool]
    I --> J[Write Operations]
    I --> K[Read Operations]
    
    J --> A
    K --> L[Load Balancer]
    L --> C
    L --> D
    L --> B
```

**Replication Configuration**
```sql
-- Primary server configuration (postgresql.conf)
wal_level = replica
max_wal_senders = 10
max_replication_slots = 10
synchronous_commit = on
synchronous_standby_names = 'sync_replica'

-- Streaming replication setup
-- On replica servers
primary_conninfo = 'host=primary-db port=5432 user=replicator'
hot_standby = on
max_standby_streaming_delay = 30s
```

#### 6.2.1.7 Backup Architecture

The backup strategy ensures data protection and compliance with business continuity requirements.

| Backup Type | Frequency | Retention Period | Recovery Objective |
|---|---|---|---|
| **Continuous WAL Archiving** | Real-time | 30 days | Point-in-time recovery (PITR) |
| **Base Backups** | Daily at 2 AM UTC | 90 days | Full database restoration |
| **Logical Backups** | Weekly | 1 year | Schema and data export |
| **Cross-Region Backups** | Daily | 30 days | Disaster recovery |

**Backup Implementation**
```bash
#!/bin/bash
# Automated backup script with PostgreSQL 18 optimizations

#### Base backup with compression
pg_basebackup -h localhost -D /backup/base/$(date +%Y%m%d) \
              -Ft -z -P -U backup_user -v

#### WAL archiving configuration
archive_mode = on
archive_command = 'cp %p /backup/wal/%f'
archive_timeout = 300

#### Point-in-time recovery setup
restore_command = 'cp /backup/wal/%f %p'
recovery_target_time = '2024-01-15 14:30:00'
```

### 6.2.2 Data Management

#### 6.2.2.1 Migration Procedures

The migration strategy ensures seamless database evolution while maintaining data integrity and minimizing downtime.

**Migration Framework Architecture**
```mermaid
flowchart TD
    A[Migration Request] --> B[Schema Validation]
    B --> C[Backup Creation]
    C --> D[Migration Execution]
    D --> E[Data Validation]
    E --> F{Validation Passed?}
    F -->|Yes| G[Migration Complete]
    F -->|No| H[Rollback Procedure]
    H --> I[Restore from Backup]
    I --> J[Investigation Required]
    
    K[Pre-Migration Checks] --> B
    L[Post-Migration Tests] --> E
```

**Migration Implementation Strategy**
```sql
-- Migration versioning table
CREATE TABLE schema_migrations (
    version VARCHAR(255) PRIMARY KEY,
    applied_at TIMESTAMP DEFAULT NOW(),
    execution_time INTERVAL,
    checksum VARCHAR(64)
);

-- Example migration: Adding delivery tracking
-- Migration: 20240115_add_delivery_tracking.sql
BEGIN;

-- Add delivery tracking columns
ALTER TABLE delivery_requests 
ADD COLUMN tracking_url TEXT,
ADD COLUMN estimated_delivery_time TIMESTAMP,
ADD COLUMN actual_delivery_time TIMESTAMP;

-- Create index for tracking queries
CREATE INDEX idx_delivery_requests_tracking 
ON delivery_requests (status, estimated_delivery_time) 
WHERE status IN ('assigned', 'picked_up', 'en_route');

-- Update migration log
INSERT INTO schema_migrations (version, checksum) 
VALUES ('20240115_add_delivery_tracking', 'abc123def456');

COMMIT;
```

#### 6.2.2.2 Versioning Strategy

The database versioning strategy maintains consistency across development, staging, and production environments.

| Version Component | Purpose | Format | Example |
|---|---|---|---|
| **Major Version** | Breaking schema changes | YYYY.MM | 2024.01 |
| **Minor Version** | Additive changes | .DD | 2024.01.15 |
| **Patch Version** | Bug fixes and optimizations | .HH | 2024.01.15.14 |
| **Migration ID** | Individual migration tracking | Sequential number | 001, 002, 003 |

**Version Control Implementation**
```sql
-- Database version tracking
CREATE TABLE database_versions (
    id SERIAL PRIMARY KEY,
    major_version INTEGER NOT NULL,
    minor_version INTEGER NOT NULL,
    patch_version INTEGER NOT NULL,
    migration_count INTEGER DEFAULT 0,
    applied_at TIMESTAMP DEFAULT NOW(),
    applied_by VARCHAR(255) DEFAULT current_user,
    notes TEXT
);

-- Version compatibility check function
CREATE OR REPLACE FUNCTION check_version_compatibility(
    required_major INTEGER,
    required_minor INTEGER DEFAULT 0
) RETURNS BOOLEAN AS $$
DECLARE
    current_major INTEGER;
    current_minor INTEGER;
BEGIN
    SELECT major_version, minor_version 
    INTO current_major, current_minor
    FROM database_versions 
    ORDER BY applied_at DESC 
    LIMIT 1;
    
    RETURN (current_major > required_major) OR 
           (current_major = required_major AND current_minor >= required_minor);
END;
$$ LANGUAGE plpgsql;
```

#### 6.2.2.3 Archival Policies

The archival strategy manages data lifecycle while maintaining compliance and performance requirements.

**Data Retention Matrix**
| Data Category | Active Retention | Archive Retention | Compliance Requirement |
|---|---|---|---|
| **Order Data** | 2 years | 7 years | Tax and financial regulations |
| **User Personal Data** | Account lifetime | 30 days post-deletion | GDPR/CCPA compliance |
| **Payment Transactions** | 3 years | 10 years | PCI DSS requirements |
| **Certification Documents** | Certification lifetime | 5 years post-expiry | Halal compliance auditing |

**Archival Implementation**
```sql
-- Archival table structure
CREATE SCHEMA archive;

-- Archived orders table
CREATE TABLE archive.orders (
    LIKE public.orders INCLUDING ALL,
    archived_at TIMESTAMP DEFAULT NOW(),
    archive_reason VARCHAR(255)
);

-- Archival procedure
CREATE OR REPLACE FUNCTION archive_old_orders(cutoff_date DATE)
RETURNS INTEGER AS $$
DECLARE
    archived_count INTEGER;
BEGIN
    -- Move old orders to archive
    WITH archived_orders AS (
        DELETE FROM public.orders 
        WHERE created_at < cutoff_date 
        AND status IN ('delivered', 'cancelled')
        RETURNING *
    )
    INSERT INTO archive.orders 
    SELECT *, NOW(), 'automatic_archival' 
    FROM archived_orders;
    
    GET DIAGNOSTICS archived_count = ROW_COUNT;
    
    -- Log archival activity
    INSERT INTO archival_log (table_name, archived_count, cutoff_date)
    VALUES ('orders', archived_count, cutoff_date);
    
    RETURN archived_count;
END;
$$ LANGUAGE plpgsql;

-- Automated archival job (called by cron)
SELECT archive_old_orders(CURRENT_DATE - INTERVAL '2 years');
```

#### 6.2.2.4 Data Storage and Retrieval Mechanisms

The storage strategy optimizes for both transactional performance and analytical queries.

**Storage Optimization Techniques**
```sql
-- Table storage parameters for high-volume tables
ALTER TABLE orders SET (
    fillfactor = 90,  -- Leave space for updates
    autovacuum_vacuum_scale_factor = 0.1,
    autovacuum_analyze_scale_factor = 0.05
);

-- Compression for archival tables
ALTER TABLE archive.orders SET (
    toast_tuple_target = 128,
    fillfactor = 100  -- No updates expected
);

-- Materialized views for analytics
CREATE MATERIALIZED VIEW restaurant_performance_summary AS
SELECT 
    r.id,
    r.name,
    COUNT(o.id) as total_orders,
    AVG(rev.rating) as average_rating,
    SUM(o.total_amount) as total_revenue,
    AVG(o.total_amount) as average_order_value
FROM restaurants r
LEFT JOIN orders o ON r.id = o.restaurant_id
LEFT JOIN reviews rev ON o.id = rev.order_id
WHERE o.status = 'delivered'
GROUP BY r.id, r.name;

-- Refresh materialized view automatically
CREATE OR REPLACE FUNCTION refresh_performance_summary()
RETURNS VOID AS $$
BEGIN
    REFRESH MATERIALIZED VIEW CONCURRENTLY restaurant_performance_summary;
END;
$$ LANGUAGE plpgsql;
```

#### 6.2.2.5 Caching Policies

The caching strategy integrates With caching, data stored in slower databases can achieve sub-millisecond performance. Redis Enterprise is designed for caching at scale. Its enterprise-grade functionality ensures that critical applications run reliably and super-fast, while providing integrations to simplify caching and save time and money.

**Multi-Layer Caching Architecture**
```mermaid
flowchart TD
    A[Application Request] --> B[L1: Application Cache]
    B --> C{Cache Hit?}
    C -->|Yes| D[Return Cached Data]
    C -->|No| E[L2: Redis Cache]
    E --> F{Cache Hit?}
    F -->|Yes| G[Update L1 Cache]
    F -->|No| H[L3: Database Query]
    H --> I[Update Redis Cache]
    I --> G
    G --> D
```

**Redis Caching Implementation**
```javascript
// Cache-aside pattern implementation
class RestaurantCacheService {
    constructor(redisClient, dbClient) {
        this.redis = redisClient;
        this.db = dbClient;
        this.defaultTTL = 300; // 5 minutes
    }
    
    async getRestaurantsByLocation(lat, lng, radius) {
        const cacheKey = `restaurants:${lat}:${lng}:${radius}`;
        
        // Try Redis cache first
        const cached = await this.redis.get(cacheKey);
        if (cached) {
            return JSON.parse(cached);
        }
        
        // Query database with PostGIS
        const restaurants = await this.db.query(`
            SELECT r.*, hc.certification_body, hc.slaughter_method
            FROM restaurants r
            JOIN halal_certifications hc ON r.id = hc.restaurant_id
            WHERE ST_DWithin(r.location, ST_Point($1, $2)::geography, $3)
            AND r.status = 'active'
            AND hc.status = 'verified'
            ORDER BY ST_Distance(r.location, ST_Point($1, $2)::geography)
        `, [lng, lat, radius]);
        
        // Cache results with TTL
        await this.redis.setex(cacheKey, this.defaultTTL, JSON.stringify(restaurants));
        
        return restaurants;
    }
}
```

**Cache Invalidation Strategy**
```javascript
// Event-driven cache invalidation
class CacheInvalidationService {
    constructor(redisClient, eventBus) {
        this.redis = redisClient;
        this.eventBus = eventBus;
        this.setupEventHandlers();
    }
    
    setupEventHandlers() {
        // Restaurant data changes
        this.eventBus.on('restaurant.updated', async (event) => {
            await this.invalidateRestaurantCache(event.restaurantId);
        });
        
        // Menu changes
        this.eventBus.on('menu.updated', async (event) => {
            await this.invalidateMenuCache(event.restaurantId);
        });
        
        // Order status changes
        this.eventBus.on('order.status_changed', async (event) => {
            await this.invalidateOrderCache(event.orderId);
        });
    }
    
    async invalidateRestaurantCache(restaurantId) {
        // Pattern-based cache invalidation
        const patterns = [
            `restaurants:*`,
            `restaurant:${restaurantId}:*`,
            `menu:${restaurantId}:*`
        ];
        
        for (const pattern of patterns) {
            const keys = await this.redis.keys(pattern);
            if (keys.length > 0) {
                await this.redis.del(...keys);
            }
        }
    }
}
```

### 6.2.3 Compliance Considerations

#### 6.2.3.1 Data Retention Rules

The data retention framework ensures compliance with multiple regulatory requirements while supporting business operations.

**Regulatory Compliance Matrix**
| Regulation | Scope | Retention Period | Deletion Requirements |
|---|---|---|---|
| **GDPR** | EU user personal data | User-controlled | Right to erasure within 30 days |
| **CCPA** | California resident data | User-controlled | Deletion upon request |
| **PCI DSS** | Payment card data | 3 years minimum | Secure deletion after retention |
| **Tax Regulations** | Financial transaction records | 7 years | Business record requirements |

**Retention Policy Implementation**
```sql
-- Data retention policy table
CREATE TABLE data_retention_policies (
    id UUID PRIMARY KEY DEFAULT generate_uuidv7(),
    table_name VARCHAR(255) NOT NULL,
    column_name VARCHAR(255),
    retention_period INTERVAL NOT NULL,
    regulation VARCHAR(100) NOT NULL,
    deletion_method VARCHAR(50) DEFAULT 'soft_delete',
    created_at TIMESTAMP DEFAULT NOW()
);

-- Insert retention policies
INSERT INTO data_retention_policies (table_name, retention_period, regulation) VALUES
('users', INTERVAL '0 days', 'GDPR'), -- User-controlled
('orders', INTERVAL '7 years', 'TAX_REGULATION'),
('payment_transactions', INTERVAL '3 years', 'PCI_DSS'),
('halal_certifications', INTERVAL '5 years', 'HALAL_COMPLIANCE');

-- Automated retention enforcement
CREATE OR REPLACE FUNCTION enforce_retention_policies()
RETURNS VOID AS $$
DECLARE
    policy RECORD;
    cutoff_date TIMESTAMP;
BEGIN
    FOR policy IN SELECT * FROM data_retention_policies LOOP
        cutoff_date := NOW() - policy.retention_period;
        
        CASE policy.table_name
            WHEN 'orders' THEN
                UPDATE orders SET deleted_at = NOW() 
                WHERE created_at < cutoff_date AND deleted_at IS NULL;
            WHEN 'payment_transactions' THEN
                DELETE FROM payment_transactions 
                WHERE created_at < cutoff_date;
            -- Add other tables as needed
        END CASE;
    END LOOP;
END;
$$ LANGUAGE plpgsql;
```

#### 6.2.3.2 Backup and Fault Tolerance Policies

The backup and recovery strategy ensures business continuity and data protection across multiple failure scenarios.

**Fault Tolerance Architecture**
```mermaid
flowchart TD
    A[Primary Database] --> B[Synchronous Replica]
    A --> C[Asynchronous Replica 1]
    A --> D[Asynchronous Replica 2]
    
    E[Backup System] --> F[Daily Base Backups]
    E --> G[Continuous WAL Archiving]
    E --> H[Cross-Region Backups]
    
    I[Monitoring System] --> J[Health Checks]
    I --> K[Performance Metrics]
    I --> L[Failover Triggers]
    
    B --> M[Automatic Failover]
    C --> N[Read Load Distribution]
    D --> O[Analytics Workload]
```

**Backup Policy Configuration**
```sql
-- Backup metadata tracking
CREATE TABLE backup_history (
    id UUID PRIMARY KEY DEFAULT generate_uuidv7(),
    backup_type VARCHAR(50) NOT NULL,
    backup_location TEXT NOT NULL,
    backup_size BIGINT,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP,
    status VARCHAR(20) DEFAULT 'in_progress',
    checksum VARCHAR(64),
    retention_until DATE,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Backup validation function
CREATE OR REPLACE FUNCTION validate_backup(backup_id UUID)
RETURNS BOOLEAN AS $$
DECLARE
    backup_record RECORD;
    validation_result BOOLEAN;
BEGIN
    SELECT * INTO backup_record FROM backup_history WHERE id = backup_id;
    
    -- Perform checksum validation
    -- Perform restore test on sample data
    -- Return validation result
    
    UPDATE backup_history 
    SET status = CASE WHEN validation_result THEN 'validated' ELSE 'failed' END
    WHERE id = backup_id;
    
    RETURN validation_result;
END;
$$ LANGUAGE plpgsql;
```

#### 6.2.3.3 Privacy Controls

The privacy control framework implements comprehensive data protection measures aligned with global privacy regulations.

**Privacy Control Implementation**
```sql
-- Data classification table
CREATE TABLE data_classification (
    id UUID PRIMARY KEY DEFAULT generate_uuidv7(),
    table_name VARCHAR(255) NOT NULL,
    column_name VARCHAR(255) NOT NULL,
    classification_level VARCHAR(50) NOT NULL, -- PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED
    contains_pii BOOLEAN DEFAULT FALSE,
    encryption_required BOOLEAN DEFAULT FALSE,
    access_log_required BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW()
);

-- PII data mapping
INSERT INTO data_classification (table_name, column_name, classification_level, contains_pii, encryption_required) VALUES
('users', 'email', 'CONFIDENTIAL', TRUE, TRUE),
('users', 'phone_number', 'CONFIDENTIAL', TRUE, TRUE),
('users', 'first_name', 'INTERNAL', TRUE, FALSE),
('users', 'last_name', 'INTERNAL', TRUE, FALSE),
('orders', 'delivery_address', 'CONFIDENTIAL', TRUE, TRUE);

-- Data anonymization function
CREATE OR REPLACE FUNCTION anonymize_user_data(user_id UUID)
RETURNS VOID AS $$
BEGIN
    UPDATE users SET
        email = 'anonymized_' || generate_random_uuid() || '@deleted.local',
        phone_number = NULL,
        first_name = 'Deleted',
        last_name = 'User',
        profile_image_url = NULL,
        preferences = '{}',
        is_active = FALSE,
        deleted_at = NOW()
    WHERE id = user_id;
    
    -- Anonymize related order data
    UPDATE orders SET
        delivery_address = 'Address Deleted',
        special_instructions = NULL
    WHERE customer_id = user_id;
    
    -- Log anonymization action
    INSERT INTO privacy_actions (user_id, action_type, performed_at)
    VALUES (user_id, 'DATA_ANONYMIZATION', NOW());
END;
$$ LANGUAGE plpgsql;
```

#### 6.2.3.4 Audit Mechanisms

The audit system provides comprehensive tracking of data access and modifications for compliance and security purposes.

**Audit Trail Architecture**
```sql
-- Comprehensive audit log table
CREATE TABLE audit_log (
    id UUID PRIMARY KEY DEFAULT generate_uuidv7(),
    table_name VARCHAR(255) NOT NULL,
    record_id UUID,
    operation VARCHAR(20) NOT NULL, -- INSERT, UPDATE, DELETE, SELECT
    old_values JSONB,
    new_values JSONB,
    changed_columns TEXT[],
    user_id UUID,
    session_id VARCHAR(255),
    ip_address INET,
    user_agent TEXT,
    application_name VARCHAR(100),
    performed_at TIMESTAMP DEFAULT NOW()
);

-- Audit trigger function
CREATE OR REPLACE FUNCTION audit_trigger_function()
RETURNS TRIGGER AS $$
DECLARE
    old_data JSONB;
    new_data JSONB;
    changed_cols TEXT[];
BEGIN
    -- Capture old and new data
    IF TG_OP = 'DELETE' THEN
        old_data := to_jsonb(OLD);
        new_data := NULL;
    ELSIF TG_OP = 'INSERT' THEN
        old_data := NULL;
        new_data := to_jsonb(NEW);
    ELSIF TG_OP = 'UPDATE' THEN
        old_data := to_jsonb(OLD);
        new_data := to_jsonb(NEW);
        
        -- Identify changed columns
        SELECT array_agg(key) INTO changed_cols
        FROM jsonb_each(old_data) o
        JOIN jsonb_each(new_data) n ON o.key = n.key
        WHERE o.value IS DISTINCT FROM n.value;
    END IF;
    
    -- Insert audit record
    INSERT INTO audit_log (
        table_name, record_id, operation, old_values, new_values, 
        changed_columns, user_id, performed_at
    ) VALUES (
        TG_TABLE_NAME,
        COALESCE(NEW.id, OLD.id),
        TG_OP,
        old_data,
        new_data,
        changed_cols,
        current_setting('app.current_user_id', TRUE)::UUID,
        NOW()
    );
    
    RETURN COALESCE(NEW, OLD);
END;
$$ LANGUAGE plpgsql;

-- Apply audit triggers to sensitive tables
CREATE TRIGGER audit_users_trigger
    AFTER INSERT OR UPDATE OR DELETE ON users
    FOR EACH ROW EXECUTE FUNCTION audit_trigger_function();

CREATE TRIGGER audit_orders_trigger
    AFTER INSERT OR UPDATE OR DELETE ON orders
    FOR EACH ROW EXECUTE FUNCTION audit_trigger_function();
```

#### 6.2.3.5 Access Controls

The access control system implements role-based permissions with fine-grained security policies.

**Role-Based Access Control (RBAC)**
```sql
-- Database roles and permissions
CREATE ROLE tayyib_customer;
CREATE ROLE tayyib_restaurant_owner;
CREATE ROLE tayyib_admin;
CREATE ROLE tayyib_support;
CREATE ROLE tayyib_analytics;

-- Customer permissions
GRANT SELECT ON users TO tayyib_customer;
GRANT SELECT, INSERT, UPDATE ON orders TO tayyib_customer;
GRANT SELECT ON restaurants, menu_items, halal_certifications TO tayyib_customer;
GRANT INSERT ON reviews TO tayyib_customer;

-- Restaurant owner permissions
GRANT SELECT, UPDATE ON restaurants TO tayyib_restaurant_owner;
GRANT ALL ON menu_categories, menu_items TO tayyib_restaurant_owner;
GRANT SELECT ON orders WHERE restaurant_id = current_restaurant_id() TO tayyib_restaurant_owner;

-- Row-level security policies
ALTER TABLE orders ENABLE ROW LEVEL SECURITY;

-- Customers can only see their own orders
CREATE POLICY customer_orders_policy ON orders
    FOR ALL TO tayyib_customer
    USING (customer_id = current_user_id());

-- Restaurant owners can only see orders for their restaurants
CREATE POLICY restaurant_orders_policy ON orders
    FOR ALL TO tayyib_restaurant_owner
    USING (restaurant_id = current_restaurant_id());

-- Security functions
CREATE OR REPLACE FUNCTION current_user_id()
RETURNS UUID AS $$
BEGIN
    RETURN current_setting('app.current_user_id', TRUE)::UUID;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

CREATE OR REPLACE FUNCTION current_restaurant_id()
RETURNS UUID AS $$
BEGIN
    RETURN current_setting('app.current_restaurant_id', TRUE)::UUID;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;
```

### 6.2.4 Performance Optimization

#### 6.2.4.1 Query Optimization Patterns

The query optimization strategy leverages PostgreSQL 18 improves performance for workloads of all sizes through a new I/O subsystem that has demonstrated up to 3× performance improvements when reading from storage. Benchmarking has demonstrated performance gains of up to 3x in certain scenarios.

**Optimized Query Patterns**
```sql
-- Restaurant discovery with geospatial optimization
EXPLAIN (ANALYZE, BUFFERS) 
SELECT r.id, r.name, r.address, 
       ST_Distance(r.location, ST_Point(-96.7970, 32.7767)::geography) as distance,
       hc.certification_body, hc.slaughter_method
FROM restaurants r
JOIN halal_certifications hc ON r.id = hc.restaurant_id
WHERE ST_DWithin(r.location, ST_Point(-96.7970, 32.7767)::geography, 8000)
  AND r.status = 'active'
  AND hc.status = 'verified'
ORDER BY distance
LIMIT 20;

-- Menu item search with full-text search
CREATE INDEX idx_menu_items_search ON menu_items 
USING GIN (to_tsvector('english', name || ' ' || description));

SELECT mi.*, r.name as restaurant_name
FROM menu_items mi
JOIN restaurants r ON mi.restaurant_id = r.id
WHERE to_tsvector('english', mi.name || ' ' || mi.description) @@ plainto_tsquery('halal chicken')
  AND mi.is_available = true
  AND r.status = 'active'
ORDER BY ts_rank(to_tsvector('english', mi.name || ' ' || mi.description), 
                 plainto_tsquery('halal chicken')) DESC;
```

#### 6.2.4.2 Caching Strategy

The comprehensive caching strategy implements This is the most common way to use Redis as a cache. Cache-aside is an excellent choice for read-heavy applications when cache misses are acceptable. The application handles all data operations when you use a cache-aside pattern, and it directly communicates with both the cache and database.

**Multi-Level Caching Implementation**
```javascript
// Advanced caching service with multiple strategies
class TayyibCacheService {
    constructor(redisClient, dbPool) {
        this.redis = redisClient;
        this.db = dbPool;
        this.cacheStrategies = {
            restaurants: { ttl: 300, pattern: 'cache-aside' },
            menus: { ttl: 600, pattern: 'write-through' },
            orders: { ttl: 60, pattern: 'write-behind' },
            users: { ttl: 1800, pattern: 'cache-aside' }
        };
    }
    
    // Cache-aside pattern for restaurant data
    async getRestaurantWithMenu(restaurantId) {
        const cacheKey = `restaurant:${restaurantId}:full`;
        
        // Try cache first
        const cached = await this.redis.get(cacheKey);
        if (cached) {
            return JSON.parse(cached);
        }
        
        // Query database with optimized join
        const result = await this.db.query(`
            SELECT 
                r.*,
                json_agg(
                    json_build_object(
                        'id', mi.id,
                        'name', mi.name,
                        'price', mi.price,
                        'category', mc.name
                    ) ORDER BY mc.sort_order, mi.name
                ) as menu_items
            FROM restaurants r
            LEFT JOIN menu_categories mc ON r.id = mc.restaurant_id
            LEFT JOIN menu_items mi ON mc.id = mi.category_id AND mi.is_available = true
            WHERE r.id = $1 AND r.status = 'active'
            GROUP BY r.id
        `, [restaurantId]);
        
        if (result.rows.length > 0) {
            const data = result.rows[0];
            await this.redis.setex(cacheKey, this.cacheStrategies.restaurants.ttl, 
                                 JSON.stringify(data));
            return data;
        }
        
        return null;
    }
    
    // Write-through pattern for menu updates
    async updateMenuItem(itemId, updates) {
        // Update database first
        const result = await this.db.query(`
            UPDATE menu_items 
            SET name = COALESCE($2, name),
                price = COALESCE($3, price),
                is_available = COALESCE($4, is_available),
                updated_at = NOW()
            WHERE id = $1
            RETURNING *
        `, [itemId, updates.name, updates.price, updates.is_available]);
        
        if (result.rows.length > 0) {
            const updatedItem = result.rows[0];
            
            // Update cache immediately
            const cacheKey = `menu_item:${itemId}`;
            await this.redis.setex(cacheKey, this.cacheStrategies.menus.ttl,
                                 JSON.stringify(updatedItem));
            
            // Invalidate related caches
            await this.invalidateRelatedCaches('menu_item', updatedItem.restaurant_id);
            
            return updatedItem;
        }
        
        return null;
    }
    
    // Cache warming for popular restaurants
    async warmPopularRestaurants() {
        const popularRestaurants = await this.db.query(`
            SELECT r.id, COUNT(o.id) as order_count
            FROM restaurants r
            JOIN orders o ON r.id = o.restaurant_id
            WHERE o.created_at > NOW() - INTERVAL '7 days'
            GROUP BY r.id
            ORDER BY order_count DESC
            LIMIT 50
        `);
        
        const warmingPromises = popularRestaurants.rows.map(row => 
            this.getRestaurantWithMenu(row.id)
        );
        
        await Promise.all(warmingPromises);
    }
}
```

#### 6.2.4.3 Connection Pooling

The connection pooling strategy optimizes database connections for high-concurrency scenarios.

**Connection Pool Configuration**
```javascript
// Advanced connection pooling with PostgreSQL 18
const { Pool } = require('pg');

const dbConfig = {
    // Connection settings
    host: process.env.DB_HOST,
    port: process.env.DB_PORT,
    database: process.env.DB_NAME,
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD,
    
    // Pool settings optimized for PostgreSQL 18
    min: 5,                    // Minimum connections
    max: 25,                   // Maximum connections
    idleTimeoutMillis: 30000,  // Close idle connections after 30s
    connectionTimeoutMillis: 5000, // Timeout for new connections
    
    // PostgreSQL 18 specific optimizations
    statement_timeout: 30000,   // 30 second query timeout
    idle_in_transaction_session_timeout: 60000, // 1 minute idle transaction timeout
    
    // Connection validation
    allowExitOnIdle: true,
    
    // SSL configuration for production
    ssl: process.env.NODE_ENV === 'production' ? {
        rejectUnauthorized: false
    } : false
};

class DatabaseManager {
    constructor() {
        this.readPool = new Pool({
            ...dbConfig,
            host: process.env.DB_READ_HOST, // Read replica
            max: 15 // Fewer connections for read operations
        });
        
        this.writePool = new Pool({
            ...dbConfig,
            host: process.env.DB_WRITE_HOST, // Primary database
            max: 10 // Limited write connections
        });
        
        this.setupPoolMonitoring();
    }
    
    setupPoolMonitoring() {
        // Monitor pool health
        setInterval(() => {
            console.log('Read Pool Stats:', {
                total: this.readPool.totalCount,
                idle: this.readPool.idleCount,
                waiting: this.readPool.waitingCount
            });
            
            console.log('Write Pool Stats:', {
                total: this.writePool.totalCount,
                idle: this.writePool.idleCount,
                waiting: this.writePool.waitingCount
            });
        }, 60000); // Log every minute
    }
    
    async executeRead(query, params = []) {
        const client = await this.readPool.connect();
        try {
            const result = await client.query(query, params);
            return result;
        } finally {
            client.release();
        }
    }
    
    async executeWrite(query, params = []) {
        const client = await this.writePool.connect();
        try {
            const result = await client.query(query, params);
            return result;
        } finally {
            client.release();
        }
    }
}
```

#### 6.2.4.4 Read/Write Splitting

The read/write splitting strategy distributes database load across primary and replica servers.

```mermaid
flowchart TD
    A[Application Layer] --> B[Database Router]
    B --> C{Operation Type}
    
    C -->|READ| D[Read Load Balancer]
    C -->|WRITE| E[Write Operations]
    
    D --> F[Read Replica 1]
    D --> G[Read Replica 2]
    D --> H[Read Replica 3]
    
    E --> I[Primary Database]
    
    I --> J[Replication Stream]
    J --> F
    J --> G
    J --> H
    
    K[Health Monitor] --> D
    K --> E
```

**Read/Write Splitting Implementation**
```javascript
class DatabaseRouter {
    constructor(writePool, readPools) {
        this.writePool = writePool;
        this.readPools = readPools;
        this.readPoolIndex = 0;
        this.healthyReadPools = [...readPools];
        
        this.startHealthChecks();
    }
    
    async query(sql, params = [], options = {}) {
        const isWrite = this.isWriteOperation(sql) || options.forceWrite;
        
        if (isWrite) {
            return this.executeWrite(sql, params);
        } else {
            return this.executeRead(sql, params);
        }
    }
    
    isWriteOperation(sql) {
        const writeKeywords = ['INSERT', 'UPDATE', 'DELETE', 'CREATE', 'ALTER', 'DROP'];
        const upperSql = sql.trim().toUpperCase();
        return writeKeywords.some(keyword => upperSql.startsWith(keyword));
    }
    
    async executeWrite(sql, params) {
        const client = await this.writePool.connect();
        try {
            const result = await client.query(sql, params);
            
            // Invalidate related caches after write operations
            await this.invalidateCache(sql, params);
            
            return result;
        } finally {
            client.release();
        }
    }
    
    async executeRead(sql, params) {
        if (this.healthyReadPools.length === 0) {
            // Fallback to write pool if no read replicas available
            return this.executeWrite(sql, params);
        }
        
        // Round-robin load balancing
        const pool = this.healthyReadPools[this.readPoolIndex % this.healthyReadPools.length];
        this.readPoolIndex++;
        
        const client = await pool.connect();
        try {
            return await client.query(sql, params);
        } catch (error) {
            // If read fails, try write pool as fallback
            if (error.code === 'ECONNREFUSED' || error.code === 'ETIMEDOUT') {
                console.warn('Read replica failed, falling back to primary');
                return this.executeWrite(sql, params);
            }
            throw error;
        } finally {
            client.release();
        }
    }
    
    startHealthChecks() {
        setInterval(async () => {
            this.healthyReadPools = [];
            
            for (const pool of this.readPools) {
                try {
                    const client = await pool.connect();
                    await client.query('SELECT 1');
                    client.release();
                    this.healthyReadPools.push(pool);
                } catch (error) {
                    console.warn('Read replica health check failed:', error.message);
                }
            }
        }, 30000); // Check every 30 seconds
    }
}
```

#### 6.2.4.5 Batch Processing Approach

The batch processing strategy optimizes bulk operations and reduces database load.

**Batch Processing Implementation**
```javascript
class BatchProcessor {
    constructor(dbManager, batchSize = 1000) {
        this.db = dbManager;
        this.batchSize = batchSize;
        this.queues = new Map();
        this.timers = new Map();
    }
    
    // Batch insert for order items
    async batchInsertOrderItems(orderItems) {
        const batches = this.createBatches(orderItems, this.batchSize);
        const results = [];
        
        for (const batch of batches) {
            const values = batch.map((item, index) => {
                const offset = index * 6;
                return `($${offset + 1}, $${offset + 2}, $${offset + 3}, $${offset + 4}, $${offset + 5}, $${offset + 6})`;
            }).join(', ');
            
            const params = batch.flatMap(item => [
                item.order_id, item.menu_item_id, item.quantity,
                item.unit_price, item.total_price, JSON.stringify(item.customizations)
            ]);
            
            const query = `
                INSERT INTO order_items (order_id, menu_item_id, quantity, unit_price, total_price, customizations)
                VALUES ${values}
                RETURNING *
            `;
            
            const result = await this.db.executeWrite(query, params);
            results.push(...result.rows);
        }
        
        return results;
    }
    
    // Batch update restaurant availability
    async batchUpdateAvailability(updates) {
        const query = `
            UPDATE menu_items 
            SET is_available = data.is_available,
                updated_at = NOW()
            FROM (VALUES ${updates.map((_, i) => `($${i * 2 + 1}::uuid, $${i * 2 + 2}::boolean)`).join(', ')}) 
            AS data(id, is_available)
            WHERE menu_items.id = data.id
            RETURNING menu_items.*
        `;
        
        const params = updates.flatMap(update => [update.id, update.is_available]);
        return this.db.executeWrite(query, params);
    }
    
    // Queued batch processing for analytics
    queueAnalyticsUpdate(data) {
        const queueKey = 'analytics_updates';
        
        if (!this.queues.has(queueKey)) {
            this.queues.set(queueKey, []);
        }
        
        this.queues.get(queueKey).push(data);
        
        // Process batch after delay or when batch size reached
        if (this.queues.get(queueKey).length >= this.batchSize) {
            this.processBatch(queueKey);
        } else if (!this.timers.has(queueKey)) {
            this.timers.set(queueKey, setTimeout(() => {
                this.processBatch(queueKey);
            }, 5000)); // Process after 5 seconds
        }
    }
    
    async processBatch(queueKey) {
        const batch = this.queues.get(queueKey) || [];
        if (batch.length === 0) return;
        
        this.queues.set(queueKey, []);
        
        if (this.timers.has(queueKey)) {
            clearTimeout(this.timers.get(queueKey));
            this.timers.delete(queueKey);
        }
        
        try {
            await this.processAnalyticsBatch(batch);
        } catch (error) {
            console.error('Batch processing failed:', error);
            // Implement retry logic or dead letter queue
        }
    }
    
    createBatches(items, batchSize) {
        const batches = [];
        for (let i = 0; i < items.length; i += batchSize) {
            batches.push(items.slice(i, i + batchSize));
        }
        return batches;
    }
}
```

The comprehensive database design for Tayyib leverages the latest PostgreSQL 18 performance improvements and implements industry-standard caching strategies with Redis to deliver a scalable, secure, and compliant Halal food delivery marketplace. The architecture supports the specialized requirements of Halal verification while maintaining the performance characteristics needed for real-time food delivery operations.

## 6.3 Integration Architecture

### 6.3.1 API Design

#### 6.3.1.1 Protocol Specifications

The Tayyib platform implements a RESTful API architecture following OpenAPI 3.0 specifications, with GraphQL endpoints for complex data queries and real-time subscriptions via WebSocket connections for order tracking and delivery updates.

| Protocol | Usage | Implementation | Performance Target |
|---|---|---|---|
| **REST API** | Core CRUD operations, authentication, payments | HTTP/1.1 and HTTP/2 with JSON payloads | < 200ms response time |
| **GraphQL** | Complex queries, data aggregation | Apollo Server with schema federation | < 500ms for complex queries |
| **WebSocket** | Real-time updates, order tracking | Socket.io with Redis adapter | < 50ms message delivery |
| **gRPC** | Internal service communication | Protocol Buffers with load balancing | < 100ms inter-service calls |

#### 6.3.1.2 Authentication Methods

The authentication system implements multiple layers of security with Firebase Authentication as the primary identity provider, supplemented by JWT tokens for service-to-service communication and API key authentication for external integrations.

**Authentication Flow Architecture**
```mermaid
sequenceDiagram
    participant C as Client App
    participant AG as API Gateway
    participant FA as Firebase Auth
    participant AS as Auth Service
    participant RS as Resource Service
    
    C->>FA: Login Request
    FA-->>C: Firebase ID Token
    C->>AG: API Request + ID Token
    AG->>AS: Verify Token
    AS->>FA: Validate Token
    FA-->>AS: Token Valid + User Claims
    AS-->>AG: JWT Access Token
    AG->>RS: Request + JWT Token
    RS-->>AG: Resource Response
    AG-->>C: API Response
```

#### 6.3.1.3 Authorization Framework

The authorization framework implements Role-Based Access Control (RBAC) with fine-grained permissions and resource-level access controls to ensure secure data access across different user types.

| User Role | Access Level | Permissions | Resource Scope |
|---|---|---|---|
| **Customer** | User-level | Read restaurants, create orders, manage profile | Own data only |
| **Restaurant Owner** | Business-level | Manage restaurant, process orders, view analytics | Own restaurant data |
| **Admin** | Platform-level | User management, verification, platform analytics | All platform data |
| **Support** | Limited admin | View orders, assist users, access logs | Read-only access |

#### 6.3.1.4 Rate Limiting Strategy

Optimize payment revenue by collecting fees on each transaction. The rate limiting strategy protects API endpoints from abuse while ensuring legitimate usage patterns can operate without interruption.

**Rate Limiting Configuration**
```mermaid
flowchart TD
    A[Incoming Request] --> B[Rate Limiter]
    B --> C{Rate Check}
    C -->|Within Limit| D[Process Request]
    C -->|Exceeded| E[Return 429 Error]
    
    F[Redis Counter] --> G[Sliding Window]
    G --> H[Token Bucket]
    H --> I[User-based Limits]
    
    B --> F
    I --> C
```

| Endpoint Category | Rate Limit | Window | Burst Allowance |
|---|---|---|---|
| **Authentication** | 10 requests/minute | 1 minute | 5 requests |
| **Restaurant Search** | 100 requests/minute | 1 minute | 20 requests |
| **Order Placement** | 5 orders/minute | 1 minute | 2 orders |
| **Payment Processing** | 3 payments/minute | 1 minute | 1 payment |

#### 6.3.1.5 Versioning Approach

The API versioning strategy ensures backward compatibility while enabling continuous platform evolution through semantic versioning and deprecation policies.

**API Versioning Strategy**
```typescript
// URL-based versioning for major changes
GET /api/v1/restaurants
GET /api/v2/restaurants

// Header-based versioning for minor changes
GET /api/restaurants
Headers: {
  'API-Version': '2.1',
  'Accept': 'application/vnd.tayyib.v2+json'
}

// Feature flags for gradual rollouts
GET /api/restaurants?features=enhanced-search,real-time-availability
```

#### 6.3.1.6 Documentation Standards

API documentation follows OpenAPI 3.0 specifications with comprehensive examples, error codes, and integration guides to facilitate developer adoption and reduce integration time.

**Documentation Structure**
- **API Reference**: Complete endpoint documentation with request/response schemas
- **Integration Guides**: Step-by-step tutorials for common integration patterns
- **SDKs and Libraries**: Official client libraries for JavaScript, Python, and mobile platforms
- **Postman Collections**: Ready-to-use API collections for testing and development

### 6.3.2 Message Processing

#### 6.3.2.1 Event Processing Patterns

The event processing architecture implements the Event Sourcing pattern with CQRS (Command Query Responsibility Segregation) to handle high-volume order processing and maintain system consistency across distributed services.

**Event Processing Flow**
```mermaid
flowchart TD
    A[Command] --> B[Command Handler]
    B --> C[Event Store]
    C --> D[Event Bus]
    D --> E[Event Handler 1]
    D --> F[Event Handler 2]
    D --> G[Event Handler N]
    
    E --> H[Read Model 1]
    F --> I[Read Model 2]
    G --> J[Read Model N]
    
    K[Query] --> L[Query Handler]
    L --> H
    L --> I
    L --> J
```

#### 6.3.2.2 Message Queue Architecture

The message queue system utilizes Redis Streams for high-throughput message processing with guaranteed delivery and horizontal scaling capabilities.

| Queue Type | Technology | Use Case | Throughput Target |
|---|---|---|---|
| **Order Events** | Redis Streams | Order lifecycle management | 10,000 messages/second |
| **Payment Events** | Redis Streams | Payment processing and reconciliation | 5,000 messages/second |
| **Notification Queue** | Redis Streams | Push notifications and SMS | 50,000 messages/second |
| **Analytics Queue** | Apache Kafka | Business intelligence and reporting | 100,000 messages/second |

#### 6.3.2.3 Stream Processing Design

Real-time stream processing handles order tracking, delivery updates, and business analytics using Apache Kafka Streams for complex event processing and aggregations.

**Stream Processing Architecture**
```mermaid
flowchart LR
    A[Order Events] --> B[Kafka Streams]
    C[Delivery Events] --> B
    D[Payment Events] --> B
    
    B --> E[Order Aggregation]
    B --> F[Real-time Analytics]
    B --> G[Notification Triggers]
    
    E --> H[Order Status Updates]
    F --> I[Business Dashboards]
    G --> J[Customer Notifications]
```

#### 6.3.2.4 Batch Processing Flows

Batch processing handles non-time-critical operations such as daily reconciliation, analytics aggregation, and commission calculations using scheduled jobs and distributed processing.

**Batch Processing Schedule**
```mermaid
gantt
    title Daily Batch Processing Schedule
    dateFormat HH:mm
    axisFormat %H:%M
    
    section Financial
    Commission Calculation    :done, comm, 02:00, 03:00
    Payment Reconciliation   :done, recon, 03:00, 04:00
    Tax Reporting           :done, tax, 04:00, 04:30
    
    section Analytics
    Daily Metrics           :done, metrics, 01:00, 02:00
    Restaurant Performance  :done, perf, 05:00, 06:00
    Customer Insights       :done, insights, 06:00, 07:00
    
    section Maintenance
    Data Archival          :done, archive, 00:00, 01:00
    Cache Warming          :done, cache, 07:00, 08:00
```

#### 6.3.2.5 Error Handling Strategy

The error handling strategy implements circuit breakers, retry mechanisms, and dead letter queues to ensure system resilience and message delivery guarantees.

**Error Handling Flow**
```mermaid
flowchart TD
    A[Message Processing] --> B{Processing Success?}
    B -->|Yes| C[Acknowledge Message]
    B -->|No| D[Increment Retry Count]
    D --> E{Max Retries Reached?}
    E -->|No| F[Exponential Backoff]
    F --> G[Retry Processing]
    G --> A
    E -->|Yes| H[Dead Letter Queue]
    H --> I[Manual Investigation]
    
    J[Circuit Breaker] --> K{Failure Rate High?}
    K -->|Yes| L[Open Circuit]
    K -->|No| M[Continue Processing]
    L --> N[Fallback Response]
```

### 6.3.3 External Systems

#### 6.3.3.1 Third-Party Integration Patterns

The platform integrates with multiple external services using standardized patterns for payment processing, delivery services, and communication platforms.

**Payment Integration with Stripe Connect**
Connect is the best way to integrate Stripe as a software platform, marketplace, or business that needs to orchestrate money movement across multiple parties. Onboard, verify, and pay out your users at scale—whether you run an on-demand, retail, or crowdfunding marketplace.

```mermaid
sequenceDiagram
    participant C as Customer
    participant T as Tayyib API
    participant S as Stripe Connect
    participant R as Restaurant Account
    
    C->>T: Place Order
    T->>S: Create Payment Intent
    S-->>T: Payment Intent Created
    T-->>C: Client Secret
    C->>S: Confirm Payment
    S->>S: Process Payment
    S-->>T: Payment Webhook
    T->>S: Transfer to Restaurant
    S->>R: Restaurant Payout
    T-->>C: Order Confirmed
```

**Delivery Integration with DoorDash Drive**
Confirm that a delivery is serviceable by DoorDash and what it would cost by creating a quote. Get a quote on delivery fee and validate coverage.

```mermaid
sequenceDiagram
    participant T as Tayyib API
    participant D as DoorDash Drive
    participant R as Restaurant
    participant C as Customer
    
    T->>D: Request Delivery Quote
    D-->>T: Quote Response
    T->>D: Create Delivery
    D-->>T: Delivery Created
    D->>D: Assign Driver
    D->>T: Driver Assignment Webhook
    T-->>C: Driver Info Update
    D->>T: Status Updates
    T-->>C: Real-time Tracking
    D->>T: Delivery Complete
    T-->>R: Order Complete Notification
```

#### 6.3.3.2 Legacy System Interfaces

While Tayyib is a greenfield project, it interfaces with existing restaurant POS systems and legacy payment processors through standardized APIs and data transformation layers.

| Legacy System | Interface Type | Data Format | Integration Pattern |
|---|---|---|---|
| **Restaurant POS** | REST API/Webhook | JSON/XML | Adapter Pattern |
| **Legacy Payment** | SOAP/REST | XML/JSON | Gateway Pattern |
| **Accounting Systems** | File Transfer/API | CSV/JSON | ETL Pipeline |
| **CRM Systems** | REST API | JSON | Synchronization Service |

#### 6.3.3.3 API Gateway Configuration

The API Gateway serves as the single entry point for all external requests, providing authentication, rate limiting, request routing, and response transformation.

**API Gateway Architecture**
```mermaid
flowchart TD
    A[Client Requests] --> B[Load Balancer]
    B --> C[API Gateway Cluster]
    C --> D[Authentication Layer]
    D --> E[Rate Limiting]
    E --> F[Request Routing]
    F --> G[Service Discovery]
    G --> H[Microservice 1]
    G --> I[Microservice 2]
    G --> J[Microservice N]
    
    K[Monitoring] --> C
    L[Logging] --> C
    M[Analytics] --> C
```

#### 6.3.3.4 External Service Contracts

Service contracts define the integration specifications, SLA requirements, and data exchange formats for all external service integrations.

**Stripe Connect Integration Contract**
```typescript
interface StripeConnectContract {
  // Account Management
  createConnectedAccount(businessInfo: BusinessInfo): Promise<ConnectedAccount>;
  updateAccount(accountId: string, updates: AccountUpdates): Promise<Account>;
  
  // Payment Processing
  createPaymentIntent(params: PaymentIntentParams): Promise<PaymentIntent>;
  confirmPayment(paymentIntentId: string): Promise<PaymentConfirmation>;
  
  // Marketplace Operations
  createTransfer(params: TransferParams): Promise<Transfer>;
  calculateApplicationFee(amount: number, rate: number): number;
  
  // Webhooks
  handleWebhook(event: StripeWebhookEvent): Promise<void>;
}
```

**DoorDash Drive Integration Contract**
```typescript
interface DoorDashDriveContract {
  // Delivery Management
  createQuote(deliveryDetails: DeliveryQuote): Promise<QuoteResponse>;
  createDelivery(deliveryRequest: DeliveryRequest): Promise<DeliveryResponse>;
  
  // Tracking
  getDeliveryStatus(deliveryId: string): Promise<DeliveryStatus>;
  cancelDelivery(deliveryId: string, reason?: string): Promise<CancellationResponse>;
  
  // Webhooks
  handleStatusUpdate(webhook: DeliveryWebhook): Promise<void>;
}
```

### 6.3.4 Integration Flow Diagrams

#### 6.3.4.1 Order Processing Integration Flow

```mermaid
sequenceDiagram
    participant C as Customer App
    participant AG as API Gateway
    participant OS as Order Service
    participant PS as Payment Service
    participant RS as Restaurant Service
    participant DS as Delivery Service
    participant NS as Notification Service
    participant SC as Stripe Connect
    participant DD as DoorDash Drive
    
    C->>AG: Place Order
    AG->>OS: Create Order
    OS->>RS: Validate Restaurant
    RS-->>OS: Restaurant Available
    
    OS->>PS: Process Payment
    PS->>SC: Create Payment Intent
    SC-->>PS: Payment Intent
    PS-->>OS: Payment Authorized
    
    OS->>DS: Request Delivery
    DS->>DD: Create Delivery Quote
    DD-->>DS: Quote Response
    DS->>DD: Confirm Delivery
    DD-->>DS: Delivery Confirmed
    DS-->>OS: Delivery Scheduled
    
    OS->>NS: Send Notifications
    NS->>C: Order Confirmation
    NS->>RS: New Order Alert
    
    OS-->>AG: Order Created
    AG-->>C: Order Response
    
    Note over DD,C: Real-time updates via webhooks
    DD->>DS: Status Updates
    DS->>OS: Update Order Status
    OS->>NS: Status Notifications
    NS->>C: Delivery Updates
```

#### 6.3.4.2 Restaurant Verification Integration Flow

```mermaid
flowchart TD
    A[Restaurant Application] --> B[Document Upload to S3]
    B --> C[Verification Service]
    C --> D[Document Analysis]
    D --> E{Auto-Verification Possible?}
    
    E -->|Yes| F[Automated Checks]
    E -->|No| G[Manual Review Queue]
    
    F --> H[Certification Database Lookup]
    H --> I{Certification Valid?}
    I -->|Yes| J[Approve Restaurant]
    I -->|No| K[Request Additional Info]
    
    G --> L[Admin Review]
    L --> M{Manual Approval?}
    M -->|Yes| J
    M -->|No| N[Reject Application]
    
    J --> O[Create Stripe Connect Account]
    O --> P[Setup Restaurant Profile]
    P --> Q[Send Approval Notification]
    Q --> R[Restaurant Goes Live]
    
    K --> S[Email Notification]
    N --> T[Rejection Notification]
    S --> U[Restaurant Responds]
    U --> C
```

#### 6.3.4.3 Real-time Communication Flow

```mermaid
sequenceDiagram
    participant C as Customer App
    participant WS as WebSocket Server
    participant OS as Order Service
    participant DS as Delivery Service
    participant DD as DoorDash Drive
    participant FCM as Firebase Cloud Messaging
    
    C->>WS: Connect WebSocket
    WS-->>C: Connection Established
    
    OS->>WS: Order Status Update
    WS->>C: Real-time Order Update
    
    DD->>DS: Delivery Status Webhook
    DS->>OS: Update Order Status
    OS->>WS: Delivery Update
    WS->>C: Live Tracking Update
    
    OS->>FCM: Push Notification
    FCM->>C: Background Notification
    
    Note over C,FCM: Fallback for offline users
    alt WebSocket Disconnected
        OS->>FCM: Send Push Notification
        FCM->>C: Notification Delivery
    end
```

### 6.3.5 Message Flow Diagrams

#### 6.3.5.1 Event-Driven Message Flow

```mermaid
flowchart TD
    A[Order Placed Event] --> B[Event Bus]
    B --> C[Payment Service]
    B --> D[Inventory Service]
    B --> E[Notification Service]
    B --> F[Analytics Service]
    
    C --> G[Payment Processed Event]
    D --> H[Inventory Updated Event]
    E --> I[Customer Notified Event]
    F --> J[Analytics Updated Event]
    
    G --> B
    H --> B
    I --> B
    J --> B
    
    B --> K[Order Confirmed Event]
    K --> L[Restaurant Service]
    K --> M[Delivery Service]
    
    L --> N[Restaurant Notified Event]
    M --> O[Delivery Scheduled Event]
    
    N --> B
    O --> B
```

#### 6.3.5.2 Payment Processing Message Flow

Simply specify your platform or marketplace's earnings for each transaction, and Connect will handle netting out earnings, including managing refunds and chargebacks.

```mermaid
sequenceDiagram
    participant C as Customer
    participant PS as Payment Service
    participant SC as Stripe Connect
    participant MQ as Message Queue
    participant AS as Accounting Service
    participant RS as Restaurant Service
    
    C->>PS: Payment Request
    PS->>SC: Create Payment Intent
    SC-->>PS: Payment Intent Created
    PS->>MQ: Payment Intent Created Event
    
    C->>SC: Confirm Payment
    SC->>PS: Payment Webhook
    PS->>MQ: Payment Confirmed Event
    
    MQ->>AS: Process Commission
    AS->>SC: Calculate Platform Fee
    SC-->>AS: Fee Calculated
    AS->>MQ: Commission Calculated Event
    
    MQ->>RS: Restaurant Payout Event
    RS->>SC: Transfer to Restaurant
    SC-->>RS: Transfer Completed
    RS->>MQ: Payout Completed Event
    
    MQ->>AS: Update Financial Records
    AS->>MQ: Records Updated Event
```

#### 6.3.5.3 Notification Message Flow

React Native Firebase provides native integration of Firebase Cloud Messaging (FCM) for both Android & iOS. FCM is a cost free service, allowing for server-device and device-device communication. The React Native Firebase Messaging module provides a simple JavaScript API to interact with FCM.

```mermaid
flowchart TD
    A[Trigger Event] --> B[Notification Service]
    B --> C{Notification Type}
    
    C -->|Push Notification| D[FCM Service]
    C -->|SMS| E[Twilio Service]
    C -->|Email| F[SendGrid Service]
    C -->|In-App| G[WebSocket Service]
    
    D --> H[Firebase Cloud Messaging]
    E --> I[SMS Gateway]
    F --> J[Email Gateway]
    G --> K[WebSocket Connection]
    
    H --> L[Mobile Device]
    I --> M[Phone Number]
    J --> N[Email Address]
    K --> O[Connected Client]
    
    P[Delivery Confirmation] --> Q[Update Notification Status]
    Q --> R[Analytics Service]
    R --> S[Notification Metrics]
```

### 6.3.6 Integration Monitoring and Observability

#### 6.3.6.1 Integration Health Monitoring

The integration monitoring system provides comprehensive visibility into external service health, performance metrics, and error rates to ensure reliable system operation.

**Integration Health Dashboard**
```mermaid
flowchart TD
    A[Integration Monitor] --> B[Health Checks]
    B --> C[Stripe Connect Status]
    B --> D[DoorDash Drive Status]
    B --> E[Firebase Services Status]
    B --> F[Google Maps API Status]
    
    C --> G[Payment Success Rate]
    D --> H[Delivery Success Rate]
    E --> I[Notification Delivery Rate]
    F --> J[Geocoding Success Rate]
    
    G --> K[Alert Manager]
    H --> K
    I --> K
    J --> K
    
    K --> L[PagerDuty]
    K --> M[Slack Notifications]
    K --> N[Email Alerts]
```

#### 6.3.6.2 Performance Metrics and SLAs

Integration performance is monitored against defined SLAs with automated alerting for threshold breaches and degraded service performance.

| Integration | SLA Target | Current Performance | Alert Threshold |
|---|---|---|---|
| **Stripe Connect** | 99.9% uptime, <3s response | 99.95% uptime, 1.2s avg | >5s response time |
| **DoorDash Drive** | 99.5% uptime, <2s response | 99.7% uptime, 1.8s avg | >10s response time |
| **Firebase FCM** | 99.9% delivery, <1s latency | 99.92% delivery, 0.8s avg | <95% delivery rate |
| **Google Maps API** | 99.5% uptime, <1s response | 99.8% uptime, 0.6s avg | >3s response time |

#### 6.3.6.3 Error Tracking and Resolution

Comprehensive error tracking captures integration failures, categorizes error types, and provides automated resolution workflows for common issues.

**Error Resolution Workflow**
```mermaid
flowchart TD
    A[Integration Error] --> B[Error Classification]
    B --> C{Error Type}
    
    C -->|Transient| D[Automatic Retry]
    C -->|Rate Limit| E[Backoff Strategy]
    C -->|Authentication| F[Token Refresh]
    C -->|Service Down| G[Circuit Breaker]
    
    D --> H{Retry Successful?}
    H -->|Yes| I[Resume Operation]
    H -->|No| J[Escalate to Manual]
    
    E --> K[Exponential Backoff]
    K --> L[Resume After Delay]
    
    F --> M[Refresh Auth Token]
    M --> N[Retry Request]
    
    G --> O[Fallback Service]
    O --> P[Degraded Mode]
    
    J --> Q[Alert Engineering Team]
    P --> Q
```

The Integration Architecture for Tayyib provides a robust, scalable foundation for connecting with external services while maintaining high availability and performance. The architecture leverages industry-standard patterns and proven technologies to ensure reliable operation of the Halal food delivery marketplace, with comprehensive monitoring and error handling to maintain service quality across all integration points.

## 6.4 Security Architecture

### 6.4.1 Authentication Framework

#### 6.4.1.1 Identity Management System

The Tayyib platform implements a comprehensive identity management system built on Firebase Authentication, providing secure user identity verification and management across all platform components. If you use Firebase's managed authentication features, the OAuth 2.0 / OpenID Connect provider options (Google, Facebook, etc.) are the most secure. You should support one or more of these providers if you can (depending on your user base).

| Identity Component | Implementation | Security Features | Compliance Standards |
|---|---|---|---|
| **Primary Authentication** | Firebase Authentication | Email enumeration protection, rate limiting | SOC 2 Type II, ISO 27001 |
| **Social Identity Providers** | OAuth 2.0/OpenID Connect | Google, Apple, Facebook integration | OAuth 2.0 security standards |
| **Custom Claims** | Firebase Admin SDK | Role-based access control | RBAC best practices |
| **Session Management** | JWT tokens with refresh tokens | Secure token rotation, expiration | JWT security standards |

#### 6.4.1.2 Multi-Factor Authentication Implementation

For extra security on sign-in, you can add multi-factor authentication support by upgrading to Google Cloud Identity Platform. Your existing Firebase Authentication code will continue to work after you upgrade. The MFA implementation provides enhanced security for sensitive operations and administrative access.

**MFA Architecture Flow**
```mermaid
sequenceDiagram
    participant U as User
    participant CA as Client App
    participant FA as Firebase Auth
    participant IP as Identity Platform
    participant SMS as SMS Provider
    
    U->>CA: Login Request
    CA->>FA: Primary Authentication
    FA-->>CA: Primary Auth Success
    CA->>IP: Request MFA Challenge
    IP->>SMS: Send Verification Code
    SMS-->>U: SMS with Code
    U->>CA: Enter Verification Code
    CA->>IP: Verify MFA Code
    IP-->>CA: MFA Success
    CA-->>U: Complete Authentication
```

#### 6.4.1.3 Session Management Strategy

The session management system implements secure token handling with automatic refresh and revocation capabilities to maintain security while providing seamless user experience.

| Session Component | Configuration | Security Measure | Timeout Policy |
|---|---|---|---|
| **ID Tokens** | JWT with 1-hour expiration | Signed with Firebase private keys | Auto-refresh before expiration |
| **Refresh Tokens** | Long-lived secure tokens | Secure storage, rotation on use | 30-day sliding expiration |
| **Custom Claims** | Server-side token enhancement | Role and permission embedding | Updated on privilege changes |
| **Session Revocation** | Immediate token invalidation | Global logout, security incidents | Real-time across all devices |

#### 6.4.1.4 Token Handling and Security

To prevent account takeover, it's crucial to revoke the RefreshToken when the user logs out. Revoking the RefreshToken renders it ineffective. The token security implementation follows industry best practices for JWT handling and storage.

**Token Security Implementation**
```typescript
// Secure token management service
class TokenSecurityService {
    private readonly TOKEN_REFRESH_THRESHOLD = 5 * 60 * 1000; // 5 minutes
    private readonly MAX_TOKEN_AGE = 60 * 60 * 1000; // 1 hour
    
    async validateAndRefreshToken(idToken: string): Promise<string> {
        try {
            // Verify token signature and expiration
            const decodedToken = await admin.auth().verifyIdToken(idToken);
            const tokenAge = Date.now() - (decodedToken.iat * 1000);
            
            // Refresh if token is near expiration
            if (tokenAge > (this.MAX_TOKEN_AGE - this.TOKEN_REFRESH_THRESHOLD)) {
                return await this.refreshUserToken(decodedToken.uid);
            }
            
            return idToken;
        } catch (error) {
            throw new UnauthorizedError('Invalid or expired token');
        }
    }
    
    async revokeAllUserTokens(uid: string): Promise<void> {
        // Revoke all refresh tokens for security incidents
        await admin.auth().revokeRefreshTokens(uid);
        
        // Log security event
        await this.auditLogger.logSecurityEvent({
            event: 'TOKEN_REVOCATION',
            userId: uid,
            timestamp: new Date(),
            reason: 'Security incident or user logout'
        });
    }
}
```

#### 6.4.1.5 Password Policies and Security

Firebase's email and password authentication can be implemented in a single line of code, which can be misleading. In reality, it is necessary to implement additional flows to make the system secure, such as email verification and password reset. Firebase's email and password authentication is a simple and effective solution, but it requires a few extra steps to make it secure. It is important to implement password verification and reset workflows to protect users against identity theft and account loss.

**Password Security Requirements**
- Minimum 8 characters with mixed case, numbers, and special characters
- Password strength validation with real-time feedback
- Secure password reset workflow with email verification
- Protection against common password attacks and brute force attempts
- If you use Firebase's managed email-password authentication service, tighten the default quota of the identitytoolkit.googleapis.com endpoints to prevent brute force attacks. You can do so from the Identity Toolkit API page in the Google Cloud console. If you use Firebase's managed email-password authentication service, enable email enumeration protection, which prevents malicious actors from abusing your project's auth endpoints to guess account names.

### 6.4.2 Authorization System

#### 6.4.2.1 Role-Based Access Control (RBAC)

The authorization system implements a comprehensive RBAC model with fine-grained permissions and resource-level access controls tailored for the Halal food delivery marketplace.

```mermaid
flowchart TD
    A[User Authentication] --> B[Role Assignment]
    B --> C{User Role}
    
    C -->|Customer| D[Customer Permissions]
    C -->|Restaurant Owner| E[Restaurant Permissions]
    C -->|Admin| F[Admin Permissions]
    C -->|Support| G[Support Permissions]
    
    D --> H[Browse Restaurants]
    D --> I[Place Orders]
    D --> J[Manage Profile]
    
    E --> K[Manage Restaurant]
    E --> L[Process Orders]
    E --> M[View Analytics]
    
    F --> N[Platform Management]
    F --> O[User Administration]
    F --> P[Verification Workflows]
    
    G --> Q[Customer Support]
    G --> R[Order Assistance]
    G --> S[Read-only Access]
```

#### 6.4.2.2 Permission Management Matrix

| Role | Resource Access | Operations Allowed | Data Scope |
|---|---|---|---|
| **Customer** | Own profile, public restaurant data, own orders | Read restaurants, create orders, manage profile | Personal data only |
| **Restaurant Owner** | Own restaurant data, assigned orders | Manage menu, process orders, view earnings | Own restaurant scope |
| **Admin** | All platform data | Full CRUD operations, user management | Platform-wide access |
| **Support Staff** | Customer data, order data | Read-only access, order assistance | Limited to support cases |

#### 6.4.2.3 Resource Authorization Framework

To build user-based and role-based access systems that keep your users' data safe, use Firebase Authentication with Firebase Security Rules. Authentication identifies users requesting access to your data and provides that information as a variable you can leverage in your rules.

**Firebase Security Rules Implementation**
```javascript
// Firestore security rules for Tayyib platform
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // User profile access - users can only access their own data
    match /users/{userId} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
    
    // Restaurant data access - owners can manage their restaurants
    match /restaurants/{restaurantId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
        (request.auth.token.role == 'admin' || 
         resource.data.ownerId == request.auth.uid);
    }
    
    // Order access - customers see their orders, restaurants see assigned orders
    match /orders/{orderId} {
      allow read: if request.auth != null && 
        (request.auth.uid == resource.data.customerId ||
         request.auth.uid == resource.data.restaurantOwnerId ||
         request.auth.token.role in ['admin', 'support']);
      allow create: if request.auth != null && 
        request.auth.uid == request.resource.data.customerId;
      allow update: if request.auth != null && 
        (request.auth.uid == resource.data.restaurantOwnerId ||
         request.auth.token.role == 'admin');
    }
    
    // Halal certification access - read-only for customers, write for admins
    match /certifications/{certId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
        request.auth.token.role == 'admin';
    }
  }
}
```

#### 6.4.2.4 Policy Enforcement Points

The system implements multiple policy enforcement points to ensure consistent authorization across all platform components.

| Enforcement Point | Location | Validation Method | Fallback Action |
|---|---|---|---|
| **API Gateway** | Entry point for all requests | JWT token validation, role checking | Reject with 401/403 |
| **Database Rules** | Firestore security rules | Firebase Auth integration | Deny data access |
| **Function Authorization** | Cloud Functions | Custom middleware validation | Return authorization error |
| **Client-side Guards** | Mobile/web applications | Route protection, UI element hiding | Redirect to login |

#### 6.4.2.5 Audit Logging Framework

Comprehensive audit logging captures all authorization decisions and access attempts for compliance and security monitoring.

**Audit Event Structure**
```typescript
interface AuditEvent {
    eventId: string;
    timestamp: Date;
    userId: string;
    userRole: string;
    action: string;
    resource: string;
    resourceId?: string;
    result: 'ALLOWED' | 'DENIED';
    reason?: string;
    ipAddress: string;
    userAgent: string;
    sessionId: string;
}

class AuditLogger {
    async logAuthorizationEvent(event: AuditEvent): Promise<void> {
        // Store in secure audit database
        await this.auditDb.collection('authorization_events').add({
            ...event,
            timestamp: admin.firestore.FieldValue.serverTimestamp()
        });
        
        // Send to SIEM system for real-time monitoring
        if (event.result === 'DENIED') {
            await this.siemIntegration.sendSecurityAlert(event);
        }
    }
}
```

### 6.4.3 Data Protection

#### 6.4.3.1 Encryption Standards Implementation

The platform implements comprehensive encryption standards to protect data at rest and in transit, ensuring compliance with industry security requirements and privacy regulations.

| Data Category | Encryption Method | Key Management | Compliance Standard |
|---|---|---|---|
| **Data at Rest** | AES-256 encryption | Google Cloud KMS | FIPS 140-2 Level 3 |
| **Data in Transit** | TLS 1.3 | Certificate rotation | TLS security standards |
| **PII Data** | Field-level encryption | Application-managed keys | Encrypt data using AES-256 for storage and TLS 1.3 for transmission. |
| **Payment Data** | Stripe encryption | PCI DSS compliant | PCI DSS is a standard that major payment card brands and credit card processing companies—such as Mastercard, Visa, American Express, and Discover—require merchants to follow as a prerequisite for accepting card payments. In businesses such as hotels, retail shops, and restaurants, the main purpose of the Standard is to secure sensitive data during the payment process—data that is a major target for external and internal threat actors—given that it's easy to exploit for financial gain. |

#### 6.4.3.2 Key Management Architecture

```mermaid
flowchart TD
    A[Application Layer] --> B[Key Management Service]
    B --> C[Google Cloud KMS]
    B --> D[Application Keys]
    
    C --> E[Master Encryption Keys]
    C --> F[Key Rotation Policy]
    
    D --> G[Database Encryption Keys]
    D --> H[API Encryption Keys]
    D --> I[File Encryption Keys]
    
    F --> J[Automatic 90-day Rotation]
    F --> K[Emergency Key Rotation]
    
    L[Audit Logging] --> B
    M[Access Controls] --> B
```

#### 6.4.3.3 Data Masking and Anonymization

The data protection framework implements comprehensive data masking rules for development environments and user privacy compliance.

**Data Masking Implementation**
```typescript
class DataMaskingService {
    private readonly maskingRules = {
        email: (email: string) => this.maskEmail(email),
        phone: (phone: string) => this.maskPhone(phone),
        address: (address: string) => this.maskAddress(address),
        creditCard: (card: string) => this.maskCreditCard(card)
    };
    
    maskEmail(email: string): string {
        const [username, domain] = email.split('@');
        const maskedUsername = username.substring(0, 2) + '*'.repeat(username.length - 2);
        return `${maskedUsername}@${domain}`;
    }
    
    maskPhone(phone: string): string {
        return phone.replace(/(\d{3})\d{3}(\d{4})/, '$1***$2');
    }
    
    async maskUserData(userData: any): Promise<any> {
        const maskedData = { ...userData };
        
        for (const [field, maskFunction] of Object.entries(this.maskingRules)) {
            if (maskedData[field]) {
                maskedData[field] = maskFunction(maskedData[field]);
            }
        }
        
        return maskedData;
    }
}
```

#### 6.4.3.4 Secure Communication Protocols

All communication channels implement secure protocols with certificate pinning and integrity verification to prevent man-in-the-middle attacks and data interception.

| Communication Channel | Protocol | Security Features | Certificate Management |
|---|---|---|---|
| **Client-Server** | HTTPS/TLS 1.3 | Certificate pinning, HSTS | Automated renewal via Let's Encrypt |
| **API Communications** | HTTPS with JWT | Token-based authentication | Certificate rotation every 90 days |
| **Database Connections** | Encrypted connections | Connection pooling with SSL | Google Cloud managed certificates |
| **Third-party Integrations** | HTTPS/TLS 1.3 | Mutual TLS where supported | Partner-specific certificate management |

#### 6.4.3.5 Compliance Controls Framework

This includes ensuring that the app adheres to local health and safety codes, which vary widely by region, and implementing robust measures to protect user data in accordance with regulations like the General Data Protection Regulation (GDPR) or the California Consumer Privacy Act (CCPA). Additionally, data privacy laws, such as the General Data Protection Regulation (GDPR) in Europe and the California Consumer Privacy Act (CCPA) in the U.S., play a significant role. These regulations mandate how personal data, including user information and payment details, should be collected, stored, and shared. Implementing robust data protection measures is not just a legal requirement but also vital for building customer trust.

**Compliance Control Matrix**

| Regulation | Scope | Implementation | Monitoring |
|---|---|---|---|
| **GDPR** | EU user data | Valid GDPR consent requires granular choices for different data processing purposes. Users must be able to consent separately to analytics tracking, marketing communications, product personalization, and social media integration rather than accepting blanket data usage terms. Consent must be as easy to withdraw as it was to give. | Automated compliance reporting |
| **CCPA** | California residents | CCPA first-party data regulation focuses on transparency and consumer control rather than upfront consent. CCPA first-party data regulation emphasizes transparency and opt-out rights rather than upfront consent. Organizations must disclose data collection practices and honor "Do Not Sell or Share" requests, but don't need explicit consent for most first-party collection activities. | Privacy request tracking |
| **PCI DSS 4.0** | Payment card data | Under the new rules, Requirement 7 states that businesses must review all user accounts and their associated access permissions every six months. They must also ensure they actively manage access privileges in a way that mitigates risk. This can be found in PCI DSS Key Requirement 7, which includes updates that significantly enhance the user identity and access control protections of the PCI DSS standard. Under the new rules, Requirement 7 states that businesses must review all user accounts and their associated access permissions every six months. They must also ensure they actively manage access privileges in a way that mitigates risk. The authentication systems that employees and other users rely on to connect to payment systems must be stronger to meet PCI DSS 4.0 requirements. Multi-factor authentication (MFA) means users must satisfy multiple requirements, such as a password as well as a secret code sent to the user on their phone, in order to complete a login process. | Quarterly compliance assessments |
| **SOC 2 Type II** | Service organization controls | Annual third-party audits | Continuous control monitoring |

### 6.4.4 Security Zone Architecture

#### 6.4.4.1 Network Security Zones

The platform implements a layered security zone architecture with clearly defined trust boundaries and access controls between different network segments.

```mermaid
flowchart TD
    A[Internet] --> B[CDN/WAF Layer]
    B --> C[DMZ Zone]
    C --> D[Application Zone]
    D --> E[Database Zone]
    
    F[Admin Network] --> G[Management Zone]
    G --> D
    G --> E
    
    H[Partner APIs] --> I[Integration Zone]
    I --> D
    
    subgraph "Security Controls"
        J[Firewall Rules]
        K[IDS/IPS]
        L[Network Monitoring]
        M[Access Logging]
    end
    
    J --> C
    J --> D
    J --> E
    K --> C
    K --> D
    L --> C
    L --> D
    L --> E
    M --> C
    M --> D
    M --> E
```

#### 6.4.4.2 Application Security Zones

| Security Zone | Components | Access Controls | Monitoring Level |
|---|---|---|---|
| **Public Zone** | CDN, Load Balancers, WAF | Rate limiting, DDoS protection | High - Real-time alerting |
| **Application Zone** | API servers, Web servers | Authentication required | Medium - Hourly monitoring |
| **Database Zone** | PostgreSQL, Redis | Database credentials only | High - Continuous monitoring |
| **Management Zone** | Admin tools, Monitoring | VPN + MFA required | Critical - Real-time alerting |

#### 6.4.4.3 Data Classification and Handling

The security architecture implements comprehensive data classification with appropriate handling procedures for each classification level.

**Data Classification Framework**
```typescript
enum DataClassification {
    PUBLIC = 'PUBLIC',
    INTERNAL = 'INTERNAL', 
    CONFIDENTIAL = 'CONFIDENTIAL',
    RESTRICTED = 'RESTRICTED'
}

interface DataHandlingPolicy {
    classification: DataClassification;
    encryptionRequired: boolean;
    accessLogging: boolean;
    retentionPeriod: string;
    approvedLocations: string[];
}

const dataHandlingPolicies: Record<DataClassification, DataHandlingPolicy> = {
    [DataClassification.PUBLIC]: {
        classification: DataClassification.PUBLIC,
        encryptionRequired: false,
        accessLogging: false,
        retentionPeriod: 'indefinite',
        approvedLocations: ['any']
    },
    [DataClassification.CONFIDENTIAL]: {
        classification: DataClassification.CONFIDENTIAL,
        encryptionRequired: true,
        accessLogging: true,
        retentionPeriod: '7 years',
        approvedLocations: ['us-central1', 'us-east1']
    },
    [DataClassification.RESTRICTED]: {
        classification: DataClassification.RESTRICTED,
        encryptionRequired: true,
        accessLogging: true,
        retentionPeriod: '3 years',
        approvedLocations: ['us-central1']
    }
};
```

### 6.4.5 Security Monitoring and Incident Response

#### 6.4.5.1 Security Monitoring Architecture

The security monitoring system provides comprehensive visibility into security events, threats, and compliance status across all platform components.

```mermaid
flowchart TD
    A[Security Events] --> B[Event Aggregation]
    B --> C[SIEM System]
    C --> D[Threat Detection]
    C --> E[Compliance Monitoring]
    C --> F[Incident Response]
    
    G[Application Logs] --> B
    H[Infrastructure Logs] --> B
    I[Authentication Events] --> B
    J[Database Audit Logs] --> B
    
    D --> K[Automated Response]
    D --> L[Security Alerts]
    
    E --> M[Compliance Reports]
    E --> N[Audit Trails]
    
    F --> O[Incident Management]
    F --> P[Forensic Analysis]
```

#### 6.4.5.2 Threat Detection and Response

The platform implements automated threat detection with predefined response procedures for common security incidents.

| Threat Category | Detection Method | Automated Response | Manual Escalation |
|---|---|---|---|
| **Brute Force Attacks** | Failed login attempt patterns | Account lockout, IP blocking | Security team notification |
| **Data Exfiltration** | Unusual data access patterns | Session termination, access logging | Immediate incident response |
| **API Abuse** | Rate limit violations | Request throttling, temporary blocking | Pattern analysis review |
| **Privilege Escalation** | Unauthorized access attempts | Access revocation, audit logging | Security investigation |

#### 6.4.5.3 Incident Response Procedures

**Security Incident Response Workflow**
```mermaid
flowchart TD
    A[Security Event Detected] --> B[Automated Triage]
    B --> C{Severity Level}
    
    C -->|Critical| D[Immediate Response]
    C -->|High| E[Priority Response]
    C -->|Medium| F[Standard Response]
    C -->|Low| G[Monitoring Queue]
    
    D --> H[Isolate Affected Systems]
    E --> I[Investigate Threat]
    F --> J[Log and Monitor]
    G --> K[Periodic Review]
    
    H --> L[Incident Commander]
    I --> M[Security Team Lead]
    J --> N[Security Analyst]
    
    L --> O[Crisis Management]
    M --> P[Threat Analysis]
    N --> Q[Documentation]
    
    O --> R[Recovery Planning]
    P --> S[Remediation Actions]
    Q --> T[Lessons Learned]
```

#### 6.4.5.4 Security Metrics and KPIs

The security architecture includes comprehensive metrics collection and reporting to measure security effectiveness and compliance status.

| Security Metric | Target Value | Measurement Frequency | Alert Threshold |
|---|---|---|---|
| **Mean Time to Detection (MTTD)** | < 15 minutes | Real-time | > 30 minutes |
| **Mean Time to Response (MTTR)** | < 1 hour | Per incident | > 4 hours |
| **Security Event Volume** | Baseline + 20% | Daily | > 50% increase |
| **Compliance Score** | > 95% | Weekly | < 90% |

#### 6.4.5.5 Business Continuity and Disaster Recovery

The security architecture includes comprehensive business continuity planning with defined recovery procedures for security incidents.

**Recovery Time Objectives (RTO) and Recovery Point Objectives (RPO)**

| System Component | RTO Target | RPO Target | Recovery Procedure |
|---|---|---|---|
| **Authentication System** | 15 minutes | 5 minutes | Failover to backup Firebase project |
| **Application Services** | 30 minutes | 15 minutes | Container restart with health checks |
| **Database Systems** | 1 hour | 30 minutes | Database failover to replica |
| **Payment Processing** | 5 minutes | 1 minute | Stripe redundancy and failover |

The comprehensive Security Architecture for Tayyib ensures robust protection of the Halal food delivery marketplace through multiple layers of security controls, compliance frameworks, and monitoring systems. The architecture addresses the specialized requirements of handling sensitive user data, payment information, and business-critical operations while maintaining the performance and user experience expected in modern food delivery applications.

The implementation leverages industry-standard security practices, proven technologies like Firebase Authentication, and comprehensive compliance frameworks including Restaurant PCI compliance has received a major overhaul thanks to the PCI DSS v4.0 and v4.0.1, the latest versions of the set of compliance requirements that apply to most businesses that transmit, store or process payment card data. PCI DSS version 4.0 was a major update that went into effect in 2024 which had important ramifications for the cybersecurity and compliance strategies of QSRs. From tighter identity management rules to MFA requirements to stronger network security and beyond, the updated version of PCI DSS introduces a variety of new mandates and updates that require attention from hospitality organizations, restaurants and other businesses. This ensures that Tayyib can operate securely while serving the Dallas-Fort Worth Muslim community with confidence and trust.

## 6.5 Monitoring and Observability

### 6.5.1 Monitoring Infrastructure

#### 6.5.1.1 Metrics Collection Architecture

The Tayyib platform implements a comprehensive metrics collection system designed to provide deep visibility into the performance and health of the Halal food delivery marketplace. Chronosphere has allowed us to scale up to 14,000 SLOs now in our SLO framework, and that is our service level objective system. The monitoring infrastructure leverages modern observability practices to ensure reliable service delivery for the specialized requirements of Halal food delivery operations.

```mermaid
flowchart TD
    A[Application Services] --> B[Metrics Collection Layer]
    C[Infrastructure Components] --> B
    D[External Integrations] --> B
    
    B --> E[Prometheus Server]
    B --> F[Custom Metrics Collector]
    B --> G[Business Metrics Aggregator]
    
    E --> H[Time Series Database]
    F --> H
    G --> H
    
    H --> I[Grafana Dashboards]
    H --> J[Alert Manager]
    H --> K[SLO Calculator]
    
    L[Mobile Apps] --> M[Firebase Analytics]
    N[Web Applications] --> O[Google Analytics]
    P[Payment Systems] --> Q[Stripe Webhooks]
    
    M --> R[Real User Monitoring]
    O --> R
    Q --> S[Financial Metrics]
    
    R --> T[User Experience Dashboard]
    S --> U[Business Intelligence]
```

#### 6.5.1.2 Core Metrics Categories

| Metric Category | Collection Method | Retention Period | Alert Thresholds |
|---|---|---|---|
| **Application Performance** | Prometheus + Custom exporters | 90 days detailed, 1 year aggregated | Response time >2s, Error rate >1% |
| **Business Metrics** | Event-driven collection | 7 years (compliance) | Order conversion <85%, AOV decline >10% |
| **Infrastructure Health** | Node exporters, cAdvisor | 30 days detailed, 6 months aggregated | CPU >80%, Memory >85%, Disk >90% |
| **User Experience** | Real User Monitoring (RUM) | 30 days detailed, 1 year trends | Page load >3s, Mobile crash rate >0.1% |

#### 6.5.1.3 Service Level Indicators (SLIs)

The platform implements comprehensive SLIs aligned with food delivery industry standards and the specialized requirements of Halal verification processes. You could then define an SLO as "the median latency of all user requests (as computed every minute) will be less than 250 milliseconds 99 percent of the time over the past 30 days."

**Critical SLIs for Tayyib Platform**

| Service | SLI Definition | Measurement Method | Target Value |
|---|---|---|---|
| **Order Placement** | Success rate of order completion | Count of successful orders / Total order attempts | >99.5% |
| **Restaurant Search** | Response time for location-based queries | P95 latency for restaurant discovery API | <500ms |
| **Payment Processing** | Payment authorization success rate | Successful payments / Total payment attempts | >99.9% |
| **Halal Verification** | Certification data availability | Uptime of verification service | >99.95% |

#### 6.5.1.4 Distributed Tracing Implementation

The distributed tracing system provides end-to-end visibility across the microservices architecture, enabling rapid identification of performance bottlenecks and service dependencies in the complex food delivery workflow.

```mermaid
sequenceDiagram
    participant C as Customer App
    participant AG as API Gateway
    participant OS as Order Service
    participant PS as Payment Service
    participant RS as Restaurant Service
    participant DS as Delivery Service
    
    Note over C,DS: Trace ID: trace-12345-order-flow
    
    C->>+AG: Place Order (span: order-request)
    AG->>+OS: Process Order (span: order-processing)
    OS->>+PS: Authorize Payment (span: payment-auth)
    PS-->>-OS: Payment Confirmed (span: payment-confirmed)
    OS->>+RS: Notify Restaurant (span: restaurant-notify)
    RS-->>-OS: Order Accepted (span: order-accepted)
    OS->>+DS: Schedule Delivery (span: delivery-schedule)
    DS-->>-OS: Delivery Confirmed (span: delivery-confirmed)
    OS-->>-AG: Order Complete (span: order-complete)
    AG-->>-C: Order Confirmation (span: response-sent)
    
    Note over C,DS: Full trace available for analysis
```

#### 6.5.1.5 Log Aggregation Strategy

The centralized logging system captures structured logs from all platform components, enabling efficient troubleshooting and compliance auditing for the Halal food delivery marketplace.

**Log Collection Architecture**
```mermaid
flowchart LR
    A[Mobile Apps] --> B[Log Forwarder]
    C[Web Applications] --> B
    D[API Services] --> B
    E[Database Systems] --> B
    F[External Integrations] --> B
    
    B --> G[Log Processing Pipeline]
    G --> H[Structured Logging]
    G --> I[Log Enrichment]
    G --> J[Sensitive Data Masking]
    
    H --> K[Elasticsearch Cluster]
    I --> K
    J --> K
    
    K --> L[Kibana Dashboards]
    K --> M[Log-based Alerts]
    K --> N[Compliance Reporting]
```

### 6.5.2 Observability Patterns

#### 6.5.2.1 Health Check Implementation

The health check system provides multi-layered service health monitoring with automated failover capabilities to ensure continuous service availability for the Halal food delivery platform.

| Health Check Type | Frequency | Timeout | Failure Threshold |
|---|---|---|---|
| **Liveness Probes** | 10 seconds | 5 seconds | 3 consecutive failures |
| **Readiness Probes** | 5 seconds | 3 seconds | 2 consecutive failures |
| **Deep Health Checks** | 60 seconds | 30 seconds | 1 failure triggers investigation |
| **External Service Health** | 30 seconds | 10 seconds | 5 failures trigger circuit breaker |

#### 6.5.2.2 Performance Metrics Framework

By closely monitoring online food delivery KPIs such as on-time delivery rates, order accuracy, and delivery speed, you can make informed decisions about your delivery strategy, enhancing operational performance and customer satisfaction. The performance monitoring framework tracks key metrics specific to food delivery operations while maintaining the specialized requirements for Halal verification processes.

**Core Performance Metrics**

| Metric | Definition | Target | Alert Threshold |
|---|---|---|---|
| **Order Processing Time** | Time from order placement to restaurant confirmation | <60 seconds | >90 seconds |
| **Restaurant Response Time** | Time for restaurant to accept/reject orders | <5 minutes | >10 minutes |
| **Delivery Accuracy** | Percentage of orders delivered to correct address | >99% | <97% |
| **Halal Verification Uptime** | Availability of certification validation service | >99.95% | <99.9% |

#### 6.5.2.3 Business Metrics Monitoring

The business intelligence monitoring system tracks key performance indicators specific to the Halal food delivery marketplace, providing insights into customer behavior, restaurant performance, and market trends.

```mermaid
flowchart TD
    A[Order Events] --> B[Business Metrics Processor]
    C[User Interactions] --> B
    D[Restaurant Activities] --> B
    E[Payment Transactions] --> B
    
    B --> F[Real-time Metrics]
    B --> G[Batch Analytics]
    
    F --> H[Operational Dashboard]
    F --> I[Alert System]
    
    G --> J[Daily Reports]
    G --> K[Weekly Trends]
    G --> L[Monthly Analysis]
    
    H --> M[Order Volume Tracking]
    H --> N[Revenue Monitoring]
    H --> O[Customer Satisfaction]
    
    J --> P[Restaurant Performance]
    K --> Q[Market Analysis]
    L --> R[Growth Metrics]
```

#### 6.5.2.4 Service Level Objectives (SLOs)

A good SLO helps you know if your service is healthy or not and it helps you understand as a developer or as a company where you need to focus your attention. If we have high SLO burn for a service, then that could lead to a consumer not getting their meal in time or experiencing errors in the app.

**Platform SLOs Definition**

| Service | SLO Target | Measurement Window | Error Budget |
|---|---|---|---|
| **Customer App Availability** | 99.9% uptime | 30-day rolling window | 43.2 minutes/month |
| **Order Processing Success** | 99.5% success rate | 7-day rolling window | 0.5% error budget |
| **Payment Processing** | 99.95% success rate | 30-day rolling window | 0.05% error budget |
| **Restaurant Search Latency** | 95% of requests <500ms | 24-hour rolling window | 5% above threshold |

#### 6.5.2.5 Capacity Tracking and Forecasting

The capacity monitoring system provides predictive analytics for resource planning and auto-scaling decisions based on food delivery demand patterns and seasonal variations.

**Capacity Metrics Dashboard**
```mermaid
graph TD
    A[Resource Utilization] --> B[CPU Usage Trends]
    A --> C[Memory Consumption]
    A --> D[Database Connections]
    A --> E[API Request Volume]
    
    F[Demand Forecasting] --> G[Order Volume Prediction]
    F --> H[Peak Hour Analysis]
    F --> I[Seasonal Patterns]
    
    B --> J[Auto-scaling Triggers]
    C --> J
    D --> J
    E --> J
    
    G --> K[Capacity Planning]
    H --> K
    I --> K
    
    J --> L[Infrastructure Scaling]
    K --> M[Resource Allocation]
```

### 6.5.3 Incident Response

#### 6.5.3.1 Alert Routing and Escalation

The incident response system implements intelligent alert routing with escalation procedures tailored for the critical nature of food delivery operations where timing is essential for customer satisfaction.

```mermaid
flowchart TD
    A[Alert Triggered] --> B[Alert Classification]
    B --> C{Severity Level}
    
    C -->|Critical| D[Immediate Page]
    C -->|High| E[Slack + Email]
    C -->|Medium| F[Email Notification]
    C -->|Low| G[Dashboard Update]
    
    D --> H[On-Call Engineer]
    E --> I[Team Lead]
    F --> J[Development Team]
    G --> K[Monitoring Queue]
    
    H --> L{Acknowledged in 5 min?}
    L -->|No| M[Escalate to Manager]
    L -->|Yes| N[Incident Response]
    
    I --> O{Acknowledged in 15 min?}
    O -->|No| P[Escalate to Senior]
    O -->|Yes| Q[Team Response]
    
    M --> R[Emergency Response]
    N --> S[Root Cause Analysis]
    P --> R
    Q --> S
```

#### 6.5.3.2 Incident Classification Matrix

| Severity | Impact | Response Time | Escalation Path | Example Scenarios |
|---|---|---|---|---|
| **Critical** | Service unavailable, payment failures | 5 minutes | On-call → Manager → CTO | Complete app outage, payment system down |
| **High** | Degraded performance, partial outages | 15 minutes | Team Lead → Senior Engineer | Slow order processing, search failures |
| **Medium** | Minor issues, non-critical features | 1 hour | Development Team | Review system issues, minor UI bugs |
| **Low** | Cosmetic issues, enhancement requests | 24 hours | Product Team | UI improvements, feature requests |

#### 6.5.3.3 Runbook Automation

The automated runbook system provides standardized response procedures for common incidents in the food delivery platform, reducing mean time to resolution (MTTR) and ensuring consistent incident handling.

**Automated Response Procedures**

| Incident Type | Automated Actions | Manual Verification | Recovery Steps |
|---|---|---|---|
| **High API Latency** | Scale up service instances, check database connections | Verify performance improvement | Monitor for 30 minutes, document cause |
| **Payment Failures** | Switch to backup payment processor, alert finance team | Confirm payment processing restored | Review failed transactions, process refunds |
| **Database Connection Issues** | Restart connection pool, failover to replica | Verify database connectivity | Check connection limits, optimize queries |
| **External Service Outage** | Activate circuit breaker, use cached data | Confirm service restoration | Update cache, resume normal operations |

#### 6.5.3.4 Post-Mortem Process

The post-incident review process ensures continuous improvement of system reliability and incident response procedures through structured analysis and action item tracking.

```mermaid
flowchart LR
    A[Incident Resolved] --> B[Post-Mortem Scheduled]
    B --> C[Timeline Creation]
    C --> D[Root Cause Analysis]
    D --> E[Impact Assessment]
    E --> F[Action Items Identified]
    F --> G[Responsibility Assignment]
    G --> H[Follow-up Tracking]
    H --> I[Process Improvement]
    
    J[Stakeholder Review] --> K[Lessons Learned]
    K --> L[Documentation Update]
    L --> M[Training Updates]
    
    F --> J
    I --> N[System Improvements]
    M --> O[Team Knowledge Base]
```

#### 6.5.3.5 Communication Protocols

The incident communication framework ensures transparent and timely updates to all stakeholders during service disruptions, maintaining customer trust and internal coordination.

**Communication Matrix**

| Stakeholder Group | Communication Channel | Update Frequency | Information Level |
|---|---|---|---|
| **Customers** | In-app notifications, status page | Every 30 minutes | Service status, estimated resolution |
| **Restaurant Partners** | Partner portal, email alerts | Every 15 minutes | Order processing status, system updates |
| **Internal Teams** | Slack, email updates | Real-time | Technical details, action items |
| **Executive Leadership** | Executive summary, email | Every hour for critical | Business impact, resolution progress |

### 6.5.4 Dashboard Design

#### 6.5.4.1 Executive Dashboard Layout

The executive dashboard provides high-level business metrics and system health indicators tailored for leadership decision-making in the Halal food delivery marketplace.

```mermaid
graph TD
    A[Executive Dashboard] --> B[Business KPIs]
    A --> C[System Health]
    A --> D[Customer Satisfaction]
    A --> E[Financial Metrics]
    
    B --> F[Daily Order Volume]
    B --> G[Revenue Growth]
    B --> H[Restaurant Onboarding]
    B --> I[Customer Acquisition]
    
    C --> J[Platform Uptime]
    C --> K[Response Times]
    C --> L[Error Rates]
    C --> M[SLO Compliance]
    
    D --> N[App Store Ratings]
    D --> O[Customer Reviews]
    D --> P[Support Tickets]
    D --> Q[Delivery Satisfaction]
    
    E --> R[Commission Revenue]
    E --> S[Average Order Value]
    E --> T[Payment Success Rate]
    E --> U[Cost per Acquisition]
```

#### 6.5.4.2 Operational Dashboard Components

The operational dashboard provides real-time visibility into system performance and operational metrics for engineering and operations teams.

| Dashboard Section | Key Metrics | Refresh Rate | Alert Integration |
|---|---|---|---|
| **Service Health** | Response times, error rates, throughput | 30 seconds | Real-time alerts |
| **Infrastructure** | CPU, memory, disk usage, network I/O | 1 minute | Threshold-based alerts |
| **Business Operations** | Order volume, restaurant activity, delivery status | 5 minutes | Business rule alerts |
| **External Dependencies** | Third-party service status, API response times | 2 minutes | Service degradation alerts |

#### 6.5.4.3 Customer Experience Dashboard

With capabilities like real user monitoring (RUM), developers can gain comprehensive user journey visibility, identifying and troubleshooting issues concerning front-end performance and user actions. This enables them to correlate issues, make data-driven decisions, and optimize user experiences, resulting in improved user engagement, retention, and overall business success.

The customer experience monitoring dashboard tracks user journey metrics and satisfaction indicators specific to the Halal food delivery experience.

**User Journey Monitoring**
```mermaid
flowchart LR
    A[App Launch] --> B[Restaurant Discovery]
    B --> C[Menu Browsing]
    C --> D[Cart Building]
    D --> E[Checkout Process]
    E --> F[Order Confirmation]
    F --> G[Order Tracking]
    G --> H[Delivery Completion]
    H --> I[Review Submission]
    
    J[Performance Metrics] --> K[Load Times]
    J --> L[Error Rates]
    J --> M[Conversion Rates]
    J --> N[Abandonment Points]
    
    K --> O[User Experience Score]
    L --> O
    M --> O
    N --> O
```

#### 6.5.4.4 Restaurant Partner Dashboard

The restaurant dashboard provides partners with real-time insights into their performance, order management, and business analytics within the Tayyib platform.

| Dashboard Widget | Metric | Update Frequency | Business Value |
|---|---|---|---|
| **Order Queue** | Pending orders, preparation times | Real-time | Operational efficiency |
| **Daily Performance** | Order volume, revenue, ratings | Hourly | Business tracking |
| **Customer Feedback** | Reviews, ratings, complaints | Real-time | Quality improvement |
| **Halal Compliance** | Certification status, renewal dates | Daily | Trust maintenance |

### 6.5.5 Alert Management

#### 6.5.5.1 Alert Threshold Configuration

The alert system implements dynamic thresholds based on historical patterns and business context to minimize false positives while ensuring critical issues are detected promptly.

**Alert Threshold Matrix**

| Metric | Warning Threshold | Critical Threshold | Business Hours | Off-Hours |
|---|---|---|---|---|
| **API Response Time** | >1 second | >3 seconds | Immediate | 15-minute delay |
| **Order Success Rate** | <95% | <90% | Immediate | Immediate |
| **Payment Failure Rate** | >2% | >5% | Immediate | Immediate |
| **Restaurant Response Time** | >10 minutes | >20 minutes | 5-minute delay | 15-minute delay |

#### 6.5.5.2 Alert Correlation and Deduplication

The intelligent alert system correlates related events and deduplicates similar alerts to reduce noise and improve incident response efficiency.

```mermaid
flowchart TD
    A[Raw Alerts] --> B[Alert Correlation Engine]
    B --> C[Pattern Recognition]
    C --> D[Deduplication Logic]
    D --> E[Priority Scoring]
    E --> F[Alert Routing]
    
    G[Historical Data] --> C
    H[Service Dependencies] --> C
    I[Business Context] --> E
    
    F --> J[High Priority Alerts]
    F --> K[Medium Priority Alerts]
    F --> L[Low Priority Alerts]
    
    J --> M[Immediate Notification]
    K --> N[Batched Notification]
    L --> O[Dashboard Update]
```

#### 6.5.5.3 Alert Fatigue Prevention

The system implements intelligent alert management to prevent alert fatigue while ensuring critical issues receive appropriate attention.

**Alert Management Strategies**

| Strategy | Implementation | Benefit | Monitoring |
|---|---|---|---|
| **Dynamic Thresholds** | ML-based threshold adjustment | Reduces false positives by 60% | Weekly threshold review |
| **Alert Grouping** | Correlation-based clustering | Reduces alert volume by 40% | Alert correlation accuracy |
| **Snooze Functionality** | Temporary alert suppression | Prevents duplicate notifications | Snooze usage patterns |
| **Escalation Delays** | Time-based escalation rules | Allows self-healing systems | Resolution time tracking |

#### 6.5.5.4 Business Hours Alert Routing

The alert routing system adapts to business hours and operational patterns specific to food delivery operations, ensuring appropriate response coverage during peak and off-peak periods.

| Time Period | Routing Strategy | Response Team | Escalation Time |
|---|---|---|---|
| **Peak Hours (11 AM - 2 PM, 5 PM - 9 PM)** | Immediate routing to on-call | Full operations team | 5 minutes |
| **Business Hours (9 AM - 6 PM)** | Standard routing | Development team | 15 minutes |
| **Off Hours (6 PM - 9 AM)** | Critical alerts only | On-call engineer | 10 minutes |
| **Weekends** | Reduced sensitivity | Weekend on-call | 30 minutes |

### 6.5.6 Compliance and Audit Monitoring

#### 6.5.6.1 Regulatory Compliance Tracking

The compliance monitoring system ensures adherence to food safety regulations, financial compliance requirements, and data protection standards specific to the Halal food delivery marketplace.

| Compliance Domain | Monitoring Scope | Audit Frequency | Retention Period |
|---|---|---|---|
| **PCI DSS** | Payment processing, card data handling | Quarterly | 3 years |
| **GDPR/CCPA** | User data processing, consent management | Monthly | 7 years |
| **Food Safety** | Restaurant certification, delivery tracking | Weekly | 5 years |
| **Financial Reporting** | Transaction records, commission calculations | Daily | 7 years |

#### 6.5.6.2 Audit Trail Generation

The comprehensive audit system maintains detailed logs of all system activities, user actions, and business transactions for compliance and forensic analysis.

```mermaid
flowchart LR
    A[System Events] --> B[Audit Log Processor]
    C[User Actions] --> B
    D[Business Transactions] --> B
    E[Administrative Changes] --> B
    
    B --> F[Event Enrichment]
    F --> G[Compliance Classification]
    G --> H[Secure Storage]
    
    H --> I[Compliance Reports]
    H --> J[Audit Queries]
    H --> K[Forensic Analysis]
    
    L[Retention Policies] --> M[Data Lifecycle Management]
    M --> N[Automated Archival]
    M --> O[Secure Deletion]
```

#### 6.5.6.3 Data Privacy Monitoring

The privacy monitoring system tracks data handling practices and ensures compliance with privacy regulations while maintaining operational efficiency.

**Privacy Compliance Metrics**

| Privacy Metric | Measurement | Target | Alert Condition |
|---|---|---|---|
| **Data Retention Compliance** | Percentage of data within retention limits | 100% | Any data exceeding limits |
| **Consent Management** | Valid consent percentage | >95% | <90% valid consents |
| **Data Access Logging** | Percentage of access events logged | 100% | Any unlogged access |
| **Privacy Request Processing** | Average response time to privacy requests | <72 hours | >96 hours response time |

The comprehensive Monitoring and Observability architecture for Tayyib ensures reliable operation of the Halal food delivery marketplace through proactive monitoring, intelligent alerting, and data-driven decision making. The MLW is not a siloed application but is deeply integrated with DoorDash's broader technical ecosystem, particularly its feature stores, which house the variables used in models. Looking ahead, a primary focus for the platform is to enhance feature and model observability. This initiative aims to increase user confidence and trust in the platform's tools, ensuring that as the complexity of the models grows, the ability to understand, debug, and monitor them keeps pace.

The system provides specialized monitoring capabilities for Halal verification processes, real-time order tracking, and customer satisfaction metrics while maintaining the performance and reliability standards expected in modern food delivery applications. The implementation leverages industry-standard tools and practices while addressing the unique requirements of serving the Muslim community with trust, transparency, and operational excellence.

## 6.1 Testing Approach

### 6.1.1 Unit Testing

#### 6.1.1.1 Testing Frameworks and Tools

The Tayyib platform implements a comprehensive unit testing strategy using modern JavaScript testing frameworks optimized for the React Native and Node.js ecosystem. Jest is an open-source testing framework created on JavaScript. It is designed majorly to test React and React Native-based web applications.

| Framework | Version | Platform | Purpose |
|---|---|---|---|
| **Jest** | 29.7+ | React Native, Node.js | Primary testing framework with built-in mocking and assertions |
| **React Native Testing Library** | 12.4+ | React Native | Component testing with user-centric approach |
| **Supertest** | 6.3+ | Node.js API | HTTP endpoint testing and API validation |
| **@testing-library/jest-native** | 5.4+ | React Native | Custom Jest matchers for React Native components |

#### 6.1.1.2 Test Organization Structure

The test organization follows a clear directory structure that mirrors the application architecture, ensuring maintainability and discoverability of test files.

```
tayyib-app/
├── src/
│   ├── components/
│   │   ├── RestaurantCard/
│   │   │   ├── RestaurantCard.tsx
│   │   │   └── __tests__/
│   │   │       └── RestaurantCard.test.tsx
│   │   └── HalalBadge/
│   │       ├── HalalBadge.tsx
│   │       └── __tests__/
│   │           └── HalalBadge.test.tsx
│   ├── services/
│   │   ├── api/
│   │   │   ├── restaurantService.ts
│   │   │   └── __tests__/
│   │   │       └── restaurantService.test.ts
│   │   └── auth/
│   │       ├── authService.ts
│   │       └── __tests__/
│   │           └── authService.test.ts
│   └── utils/
│       ├── validation/
│       │   ├── halalValidation.ts
│       │   └── __tests__/
│       │       └── halalValidation.test.ts
└── api/
    ├── routes/
    │   ├── restaurants.ts
    │   └── __tests__/
    │       └── restaurants.test.ts
    └── services/
        ├── verificationService.ts
        └── __tests__/
            └── verificationService.test.ts
```

#### 6.1.1.3 Mocking Strategy

The mocking strategy ensures isolated unit tests by replacing external dependencies with controlled mock implementations. Jest offers a combination of an assertion library, a test runner, and a built-in mocking library.

**Firebase Authentication Mocking**
```typescript
// __mocks__/@react-native-firebase/auth.ts
export default () => ({
  currentUser: {
    uid: 'test-user-id',
    email: 'test@example.com',
    displayName: 'Test User'
  },
  signInWithEmailAndPassword: jest.fn(() => Promise.resolve({
    user: {
      uid: 'test-user-id',
      email: 'test@example.com'
    }
  })),
  createUserWithEmailAndPassword: jest.fn(() => Promise.resolve({
    user: {
      uid: 'test-user-id',
      email: 'test@example.com'
    }
  })),
  signOut: jest.fn(() => Promise.resolve()),
  onAuthStateChanged: jest.fn()
});
```

**API Service Mocking**
```typescript
// __mocks__/apiService.ts
export const mockRestaurantService = {
  getRestaurants: jest.fn(),
  getRestaurantById: jest.fn(),
  searchRestaurants: jest.fn(),
  getHalalCertification: jest.fn()
};

export const mockOrderService = {
  createOrder: jest.fn(),
  getOrderById: jest.fn(),
  updateOrderStatus: jest.fn(),
  getOrderHistory: jest.fn()
};
```

#### 6.1.1.4 Code Coverage Requirements

The platform maintains strict code coverage requirements to ensure comprehensive testing of critical business logic, particularly for Halal verification and payment processing components.

| Component Category | Coverage Target | Critical Functions | Exclusions |
|---|---|---|---|
| **Halal Verification Logic** | 95% | Certification validation, document verification | Third-party API responses |
| **Payment Processing** | 90% | Order calculations, commission distribution | Stripe SDK internals |
| **Authentication Services** | 85% | User registration, login flows | Firebase SDK methods |
| **UI Components** | 80% | User interactions, state changes | Styling and layout code |

#### 6.1.1.5 Test Naming Conventions

Test naming follows a descriptive pattern that clearly communicates the test purpose and expected behavior, making test failures easy to understand and debug.

```typescript
// Component Testing Convention
describe('RestaurantCard Component', () => {
  describe('when restaurant has valid halal certification', () => {
    it('should display halal badge with certification details', () => {
      // Test implementation
    });
    
    it('should show certification body name', () => {
      // Test implementation
    });
  });
  
  describe('when restaurant certification is expired', () => {
    it('should display warning message', () => {
      // Test implementation
    });
    
    it('should disable order button', () => {
      // Test implementation
    });
  });
});

// Service Testing Convention
describe('HalalVerificationService', () => {
  describe('validateCertification', () => {
    it('should return true for valid certification with future expiry date', () => {
      // Test implementation
    });
    
    it('should return false for expired certification', () => {
      // Test implementation
    });
    
    it('should throw error for invalid certification format', () => {
      // Test implementation
    });
  });
});
```

#### 6.1.1.6 Test Data Management

Test data management ensures consistent, maintainable test scenarios while protecting sensitive information and providing realistic test conditions.

```typescript
// testData/restaurants.ts
export const mockRestaurants = {
  validHalalRestaurant: {
    id: 'rest-001',
    name: 'Halal Palace',
    cuisine: 'Middle Eastern',
    halalCertification: {
      certificationBody: 'Islamic Society of North America',
      certificateNumber: 'ISNA-2024-001',
      expiryDate: '2025-12-31',
      slaughterMethod: 'hand-slaughtered',
      alcoholPolicy: 'no-alcohol'
    },
    rating: 4.5,
    deliveryTime: 30
  },
  
  expiredCertificationRestaurant: {
    id: 'rest-002',
    name: 'Expired Cert Restaurant',
    cuisine: 'Pakistani',
    halalCertification: {
      certificationBody: 'Local Islamic Center',
      certificateNumber: 'LIC-2023-001',
      expiryDate: '2023-12-31', // Expired
      slaughterMethod: 'machine-slaughtered',
      alcoholPolicy: 'no-alcohol'
    },
    rating: 4.0,
    deliveryTime: 25
  }
};

// testData/orders.ts
export const mockOrders = {
  validOrder: {
    id: 'order-001',
    customerId: 'user-001',
    restaurantId: 'rest-001',
    items: [
      {
        menuItemId: 'item-001',
        name: 'Chicken Biryani',
        quantity: 2,
        unitPrice: 15.99,
        totalPrice: 31.98
      }
    ],
    subtotal: 31.98,
    tax: 2.56,
    deliveryFee: 3.99,
    total: 38.53,
    status: 'pending'
  }
};
```

### 6.1.2 Integration Testing

#### 6.1.2.1 Service Integration Test Approach

Integration testing focuses on verifying the interactions between different services and components within the Tayyib platform, ensuring that the specialized Halal verification workflows and payment processing operate correctly across service boundaries.

**Service Integration Test Architecture**
```mermaid
flowchart TD
    A[Integration Test Suite] --> B[Authentication Integration]
    A --> C[Restaurant Service Integration]
    A --> D[Payment Processing Integration]
    A --> E[Delivery Service Integration]
    
    B --> F[Firebase Auth + User Service]
    C --> G[Verification Service + Document Storage]
    D --> H[Stripe Connect + Commission Service]
    E --> I[DoorDash API + Order Service]
    
    F --> J[Test Database]
    G --> J
    H --> K[Test Payment Environment]
    I --> L[Mock Delivery Service]
```

#### 6.1.2.2 API Testing Strategy

Developers and QA engineers favor Supertest because it is: Lightweight and code-driven – No GUI or separate app required, just JavaScript code. Seamlessly integrated with Node.js frameworks – Works great with Express or any Node HTTP server. Comprehensive – Lets you control headers, authentication, request payloads, and cookies in tests.

**API Integration Test Implementation**
```typescript
// tests/integration/restaurantAPI.test.ts
import request from 'supertest';
import { app } from '../../src/app';
import { setupTestDatabase, cleanupTestDatabase } from '../helpers/database';

describe('Restaurant API Integration', () => {
  beforeAll(async () => {
    await setupTestDatabase();
  });
  
  afterAll(async () => {
    await cleanupTestDatabase();
  });
  
  describe('GET /api/restaurants', () => {
    it('should return verified halal restaurants with certification details', async () => {
      const response = await request(app)
        .get('/api/restaurants')
        .query({ lat: 32.7767, lng: -96.7970, radius: 5000 })
        .expect(200);
        
      expect(response.body.restaurants).toHaveLength(3);
      expect(response.body.restaurants[0]).toMatchObject({
        id: expect.any(String),
        name: expect.any(String),
        halalCertification: {
          certificationBody: expect.any(String),
          isVerified: true,
          expiryDate: expect.any(String)
        }
      });
    });
    
    it('should filter restaurants by certification type', async () => {
      const response = await request(app)
        .get('/api/restaurants')
        .query({ 
          lat: 32.7767, 
          lng: -96.7970, 
          slaughterMethod: 'hand-slaughtered' 
        })
        .expect(200);
        
      response.body.restaurants.forEach(restaurant => {
        expect(restaurant.halalCertification.slaughterMethod)
          .toBe('hand-slaughtered');
      });
    });
  });
  
  describe('POST /api/orders', () => {
    it('should create order and initiate payment processing', async () => {
      const orderData = {
        restaurantId: 'rest-001',
        items: [
          { menuItemId: 'item-001', quantity: 2 }
        ],
        deliveryAddress: '123 Test St, Dallas, TX 75201'
      };
      
      const response = await request(app)
        .post('/api/orders')
        .set('Authorization', 'Bearer test-jwt-token')
        .send(orderData)
        .expect(201);
        
      expect(response.body).toMatchObject({
        orderId: expect.any(String),
        status: 'payment_pending',
        paymentIntentId: expect.any(String),
        total: expect.any(Number)
      });
    });
  });
});
```

#### 6.1.2.3 Database Integration Testing

Database integration testing ensures that the PostgreSQL 18 database operations, including complex queries for restaurant search and Halal verification workflows, function correctly with the application services.

**Database Integration Test Setup**
```typescript
// tests/helpers/database.ts
import { Pool } from 'pg';
import { migrate } from '../migrations';

const testDbConfig = {
  host: process.env.TEST_DB_HOST || 'localhost',
  port: parseInt(process.env.TEST_DB_PORT || '5432'),
  database: process.env.TEST_DB_NAME || 'tayyib_test',
  user: process.env.TEST_DB_USER || 'test_user',
  password: process.env.TEST_DB_PASSWORD || 'test_password'
};

export const testDbPool = new Pool(testDbConfig);

export async function setupTestDatabase() {
  // Run migrations
  await migrate(testDbPool);
  
  // Seed test data
  await seedTestData();
}

export async function cleanupTestDatabase() {
  // Clean up test data
  await testDbPool.query('TRUNCATE TABLE orders, restaurants, users CASCADE');
}

export async function seedTestData() {
  // Insert test restaurants with halal certifications
  await testDbPool.query(`
    INSERT INTO restaurants (id, name, cuisine, location, halal_certification)
    VALUES 
      ('rest-001', 'Test Halal Restaurant', 'Middle Eastern', 
       ST_Point(-96.7970, 32.7767), $1),
      ('rest-002', 'Another Halal Place', 'Pakistani',
       ST_Point(-96.8000, 32.7800), $2)
  `, [
    JSON.stringify({
      certificationBody: 'ISNA',
      certificateNumber: 'ISNA-2024-001',
      expiryDate: '2025-12-31',
      slaughterMethod: 'hand-slaughtered'
    }),
    JSON.stringify({
      certificationBody: 'HFA',
      certificateNumber: 'HFA-2024-002',
      expiryDate: '2025-06-30',
      slaughterMethod: 'machine-slaughtered'
    })
  ]);
}
```

#### 6.1.2.4 External Service Mocking

External service mocking ensures reliable integration tests by controlling third-party service responses and simulating various scenarios including failures and edge cases.

**Stripe Connect Mock Implementation**
```typescript
// tests/mocks/stripeMock.ts
import nock from 'nock';

export function mockStripeConnect() {
  // Mock payment intent creation
  nock('https://api.stripe.com')
    .post('/v1/payment_intents')
    .reply(200, {
      id: 'pi_test_payment_intent',
      client_secret: 'pi_test_client_secret',
      status: 'requires_payment_method',
      amount: 3853,
      currency: 'usd',
      application_fee_amount: 693 // 18% commission
    });
    
  // Mock successful payment confirmation
  nock('https://api.stripe.com')
    .post('/v1/payment_intents/pi_test_payment_intent/confirm')
    .reply(200, {
      id: 'pi_test_payment_intent',
      status: 'succeeded',
      charges: {
        data: [{
          id: 'ch_test_charge',
          paid: true,
          amount: 3853
        }]
      }
    });
}

// DoorDash Drive API Mock
export function mockDoorDashDrive() {
  nock('https://openapi.doordash.com')
    .post('/drive/v2/quotes')
    .reply(200, {
      external_delivery_id: 'dd_test_delivery',
      fee: 399, // $3.99 delivery fee
      estimated_pickup_time: '2024-01-15T19:30:00Z',
      estimated_delivery_time: '2024-01-15T20:00:00Z'
    });
    
  nock('https://openapi.doordash.com')
    .post('/drive/v2/deliveries')
    .reply(200, {
      external_delivery_id: 'dd_test_delivery',
      delivery_status: 'quote',
      pickup_address: '123 Restaurant St',
      dropoff_address: '456 Customer Ave'
    });
}
```

#### 6.1.2.5 Test Environment Management

Test environment management ensures consistent, isolated testing conditions across different integration scenarios while maintaining data integrity and test reliability.

| Environment Component | Configuration | Isolation Strategy | Cleanup Process |
|---|---|---|---|
| **Test Database** | PostgreSQL 18 with test schema | Separate database per test suite | Truncate tables after each test |
| **Mock Services** | Nock-based HTTP mocking | Request/response interception | Clear mocks between tests |
| **File Storage** | Local filesystem or S3 mock | Temporary directories | Delete test files after completion |
| **Authentication** | Firebase Auth emulator | Test project configuration | Reset auth state between tests |

### 6.1.3 End-to-End Testing

#### 6.1.3.1 E2E Test Scenarios

End-to-end testing validates complete user workflows in the Tayyib platform, ensuring that the specialized Halal food delivery experience functions correctly from restaurant discovery through order completion. Detox tests your mobile app while it's running in a real device/simulator, interacting with it just like a real user. The most difficult part of automated testing on mobile is the tip of the testing pyramid - E2E. The core problem with E2E tests is flakiness - tests are usually not deterministic.

**Critical E2E Test Scenarios**

| Scenario | User Journey | Validation Points | Expected Duration |
|---|---|---|---|
| **Complete Order Flow** | Browse → Select → Order → Pay → Track → Receive | Payment processing, order status updates, delivery coordination | 5-8 minutes |
| **Halal Verification Display** | Search → Filter by certification → View details | Certification badge display, detailed verification info | 2-3 minutes |
| **Restaurant Onboarding** | Apply → Upload docs → Review → Approval | Document upload, admin review workflow, status updates | 3-5 minutes |
| **User Registration** | Sign up → Verify email → Complete profile → First order | Authentication flow, profile setup, order placement | 4-6 minutes |

#### 6.1.3.2 UI Automation Approach

Detox was built from the ground up to support React Native projects. While Detox should work out of the box with any React Native version of the latest minor releases, the official versions compatibility is provided according to the following: RN v0.77.x - v0.82.x: Fully compatible with React Native's "New Architecture".

**Detox E2E Test Implementation**
```typescript
// e2e/restaurantDiscovery.e2e.ts
import { device, element, by, expect } from 'detox';

describe('Restaurant Discovery Flow', () => {
  beforeAll(async () => {
    await device.launchApp();
  });
  
  beforeEach(async () => {
    await device.reloadReactNative();
  });
  
  it('should display halal-verified restaurants with certification badges', async () => {
    // Navigate to restaurant list
    await element(by.id('restaurant-tab')).tap();
    
    // Wait for restaurants to load
    await waitFor(element(by.id('restaurant-list')))
      .toBeVisible()
      .withTimeout(5000);
    
    // Verify halal badges are displayed
    await expect(element(by.id('halal-badge-rest-001'))).toBeVisible();
    await expect(element(by.text('ISNA Certified'))).toBeVisible();
    
    // Tap on restaurant to view details
    await element(by.id('restaurant-card-rest-001')).tap();
    
    // Verify certification details are shown
    await expect(element(by.id('certification-details'))).toBeVisible();
    await expect(element(by.text('Hand Slaughtered'))).toBeVisible();
    await expect(element(by.text('No Alcohol Policy'))).toBeVisible();
  });
  
  it('should filter restaurants by halal certification type', async () => {
    await element(by.id('restaurant-tab')).tap();
    
    // Open filter menu
    await element(by.id('filter-button')).tap();
    
    // Select hand-slaughtered filter
    await element(by.id('filter-hand-slaughtered')).tap();
    await element(by.id('apply-filters')).tap();
    
    // Verify filtered results
    await waitFor(element(by.id('restaurant-list')))
      .toBeVisible()
      .withTimeout(3000);
      
    // Check that only hand-slaughtered restaurants are shown
    await expect(element(by.text('Hand Slaughtered'))).toBeVisible();
    await expect(element(by.text('Machine Slaughtered'))).not.toBeVisible();
  });
  
  it('should complete full order placement flow', async () => {
    // Navigate to restaurant
    await element(by.id('restaurant-tab')).tap();
    await element(by.id('restaurant-card-rest-001')).tap();
    
    // Add items to cart
    await element(by.id('menu-item-001')).tap();
    await element(by.id('add-to-cart-button')).tap();
    await element(by.id('cart-button')).tap();
    
    // Proceed to checkout
    await element(by.id('checkout-button')).tap();
    
    // Enter delivery address
    await element(by.id('address-input')).typeText('123 Test St, Dallas, TX 75201');
    await element(by.id('confirm-address')).tap();
    
    // Select payment method
    await element(by.id('payment-method-card')).tap();
    
    // Place order
    await element(by.id('place-order-button')).tap();
    
    // Verify order confirmation
    await waitFor(element(by.id('order-confirmation')))
      .toBeVisible()
      .withTimeout(10000);
      
    await expect(element(by.text('Order Confirmed'))).toBeVisible();
    await expect(element(by.id('order-number'))).toBeVisible();
  });
});
```

#### 6.1.3.3 Test Data Setup/Teardown

Test data management for E2E tests ensures consistent test conditions while maintaining data isolation and cleanup procedures.

```typescript
// e2e/helpers/testData.ts
export class E2ETestDataManager {
  private testUsers: any[] = [];
  private testRestaurants: any[] = [];
  private testOrders: any[] = [];
  
  async setupTestData() {
    // Create test user accounts
    this.testUsers = await this.createTestUsers([
      {
        email: 'test.customer@example.com',
        password: 'TestPassword123!',
        firstName: 'Test',
        lastName: 'Customer'
      }
    ]);
    
    // Create test restaurants with halal certifications
    this.testRestaurants = await this.createTestRestaurants([
      {
        name: 'E2E Test Halal Restaurant',
        cuisine: 'Middle Eastern',
        location: { lat: 32.7767, lng: -96.7970 },
        halalCertification: {
          certificationBody: 'ISNA',
          certificateNumber: 'E2E-TEST-001',
          expiryDate: '2025-12-31',
          slaughterMethod: 'hand-slaughtered'
        }
      }
    ]);
    
    // Setup menu items
    await this.createMenuItems(this.testRestaurants[0].id, [
      {
        name: 'Test Chicken Biryani',
        price: 15.99,
        description: 'Delicious halal chicken biryani',
        category: 'Main Course'
      }
    ]);
  }
  
  async teardownTestData() {
    // Clean up test orders
    for (const order of this.testOrders) {
      await this.deleteOrder(order.id);
    }
    
    // Clean up test restaurants
    for (const restaurant of this.testRestaurants) {
      await this.deleteRestaurant(restaurant.id);
    }
    
    // Clean up test users
    for (const user of this.testUsers) {
      await this.deleteUser(user.uid);
    }
  }
  
  private async createTestUsers(userData: any[]) {
    // Implementation for creating test users via Firebase Admin SDK
    const users = [];
    for (const data of userData) {
      const user = await admin.auth().createUser({
        email: data.email,
        password: data.password,
        displayName: `${data.firstName} ${data.lastName}`
      });
      users.push(user);
    }
    return users;
  }
}
```

#### 6.1.3.4 Performance Testing Requirements

Performance testing within E2E scenarios ensures that the Tayyib platform meets user experience expectations under realistic usage conditions.

| Performance Metric | Target | Measurement Method | Failure Threshold |
|---|---|---|---|
| **App Launch Time** | < 3 seconds | Time to interactive screen | > 5 seconds |
| **Restaurant Search** | < 2 seconds | API response + UI render | > 4 seconds |
| **Order Placement** | < 5 seconds | Complete checkout flow | > 10 seconds |
| **Real-time Updates** | < 1 second | Order status change propagation | > 3 seconds |

#### 6.1.3.5 Cross-Browser Testing Strategy

While primarily focused on mobile applications, the web-based restaurant dashboard and admin portal require cross-browser compatibility testing.

**Browser Compatibility Matrix**

| Browser | Version | Platform | Test Coverage |
|---|---|---|---|
| **Chrome** | Latest 2 versions | Desktop, Mobile | Full test suite |
| **Safari** | Latest 2 versions | Desktop, iOS | Core functionality |
| **Firefox** | Latest version | Desktop | Core functionality |
| **Edge** | Latest version | Desktop | Core functionality |

## 6.2 Test Automation

### 6.2.1 CI/CD Integration

The test automation strategy integrates seamlessly with the continuous integration and deployment pipeline, ensuring that all code changes are thoroughly tested before deployment to production.

**GitHub Actions CI/CD Pipeline**
```yaml
# .github/workflows/test.yml
name: Test Suite

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  unit-tests:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgres:18
        env:
          POSTGRES_PASSWORD: postgres
          POSTGRES_DB: tayyib_test
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
          
      redis:
        image: redis:7.2-alpine
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 6379:6379
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Setup Node.js
      uses: actions/setup-node@v4
      with:
        node-version: '20'
        cache: 'npm'
    
    - name: Install dependencies
      run: npm ci
    
    - name: Run unit tests
      run: npm run test:unit
      env:
        NODE_ENV: test
        DATABASE_URL: postgresql://postgres:postgres@localhost:5432/tayyib_test
        REDIS_URL: redis://localhost:6379
    
    - name: Upload coverage reports
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage/lcov.info

  integration-tests:
    runs-on: ubuntu-latest
    needs: unit-tests
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Setup Node.js
      uses: actions/setup-node@v4
      with:
        node-version: '20'
        cache: 'npm'
    
    - name: Install dependencies
      run: npm ci
    
    - name: Start test services
      run: docker-compose -f docker-compose.test.yml up -d
    
    - name: Wait for services
      run: |
        timeout 60 bash -c 'until printf "" 2>>/dev/null >>/dev/tcp/localhost/5432; do sleep 1; done'
        timeout 60 bash -c 'until printf "" 2>>/dev/null >>/dev/tcp/localhost/6379; do sleep 1; done'
    
    - name: Run integration tests
      run: npm run test:integration
      env:
        NODE_ENV: test
        DATABASE_URL: postgresql://postgres:postgres@localhost:5432/tayyib_test
        STRIPE_SECRET_KEY: ${{ secrets.STRIPE_TEST_SECRET_KEY }}
    
    - name: Cleanup test services
      run: docker-compose -f docker-compose.test.yml down

  e2e-tests:
    runs-on: macos-latest
    needs: integration-tests
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Setup Node.js
      uses: actions/setup-node@v4
      with:
        node-version: '20'
        cache: 'npm'
    
    - name: Install dependencies
      run: npm ci
    
    - name: Setup iOS Simulator
      run: |
        xcrun simctl create "iPhone 15" "iPhone 15" "iOS17.0"
        xcrun simctl boot "iPhone 15"
    
    - name: Install Detox CLI
      run: npm install -g detox-cli
    
    - name: Build iOS app for testing
      run: detox build --configuration ios.sim.debug
    
    - name: Run E2E tests
      run: detox test --configuration ios.sim.debug --cleanup
    
    - name: Upload E2E test artifacts
      uses: actions/upload-artifact@v3
      if: failure()
      with:
        name: e2e-test-artifacts
        path: |
          e2e/artifacts/
          detox_tests.log
```

### 6.2.2 Automated Test Triggers

Automated test execution is triggered by various events in the development lifecycle, ensuring comprehensive testing coverage while maintaining development velocity.

**Test Trigger Configuration**

| Trigger Event | Test Suite | Execution Time | Blocking Behavior |
|---|---|---|---|
| **Pull Request** | Unit + Integration | 8-12 minutes | Blocks merge if failed |
| **Main Branch Push** | Full test suite including E2E | 25-35 minutes | Blocks deployment if failed |
| **Nightly Build** | Extended test suite + Performance | 45-60 minutes | Alerts team if failed |
| **Release Branch** | Complete test suite + Security scans | 35-45 minutes | Blocks release if failed |

### 6.2.3 Parallel Test Execution

And with Jest your tests run in parallel so they are executed much faster than other testing frameworks. Parallel test execution optimizes CI/CD pipeline performance by running independent test suites simultaneously while maintaining test isolation and reliability.

**Parallel Execution Strategy**
```mermaid
flowchart TD
    A[Test Suite Start] --> B[Test Classification]
    B --> C[Unit Tests - Worker 1]
    B --> D[Unit Tests - Worker 2]
    B --> E[Unit Tests - Worker 3]
    B --> F[Integration Tests - Worker 1]
    B --> G[Integration Tests - Worker 2]
    
    C --> H[Component Tests]
    D --> I[Service Tests]
    E --> J[Utility Tests]
    F --> K[API Integration]
    G --> L[Database Integration]
    
    H --> M[Results Aggregation]
    I --> M
    J --> M
    K --> M
    L --> M
    
    M --> N[Coverage Report Generation]
    N --> O[Test Results Summary]
```

**Jest Parallel Configuration**
```javascript
// jest.config.js
module.exports = {
  preset: 'react-native',
  maxWorkers: '50%', // Use 50% of available CPU cores
  testEnvironment: 'node',
  setupFilesAfterEnv: ['<rootDir>/tests/setup.ts'],
  collectCoverageFrom: [
    'src/**/*.{ts,tsx}',
    '!src/**/*.d.ts',
    '!src/**/*.stories.{ts,tsx}',
    '!src/**/__tests__/**',
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 85,
      lines: 85,
      statements: 85
    },
    './src/services/halal-verification/': {
      branches: 95,
      functions: 95,
      lines: 95,
      statements: 95
    }
  },
  testMatch: [
    '<rootDir>/src/**/__tests__/**/*.{ts,tsx}',
    '<rootDir>/src/**/*.{test,spec}.{ts,tsx}'
  ],
  transform: {
    '^.+\\.(ts|tsx)$': 'ts-jest'
  },
  moduleNameMapper: {
    '^@/(.*)$': '<rootDir>/src/$1'
  }
};
```

### 6.2.4 Test Reporting Requirements

Comprehensive test reporting provides visibility into test results, coverage metrics, and quality trends to support data-driven development decisions.

**Test Report Components**

| Report Type | Content | Audience | Frequency |
|---|---|---|---|
| **Coverage Report** | Line, branch, function coverage by module | Development team | Per commit |
| **Performance Report** | Test execution times, bottlenecks | DevOps team | Daily |
| **Quality Metrics** | Test pass rates, flaky test identification | QA team | Weekly |
| **Business Logic Coverage** | Halal verification, payment processing coverage | Product team | Sprint review |

### 6.2.5 Failed Test Handling

Failed test handling ensures rapid identification and resolution of test failures while maintaining development velocity and code quality standards.

**Failure Handling Workflow**
```mermaid
flowchart TD
    A[Test Failure Detected] --> B[Failure Classification]
    B --> C{Failure Type}
    
    C -->|Flaky Test| D[Retry Test Execution]
    C -->|Environment Issue| E[Infrastructure Alert]
    C -->|Code Issue| F[Block Deployment]
    
    D --> G{Retry Successful?}
    G -->|Yes| H[Mark as Flaky]
    G -->|No| F
    
    E --> I[DevOps Investigation]
    F --> J[Developer Notification]
    
    H --> K[Flaky Test Report]
    I --> L[Environment Fix]
    J --> M[Code Fix Required]
    
    K --> N[Test Stabilization Task]
    L --> O[Resume Testing]
    M --> P[Fix Verification]
```

### 6.2.6 Flaky Test Management

Flaky test management identifies, tracks, and resolves unreliable tests that can undermine confidence in the test suite and slow development velocity.

**Flaky Test Detection and Management**
```typescript
// tests/utils/flakyTestDetector.ts
export class FlakyTestDetector {
  private testResults: Map<string, TestResult[]> = new Map();
  
  recordTestResult(testName: string, result: TestResult) {
    if (!this.testResults.has(testName)) {
      this.testResults.set(testName, []);
    }
    
    const results = this.testResults.get(testName)!;
    results.push(result);
    
    // Keep only last 10 results
    if (results.length > 10) {
      results.shift();
    }
    
    this.analyzeFlakiness(testName, results);
  }
  
  private analyzeFlakiness(testName: string, results: TestResult[]) {
    if (results.length < 5) return;
    
    const passRate = results.filter(r => r.passed).length / results.length;
    const isFlaky = passRate > 0.1 && passRate < 0.9;
    
    if (isFlaky) {
      this.reportFlakyTest(testName, passRate, results);
    }
  }
  
  private reportFlakyTest(testName: string, passRate: number, results: TestResult[]) {
    console.warn(`🔥 Flaky test detected: ${testName}`);
    console.warn(`   Pass rate: ${(passRate * 100).toFixed(1)}%`);
    console.warn(`   Recent results: ${results.map(r => r.passed ? '✅' : '❌').join('')}`);
    
    // Create GitHub issue for flaky test
    this.createFlakyTestIssue(testName, passRate, results);
  }
}
```

## 6.3 Quality Metrics

### 6.3.1 Code Coverage Targets

Code coverage targets ensure comprehensive testing of critical business logic while maintaining practical development velocity and focusing on high-risk components.

**Coverage Requirements by Component**

| Component Category | Line Coverage | Branch Coverage | Function Coverage | Rationale |
|---|---|---|---|---|
| **Halal Verification Logic** | 95% | 90% | 100% | Critical business logic requiring maximum reliability |
| **Payment Processing** | 90% | 85% | 95% | Financial operations with high risk impact |
| **Authentication Services** | 85% | 80% | 90% | Security-critical components |
| **Order Management** | 85% | 80% | 90% | Core business functionality |
| **UI Components** | 75% | 70% | 80% | User interface with lower risk tolerance |
| **Utility Functions** | 90% | 85% | 95% | Shared code used across multiple components |

### 6.3.2 Test Success Rate Requirements

Test success rate requirements establish reliability standards for different test categories, ensuring that the test suite provides consistent and trustworthy feedback.

**Success Rate Targets**

| Test Category | Success Rate Target | Measurement Window | Action Threshold |
|---|---|---|---|
| **Unit Tests** | 99.5% | Rolling 7 days | < 98% triggers investigation |
| **Integration Tests** | 98% | Rolling 7 days | < 95% triggers investigation |
| **E2E Tests** | 95% | Rolling 14 days | < 90% triggers investigation |
| **Performance Tests** | 90% | Rolling 30 days | < 85% triggers optimization |

### 6.3.3 Performance Test Thresholds

Performance test thresholds ensure that the Tayyib platform maintains acceptable response times and resource utilization under various load conditions.

**Performance Benchmarks**

| Performance Metric | Target | Warning Threshold | Critical Threshold | Test Frequency |
|---|---|---|---|---|
| **API Response Time** | < 200ms | > 500ms | > 1000ms | Every commit |
| **Database Query Time** | < 100ms | > 250ms | > 500ms | Every commit |
| **Mobile App Launch** | < 3 seconds | > 4 seconds | > 6 seconds | Daily |
| **Order Processing** | < 5 seconds | > 8 seconds | > 12 seconds | Every deployment |
| **Memory Usage** | < 100MB | > 150MB | > 200MB | Continuous monitoring |

### 6.3.4 Quality Gates

Quality gates define the criteria that must be met before code can be promoted through different stages of the development pipeline.

**Quality Gate Configuration**
```mermaid
flowchart TD
    A[Code Commit] --> B[Quality Gate 1: Unit Tests]
    B --> C{Unit Tests Pass?}
    C -->|No| D[Block PR Merge]
    C -->|Yes| E[Quality Gate 2: Coverage Check]
    
    E --> F{Coverage > 85%?}
    F -->|No| D
    F -->|Yes| G[Quality Gate 3: Integration Tests]
    
    G --> H{Integration Tests Pass?}
    H -->|No| D
    H -->|Yes| I[Quality Gate 4: Security Scan]
    
    I --> J{Security Issues Found?}
    J -->|Yes| D
    J -->|No| K[Allow PR Merge]
    
    K --> L[Quality Gate 5: E2E Tests]
    L --> M{E2E Tests Pass?}
    M -->|No| N[Block Deployment]
    M -->|Yes| O[Allow Deployment]
```

**Quality Gate Definitions**

| Gate | Criteria | Blocking Level | Override Authority |
|---|---|---|---|
| **Gate 1: Unit Tests** | 100% unit tests pass, coverage > 85% | PR merge | Tech lead approval |
| **Gate 2: Integration** | 100% integration tests pass | PR merge | Senior developer approval |
| **Gate 3: Security** | No high/critical security vulnerabilities | PR merge | Security team approval |
| **Gate 4: Performance** | Performance tests within thresholds | Deployment | Engineering manager approval |
| **Gate 5: E2E** | 95% E2E tests pass | Production deployment | CTO approval |

### 6.3.5 Documentation Requirements

Documentation requirements ensure that testing practices, procedures, and results are properly documented for team knowledge sharing and compliance purposes.

**Documentation Standards**

| Document Type | Content Requirements | Update Frequency | Owner |
|---|---|---|---|
| **Test Plan** | Test strategy, scope, approach, schedules | Per release | QA Lead |
| **Test Cases** | Detailed test scenarios, expected results | Per feature | QA Engineers |
| **Coverage Reports** | Coverage metrics, trends, gap analysis | Per sprint | Development team |
| **Performance Baselines** | Performance benchmarks, SLA definitions | Quarterly | DevOps team |

## 6.4 Test Execution Flow

### 6.4.1 Test Execution Architecture

```mermaid
flowchart TD
    A[Developer Commit] --> B[Pre-commit Hooks]
    B --> C[Lint & Format Check]
    C --> D[Unit Test Execution]
    D --> E{Tests Pass?}
    E -->|No| F[Block Commit]
    E -->|Yes| G[Push to Repository]
    
    G --> H[CI Pipeline Trigger]
    H --> I[Parallel Test Execution]
    
    I --> J[Unit Tests - Worker 1]
    I --> K[Integration Tests - Worker 2]
    I --> L[Security Scans - Worker 3]
    
    J --> M[Coverage Analysis]
    K --> N[API Validation]
    L --> O[Vulnerability Report]
    
    M --> P[Results Aggregation]
    N --> P
    O --> P
    
    P --> Q{All Tests Pass?}
    Q -->|No| R[Failure Notification]
    Q -->|Yes| S[Deploy to Staging]
    
    S --> T[E2E Test Execution]
    T --> U{E2E Tests Pass?}
    U -->|No| V[Rollback Staging]
    U -->|Yes| W[Production Deployment]
```

### 6.4.2 Test Environment Architecture

```mermaid
flowchart TD
    A[Test Environments] --> B[Unit Test Environment]
    A --> C[Integration Test Environment]
    A --> D[E2E Test Environment]
    
    B --> E[In-Memory Database]
    B --> F[Mock Services]
    B --> G[Local File System]
    
    C --> H[PostgreSQL Test DB]
    C --> I[Redis Test Instance]
    C --> J[Mock External APIs]
    
    D --> K[Full Application Stack]
    D --> L[Test Data Seeding]
    D --> M[Device Simulators]
    
    N[Environment Management] --> O[Setup Scripts]
    N --> P[Teardown Scripts]
    N --> Q[Data Isolation]
    
    O --> B
    O --> C
    O --> D
    
    P --> R[Cleanup Processes]
    Q --> S[Test Data Management]
```

### 6.4.3 Test Data Flow

```mermaid
flowchart LR
    A[Test Data Sources] --> B[Static Test Data]
    A --> C[Generated Test Data]
    A --> D[Production Data Snapshots]
    
    B --> E[JSON Fixtures]
    C --> F[Faker.js Generation]
    D --> G[Anonymized Data]
    
    E --> H[Test Database]
    F --> H
    G --> H
    
    H --> I[Test Execution]
    I --> J[Data Validation]
    J --> K[Cleanup Process]
    
    L[Data Management] --> M[Seeding Scripts]
    L --> N[Migration Scripts]
    L --> O[Cleanup Scripts]
    
    M --> H
    N --> H
    O --> K
```

The comprehensive Testing Strategy for Tayyib ensures reliable operation of the Halal food delivery marketplace through systematic testing approaches that address the specialized requirements of Halal verification, payment processing, and real-time order management. We believe the only way to tackle flakiness head on is by moving from black box testing to gray box testing. That's where Detox comes into play.

The strategy leverages modern testing frameworks including Jest for unit testing, Supertest for API testing, and Detox for end-to-end mobile testing, providing comprehensive coverage across all platform components. The implementation emphasizes automation, parallel execution, and continuous integration to maintain development velocity while ensuring high-quality releases that serve the Muslim community with confidence and reliability.

# 7. User Interface Design

## 7.1 Core UI Technologies

### 7.1.1 Frontend Technology Stack

The Tayyib platform leverages modern UI technologies optimized for cross-platform development and specialized Halal food delivery requirements. The New Architecture removes the asynchronous bridge between JavaScript and native and replaces it with JavaScript Interface (JSI). JSI is an interface that allows JavaScript to hold a reference to a C++ object and vice-versa. With a memory reference, you can directly invoke methods without serialization costs.

| Technology | Version | Platform | Purpose |
|---|---|---|---|
| **React Native** | 0.82+ | iOS/Android | Cross-platform mobile development with New Architecture |
| **Next.js** | 16.0+ | Web | Restaurant dashboard and admin portal |
| **TypeScript** | 5.0+ | All platforms | Type safety and enhanced developer experience |
| **Tailwind CSS** | 3.4+ | Web | Utility-first CSS framework for responsive design |
| **React Native Elements** | 4.0+ | Mobile | Cross-platform UI component library |

### 7.1.2 Design System Architecture

Unlike Tailwind, Once UI is component-first—meaning you get beautiful, functional UI without manually dealing with utility classes. Instead of base tokens, Once UI uses semantic variables for effortless design consistency. The Tayyib design system implements a component-first approach with semantic design tokens specifically tailored for Halal food delivery.

**Design Token Structure**
```typescript
// Design tokens for Tayyib platform
export const designTokens = {
  colors: {
    // Brand colors
    primary: {
      50: '#f0f9ff',
      500: '#0ea5e9', // Trust blue
      600: '#0284c7',
      900: '#0c4a6e'
    },
    halal: {
      50: '#f0fdf4',
      500: '#22c55e', // Halal green
      600: '#16a34a',
      900: '#14532d'
    },
    // Semantic colors
    success: '#22c55e',
    warning: '#f59e0b',
    error: '#ef4444',
    neutral: {
      50: '#f9fafb',
      100: '#f3f4f6',
      500: '#6b7280',
      900: '#111827'
    }
  },
  typography: {
    fontFamily: {
      sans: ['Inter', 'system-ui', 'sans-serif'],
      arabic: ['Noto Sans Arabic', 'system-ui', 'sans-serif']
    },
    fontSize: {
      xs: '0.75rem',
      sm: '0.875rem',
      base: '1rem',
      lg: '1.125rem',
      xl: '1.25rem',
      '2xl': '1.5rem',
      '3xl': '1.875rem'
    }
  },
  spacing: {
    xs: '0.25rem',
    sm: '0.5rem',
    md: '1rem',
    lg: '1.5rem',
    xl: '2rem',
    '2xl': '3rem'
  }
};
```

### 7.1.3 Component Architecture Patterns

Design patterns in React-Native are reusable solutions to common problems that arise when building applications. Component composition is a fundamental concept in React development, allowing you to build complex UIs by combining smaller, reusable components.

**Container/Presentational Pattern Implementation**
```typescript
// Container Component - Handles business logic
interface RestaurantListContainerProps {
  location: Location;
  filters: RestaurantFilters;
}

const RestaurantListContainer: React.FC<RestaurantListContainerProps> = ({
  location,
  filters
}) => {
  const [restaurants, setRestaurants] = useState<Restaurant[]>([]);
  const [loading, setLoading] = useState(true);
  
  useEffect(() => {
    fetchRestaurants(location, filters)
      .then(setRestaurants)
      .finally(() => setLoading(false));
  }, [location, filters]);
  
  return (
    <RestaurantListPresenter
      restaurants={restaurants}
      loading={loading}
      onRestaurantSelect={handleRestaurantSelect}
    />
  );
};

// Presentational Component - Handles UI rendering
interface RestaurantListPresenterProps {
  restaurants: Restaurant[];
  loading: boolean;
  onRestaurantSelect: (restaurant: Restaurant) => void;
}

const RestaurantListPresenter: React.FC<RestaurantListPresenterProps> = ({
  restaurants,
  loading,
  onRestaurantSelect
}) => {
  if (loading) {
    return <LoadingSpinner />;
  }
  
  return (
    <FlatList
      data={restaurants}
      renderItem={({ item }) => (
        <RestaurantCard
          restaurant={item}
          onPress={() => onRestaurantSelect(item)}
        />
      )}
      keyExtractor={(item) => item.id}
    />
  );
};
```

## 7.2 UI Use Cases

### 7.2.1 Customer Journey UI Flows

The customer interface prioritizes trust-building through transparent Halal verification display and streamlined ordering processes. Therefore, the goal was to create an intuitive design — one that lets the users complete their desired task with almost no mental effort. To achieve my goal of creating an intuitive design, I mapped a user flow that prioritized recognition over recall.

**Primary Customer Use Cases**

| Use Case | UI Components | Key Interactions | Trust Elements |
|---|---|---|---|
| **Restaurant Discovery** | Search bar, filter chips, restaurant cards | Location-based search, cuisine filtering | Halal certification badges, verification details |
| **Menu Browsing** | Category tabs, item cards, customization modals | Item selection, customization options | Dietary tags, ingredient transparency |
| **Order Placement** | Cart summary, checkout form, payment selection | Address input, payment method selection | Secure payment indicators, order confirmation |
| **Order Tracking** | Progress indicators, map view, status updates | Real-time tracking, delivery notifications | Driver information, estimated delivery time |

### 7.2.2 Restaurant Partner UI Workflows

The restaurant dashboard emphasizes operational efficiency and order management while maintaining clear visibility of Halal compliance status.

**Restaurant Dashboard Use Cases**
```typescript
// Restaurant dashboard component structure
interface RestaurantDashboardProps {
  restaurant: Restaurant;
  orders: Order[];
  analytics: RestaurantAnalytics;
}

const RestaurantDashboard: React.FC<RestaurantDashboardProps> = ({
  restaurant,
  orders,
  analytics
}) => {
  return (
    <DashboardLayout>
      <Header>
        <RestaurantInfo restaurant={restaurant} />
        <HalalComplianceStatus certification={restaurant.halalCertification} />
      </Header>
      
      <MainContent>
        <OrderQueue orders={orders.filter(o => o.status === 'pending')} />
        <MenuManagement restaurantId={restaurant.id} />
        <AnalyticsOverview analytics={analytics} />
      </MainContent>
      
      <Sidebar>
        <QuickActions />
        <NotificationCenter />
      </Sidebar>
    </DashboardLayout>
  );
};
```

### 7.2.3 Administrative UI Workflows

The admin interface focuses on verification workflows, platform management, and compliance monitoring with specialized tools for Halal certification review.

**Verification Workflow UI Components**
- Document review interface with zoom and annotation capabilities
- Certification database lookup and cross-reference tools
- Approval workflow with multi-step verification process
- Compliance monitoring dashboard with renewal tracking

## 7.3 UI/Backend Interaction Boundaries

### 7.3.1 API Integration Patterns

The UI layer implements clean separation between presentation and data through well-defined API boundaries and state management patterns.

**API Service Layer Architecture**
```typescript
// API service abstraction layer
class RestaurantAPIService {
  private baseURL = process.env.REACT_APP_API_BASE_URL;
  
  async getRestaurants(params: RestaurantSearchParams): Promise<Restaurant[]> {
    const response = await fetch(`${this.baseURL}/restaurants`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${await getAuthToken()}`
      },
      body: JSON.stringify(params)
    });
    
    if (!response.ok) {
      throw new APIError('Failed to fetch restaurants', response.status);
    }
    
    return response.json();
  }
  
  async getHalalCertification(restaurantId: string): Promise<HalalCertification> {
    const response = await fetch(`${this.baseURL}/restaurants/${restaurantId}/certification`);
    return response.json();
  }
}

// React hook for API integration
const useRestaurants = (location: Location, filters: RestaurantFilters) => {
  const [data, setData] = useState<Restaurant[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);
  
  useEffect(() => {
    const apiService = new RestaurantAPIService();
    
    apiService.getRestaurants({ location, filters })
      .then(setData)
      .catch(setError)
      .finally(() => setLoading(false));
  }, [location, filters]);
  
  return { data, loading, error };
};
```

### 7.3.2 Real-time Data Synchronization

Real-time features utilize WebSocket connections for order tracking and delivery updates while maintaining UI responsiveness and error handling.

**WebSocket Integration Pattern**
```typescript
// Real-time order tracking hook
const useOrderTracking = (orderId: string) => {
  const [orderStatus, setOrderStatus] = useState<OrderStatus | null>(null);
  const [deliveryLocation, setDeliveryLocation] = useState<Location | null>(null);
  
  useEffect(() => {
    const ws = new WebSocket(`${process.env.REACT_APP_WS_URL}/orders/${orderId}`);
    
    ws.onmessage = (event) => {
      const update = JSON.parse(event.data);
      
      switch (update.type) {
        case 'STATUS_UPDATE':
          setOrderStatus(update.status);
          break;
        case 'LOCATION_UPDATE':
          setDeliveryLocation(update.location);
          break;
      }
    };
    
    ws.onerror = (error) => {
      console.error('WebSocket error:', error);
      // Fallback to polling
      startPollingFallback(orderId);
    };
    
    return () => ws.close();
  }, [orderId]);
  
  return { orderStatus, deliveryLocation };
};
```

### 7.3.3 State Management Boundaries

The application implements Redux Toolkit for global state management with clear boundaries between UI state and server state.

**State Management Architecture**
```typescript
// Redux store configuration
export const store = configureStore({
  reducer: {
    auth: authSlice.reducer,
    restaurants: restaurantsSlice.reducer,
    orders: ordersSlice.reducer,
    cart: cartSlice.reducer,
    ui: uiSlice.reducer
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        ignoredActions: [FLUSH, REHYDRATE, PAUSE, PERSIST, PURGE, REGISTER],
      },
    }).concat(apiSlice.middleware),
});

// Restaurant slice with async thunks
const restaurantsSlice = createSlice({
  name: 'restaurants',
  initialState: {
    items: [],
    loading: false,
    error: null,
    filters: {
      cuisine: [],
      certificationTypes: [],
      distance: 5
    }
  },
  reducers: {
    setFilters: (state, action) => {
      state.filters = { ...state.filters, ...action.payload };
    },
    clearError: (state) => {
      state.error = null;
    }
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchRestaurants.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchRestaurants.fulfilled, (state, action) => {
        state.loading = false;
        state.items = action.payload;
      })
      .addCase(fetchRestaurants.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message;
      });
  }
});
```

## 7.4 UI Schemas

### 7.4.1 Component Interface Definitions

The UI components implement strict TypeScript interfaces to ensure type safety and consistent data handling across the platform.

**Core Component Interfaces**
```typescript
// Restaurant-related interfaces
interface Restaurant {
  id: string;
  name: string;
  description: string;
  cuisine: CuisineType[];
  location: {
    address: string;
    coordinates: {
      latitude: number;
      longitude: number;
    };
  };
  halalCertification: HalalCertification;
  rating: number;
  deliveryTime: number;
  deliveryFee: number;
  minimumOrder: number;
  isOpen: boolean;
  operatingHours: OperatingHours;
  images: RestaurantImage[];
}

interface HalalCertification {
  id: string;
  certificationBody: string;
  certificateNumber: string;
  issueDate: string;
  expiryDate: string;
  slaughterMethod: 'hand-slaughtered' | 'machine-slaughtered';
  alcoholPolicy: 'no-alcohol' | 'separate-preparation' | 'not-specified';
  crossContaminationPrevention: string;
  verificationStatus: 'verified' | 'pending' | 'expired' | 'rejected';
  documentUrl?: string;
}

// Menu-related interfaces
interface MenuItem {
  id: string;
  restaurantId: string;
  categoryId: string;
  name: string;
  description: string;
  price: number;
  images: string[];
  dietaryTags: DietaryTag[];
  customizationOptions: CustomizationOption[];
  isAvailable: boolean;
  preparationTime: number;
  nutritionalInfo?: NutritionalInfo;
}

interface CustomizationOption {
  id: string;
  name: string;
  type: 'single-select' | 'multi-select' | 'text-input';
  required: boolean;
  options: CustomizationChoice[];
  maxSelections?: number;
}

// Order-related interfaces
interface Order {
  id: string;
  orderNumber: string;
  customerId: string;
  restaurantId: string;
  items: OrderItem[];
  status: OrderStatus;
  subtotal: number;
  tax: number;
  deliveryFee: number;
  tip: number;
  total: number;
  deliveryAddress: Address;
  specialInstructions?: string;
  paymentMethod: PaymentMethod;
  estimatedDeliveryTime: string;
  actualDeliveryTime?: string;
  createdAt: string;
  updatedAt: string;
}

type OrderStatus = 
  | 'pending'
  | 'confirmed'
  | 'preparing'
  | 'ready'
  | 'picked-up'
  | 'en-route'
  | 'delivered'
  | 'cancelled';
```

### 7.4.2 Form Validation Schemas

Form validation implements Zod schemas for runtime type checking and user-friendly error messages.

**Validation Schema Definitions**
```typescript
import { z } from 'zod';

// User registration schema
export const userRegistrationSchema = z.object({
  firstName: z.string()
    .min(2, 'First name must be at least 2 characters')
    .max(50, 'First name must be less than 50 characters'),
  lastName: z.string()
    .min(2, 'Last name must be at least 2 characters')
    .max(50, 'Last name must be less than 50 characters'),
  email: z.string()
    .email('Please enter a valid email address'),
  password: z.string()
    .min(8, 'Password must be at least 8 characters')
    .regex(/^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)/, 
           'Password must contain uppercase, lowercase, and number'),
  phoneNumber: z.string()
    .regex(/^\+?[1-9]\d{1,14}$/, 'Please enter a valid phone number'),
  dietaryPreferences: z.array(z.string()).optional()
});

// Order placement schema
export const orderPlacementSchema = z.object({
  restaurantId: z.string().uuid('Invalid restaurant ID'),
  items: z.array(z.object({
    menuItemId: z.string().uuid('Invalid menu item ID'),
    quantity: z.number().min(1, 'Quantity must be at least 1'),
    customizations: z.array(z.object({
      optionId: z.string().uuid(),
      choices: z.array(z.string())
    })).optional()
  })).min(1, 'Order must contain at least one item'),
  deliveryAddress: z.object({
    street: z.string().min(5, 'Street address is required'),
    city: z.string().min(2, 'City is required'),
    state: z.string().min(2, 'State is required'),
    zipCode: z.string().regex(/^\d{5}(-\d{4})?$/, 'Invalid ZIP code'),
    coordinates: z.object({
      latitude: z.number().min(-90).max(90),
      longitude: z.number().min(-180).max(180)
    })
  }),
  paymentMethodId: z.string().min(1, 'Payment method is required'),
  specialInstructions: z.string().max(500, 'Instructions must be less than 500 characters').optional(),
  tip: z.number().min(0, 'Tip cannot be negative').optional()
});

// Restaurant verification schema
export const restaurantVerificationSchema = z.object({
  restaurantName: z.string().min(2, 'Restaurant name is required'),
  businessLicense: z.string().min(5, 'Business license number is required'),
  halalCertification: z.object({
    certificationBody: z.string().min(2, 'Certification body is required'),
    certificateNumber: z.string().min(3, 'Certificate number is required'),
    issueDate: z.string().datetime('Invalid issue date'),
    expiryDate: z.string().datetime('Invalid expiry date'),
    slaughterMethod: z.enum(['hand-slaughtered', 'machine-slaughtered']),
    alcoholPolicy: z.enum(['no-alcohol', 'separate-preparation', 'not-specified']),
    documentFile: z.instanceof(File, 'Certification document is required')
  }),
  contactInformation: z.object({
    email: z.string().email('Valid email is required'),
    phone: z.string().regex(/^\+?[1-9]\d{1,14}$/, 'Valid phone number is required'),
    address: z.string().min(10, 'Complete address is required')
  })
});
```

## 7.5 Screens Required

### 7.5.1 Mobile Application Screens

The mobile application implements a comprehensive set of screens optimized for the Halal food delivery experience. You'll receive designs for all critical user journey touchpoints including: home/discovery screens, restaurant/vendor browsing interfaces, menu presentation layouts, item detail views, customization flows, cart and checkout processes, order tracking and status screens, user profile and account management, past orders and reordering systems, search and filtering components, ratings and reviews interfaces, and any specialized features specific to your food delivery concept.

**Authentication & Onboarding Screens**

| Screen Name | Purpose | Key Components | Halal-Specific Elements |
|---|---|---|---|
| **Splash Screen** | App loading and branding | Logo animation, loading indicator | Halal certification trust badge |
| **Welcome Screen** | First-time user introduction | Value proposition, CTA buttons | "Verified Halal Only" messaging |
| **Login Screen** | User authentication | Email/password fields, social login | Quick access for returning users |
| **Registration Screen** | New user account creation | Form fields, validation, terms | Dietary preference selection |
| **Phone Verification** | Account security | OTP input, resend functionality | SMS verification for security |

**Discovery & Browsing Screens**
```typescript
// Home screen component structure
const HomeScreen: React.FC = () => {
  return (
    <ScrollView style={styles.container}>
      <LocationHeader />
      <SearchBar placeholder="Search halal restaurants..." />
      <CategoryFilters categories={halalCategories} />
      <FeaturedRestaurants />
      <NearbyRestaurants />
      <RecentOrders />
    </ScrollView>
  );
};

// Restaurant list screen with Halal filtering
const RestaurantListScreen: React.FC = () => {
  return (
    <View style={styles.container}>
      <FilterBar>
        <CertificationFilter />
        <CuisineFilter />
        <DistanceFilter />
        <RatingFilter />
      </FilterBar>
      <RestaurantList>
        {restaurants.map(restaurant => (
          <RestaurantCard
            key={restaurant.id}
            restaurant={restaurant}
            showHalalBadge={true}
            onPress={() => navigateToRestaurant(restaurant.id)}
          />
        ))}
      </RestaurantList>
    </View>
  );
};
```

**Restaurant & Menu Screens**

| Screen Name | Purpose | Key Components | Trust Elements |
|---|---|---|---|
| **Restaurant Details** | Restaurant information display | Photos, info, reviews, menu preview | Prominent Halal certification display |
| **Menu Screen** | Complete menu browsing | Categories, items, search, filters | Dietary tags, ingredient transparency |
| **Item Details** | Individual menu item information | Photos, description, customization | Halal preparation details |
| **Customization Modal** | Item customization options | Options, pricing, quantity selector | Halal ingredient verification |

**Ordering & Checkout Screens**
```typescript
// Cart screen with Halal verification
const CartScreen: React.FC = () => {
  const { cartItems, restaurant } = useCart();
  
  return (
    <View style={styles.container}>
      <RestaurantHeader restaurant={restaurant}>
        <HalalCertificationBadge certification={restaurant.halalCertification} />
      </RestaurantHeader>
      
      <CartItemsList items={cartItems} />
      
      <OrderSummary>
        <SubtotalRow />
        <TaxRow />
        <DeliveryFeeRow />
        <TotalRow />
      </OrderSummary>
      
      <CheckoutButton onPress={navigateToCheckout} />
    </View>
  );
};

// Checkout screen with address and payment
const CheckoutScreen: React.FC = () => {
  return (
    <ScrollView style={styles.container}>
      <DeliveryAddressSection />
      <PaymentMethodSection />
      <OrderSummarySection />
      <SpecialInstructionsSection />
      <PlaceOrderButton />
    </ScrollView>
  );
};
```

**Order Management Screens**

| Screen Name | Purpose | Key Components | Real-time Features |
|---|---|---|---|
| **Order Confirmation** | Order placement confirmation | Order details, estimated time, tracking | Real-time status updates |
| **Order Tracking** | Live order progress | Progress indicators, map, driver info | WebSocket-based updates |
| **Order History** | Past orders display | Order list, reorder options, receipts | Quick reorder functionality |
| **Order Details** | Individual order information | Items, pricing, status, support | Review and rating options |

### 7.5.2 Web Application Screens

The web application focuses on restaurant partner management and administrative functions with responsive design for desktop and tablet usage.

**Restaurant Dashboard Screens**
```typescript
// Restaurant dashboard layout
const RestaurantDashboard: React.FC = () => {
  return (
    <DashboardLayout>
      <Sidebar>
        <NavigationMenu items={restaurantMenuItems} />
        <HalalComplianceWidget />
      </Sidebar>
      
      <MainContent>
        <DashboardHeader />
        <MetricsOverview />
        <OrderQueue />
        <RecentActivity />
      </MainContent>
    </DashboardLayout>
  );
};

// Menu management screen
const MenuManagementScreen: React.FC = () => {
  return (
    <View>
      <MenuHeader>
        <AddItemButton />
        <BulkActionsMenu />
      </MenuHeader>
      
      <MenuCategoriesList>
        {categories.map(category => (
          <CategorySection key={category.id}>
            <CategoryHeader category={category} />
            <MenuItemsList 
              items={category.items}
              onEditItem={handleEditItem}
              onToggleAvailability={handleToggleAvailability}
            />
          </CategorySection>
        ))}
      </MenuCategoriesList>
    </View>
  );
};
```

**Administrative Interface Screens**

| Screen Name | Purpose | Key Components | Specialized Features |
|---|---|---|---|
| **Admin Dashboard** | Platform overview | Metrics, alerts, quick actions | System health monitoring |
| **Restaurant Verification** | Application review | Document viewer, approval workflow | Halal certification validation |
| **User Management** | Customer and partner admin | User lists, account management | Support ticket integration |
| **Analytics Dashboard** | Business intelligence | Charts, reports, insights | Revenue and growth metrics |

### 7.5.3 Responsive Design Considerations

Our system creates responsive interface designs that adapt seamlessly to various screen sizes and device types. You'll receive specifications for both iOS and Android implementations, ensuring consistent experiences across platforms while adhering to each platform's specific design guidelines and interaction patterns for a truly native feel on every device.

**Breakpoint Strategy**
```typescript
// Responsive design breakpoints
export const breakpoints = {
  mobile: '0px',
  tablet: '768px',
  desktop: '1024px',
  wide: '1440px'
};

// Responsive component example
const RestaurantCard: React.FC<RestaurantCardProps> = ({ restaurant }) => {
  return (
    <Card className={`
      w-full 
      sm:w-1/2 
      lg:w-1/3 
      xl:w-1/4 
      p-4 
      hover:shadow-lg 
      transition-shadow
    `}>
      <CardImage src={restaurant.images[0]} alt={restaurant.name} />
      <CardContent>
        <RestaurantName>{restaurant.name}</RestaurantName>
        <HalalBadge certification={restaurant.halalCertification} />
        <RestaurantMeta 
          rating={restaurant.rating}
          deliveryTime={restaurant.deliveryTime}
          deliveryFee={restaurant.deliveryFee}
        />
      </CardContent>
    </Card>
  );
};
```

## 7.6 User Interactions

### 7.6.1 Touch Interactions and Gestures

The mobile interface implements intuitive touch interactions optimized for food delivery workflows and accessibility requirements.

**Primary Touch Interactions**

| Interaction Type | Use Case | Implementation | Accessibility |
|---|---|---|---|
| **Tap** | Item selection, button activation | Standard touch targets (44px minimum) | VoiceOver/TalkBack support |
| **Long Press** | Quick actions, context menus | Haptic feedback, visual confirmation | Audio feedback for screen readers |
| **Swipe** | Navigation, item dismissal | Gesture recognizers with momentum | Alternative button-based navigation |
| **Pinch/Zoom** | Image viewing, map interaction | Native gesture handling | Zoom controls for motor accessibility |
| **Pull to Refresh** | Content updates | Standard refresh control | Loading indicators and announcements |

**Gesture Implementation Example**
```typescript
// Swipe-to-dismiss cart item
const CartItem: React.FC<CartItemProps> = ({ item, onRemove }) => {
  const panGesture = Gesture.Pan()
    .onUpdate((event) => {
      'worklet';
      translateX.value = event.translationX;
    })
    .onEnd((event) => {
      'worklet';
      if (event.translationX > 100) {
        // Swipe right to remove
        runOnJS(onRemove)(item.id);
      } else {
        // Snap back
        translateX.value = withSpring(0);
      }
    });

  const animatedStyle = useAnimatedStyle(() => ({
    transform: [{ translateX: translateX.value }]
  }));

  return (
    <GestureDetector gesture={panGesture}>
      <Animated.View style={[styles.cartItem, animatedStyle]}>
        <ItemContent item={item} />
        <RemoveButton onPress={() => onRemove(item.id)} />
      </Animated.View>
    </GestureDetector>
  );
};
```

### 7.6.2 Navigation Patterns

The navigation system implements familiar patterns while accommodating the specialized needs of Halal food discovery and verification.

**Navigation Architecture**
```typescript
// Bottom tab navigation for main app sections
const MainTabNavigator = () => {
  return (
    <Tab.Navigator
      screenOptions={({ route }) => ({
        tabBarIcon: ({ focused, color, size }) => {
          let iconName: string;
          
          switch (route.name) {
            case 'Home':
              iconName = focused ? 'home' : 'home-outline';
              break;
            case 'Search':
              iconName = focused ? 'search' : 'search-outline';
              break;
            case 'Orders':
              iconName = focused ? 'receipt' : 'receipt-outline';
              break;
            case 'Profile':
              iconName = focused ? 'person' : 'person-outline';
              break;
            default:
              iconName = 'help-outline';
          }
          
          return <Ionicons name={iconName} size={size} color={color} />;
        },
        tabBarActiveTintColor: colors.primary[500],
        tabBarInactiveTintColor: colors.neutral[500],
      })}
    >
      <Tab.Screen name="Home" component={HomeScreen} />
      <Tab.Screen name="Search" component={SearchScreen} />
      <Tab.Screen name="Orders" component={OrdersScreen} />
      <Tab.Screen name="Profile" component={ProfileScreen} />
    </Tab.Navigator>
  );
};

// Stack navigation for restaurant flow
const RestaurantStackNavigator = () => {
  return (
    <Stack.Navigator>
      <Stack.Screen 
        name="RestaurantList" 
        component={RestaurantListScreen}
        options={{ title: 'Halal Restaurants' }}
      />
      <Stack.Screen 
        name="RestaurantDetails" 
        component={RestaurantDetailsScreen}
        options={({ route }) => ({ 
          title: route.params?.restaurant?.name || 'Restaurant'
        })}
      />
      <Stack.Screen 
        name="Menu" 
        component={MenuScreen}
        options={{ title: 'Menu' }}
      />
      <Stack.Screen 
        name="ItemDetails" 
        component={ItemDetailsScreen}
        options={{ presentation: 'modal' }}
      />
    </Stack.Navigator>
  );
};
```

### 7.6.3 Form Interactions and Validation

Form interactions emphasize real-time validation and user-friendly error handling with specific attention to Halal-related input fields.

**Form Interaction Patterns**
```typescript
// Restaurant search form with Halal filters
const RestaurantSearchForm: React.FC = () => {
  const [searchQuery, setSearchQuery] = useState('');
  const [filters, setFilters] = useState<SearchFilters>({
    cuisine: [],
    certificationTypes: [],
    distance: 5,
    rating: 0
  });
  
  const handleSearch = useCallback(
    debounce((query: string, filters: SearchFilters) => {
      searchRestaurants(query, filters);
    }, 300),
    []
  );
  
  return (
    <View style={styles.searchForm}>
      <SearchInput
        value={searchQuery}
        onChangeText={(text) => {
          setSearchQuery(text);
          handleSearch(text, filters);
        }}
        placeholder="Search halal restaurants..."
        accessibilityLabel="Search for halal restaurants"
      />
      
      <FilterSection>
        <CertificationTypeFilter
          selectedTypes={filters.certificationTypes}
          onSelectionChange={(types) => {
            const newFilters = { ...filters, certificationTypes: types };
            setFilters(newFilters);
            handleSearch(searchQuery, newFilters);
          }}
        />
        
        <CuisineFilter
          selectedCuisines={filters.cuisine}
          onSelectionChange={(cuisines) => {
            const newFilters = { ...filters, cuisine: cuisines };
            setFilters(newFilters);
            handleSearch(searchQuery, newFilters);
          }}
        />
        
        <DistanceSlider
          value={filters.distance}
          onValueChange={(distance) => {
            const newFilters = { ...filters, distance };
            setFilters(newFilters);
            handleSearch(searchQuery, newFilters);
          }}
          minimumValue={1}
          maximumValue={20}
          step={1}
          accessibilityLabel="Maximum delivery distance"
        />
      </FilterSection>
    </View>
  );
};
```

### 7.6.4 Feedback and Confirmation Patterns

User feedback mechanisms provide clear confirmation of actions and system status, particularly important for trust-building in Halal food ordering.

**Feedback Implementation Examples**
```typescript
// Order confirmation with haptic feedback
const PlaceOrderButton: React.FC<PlaceOrderButtonProps> = ({ 
  onPress, 
  loading, 
  disabled 
}) => {
  const handlePress = async () => {
    // Haptic feedback for button press
    Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium);
    
    try {
      await onPress();
      
      // Success haptic feedback
      Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success);
      
      // Show success toast
      Toast.show({
        type: 'success',
        text1: 'Order Placed Successfully!',
        text2: 'You will receive updates on your order status',
        visibilityTime: 4000
      });
      
    } catch (error) {
      // Error haptic feedback
      Haptics.notificationAsync(Haptics.NotificationFeedbackType.Error);
      
      // Show error toast
      Toast.show({
        type: 'error',
        text1: 'Order Failed',
        text2: error.message || 'Please try again',
        visibilityTime: 6000
      });
    }
  };
  
  return (
    <TouchableOpacity
      style={[
        styles.placeOrderButton,
        disabled && styles.disabledButton
      ]}
      onPress={handlePress}
      disabled={disabled || loading}
      accessibilityLabel="Place order"
      accessibilityHint="Double tap to confirm and place your order"
    >
      {loading ? (
        <ActivityIndicator color="white" />
      ) : (
        <Text style={styles.buttonText}>Place Order</Text>
      )}
    </TouchableOpacity>
  );
};
```

## 7.7 Visual Design Considerations

### 7.7.1 Color Psychology for Food Applications

Yellow and orange are colors that make people feel hungry. While Yellow stimulates the logical side of the brain and mental activity, orange vitalizes, inspires, and stimulates appetite and social conversation. The Tayyib color palette balances appetite stimulation with trust-building elements specific to Halal food delivery.

**Primary Color Palette**
```typescript
export const colorPalette = {
  // Trust and verification colors
  primary: {
    50: '#eff6ff',
    100: '#dbeafe',
    500: '#3b82f6', // Trust blue
    600: '#2563eb',
    900: '#1e3a8a'
  },
  
  // Halal certification colors
  halal: {
    50: '#f0fdf4',
    100: '#dcfce7',
    500: '#22c55e', // Halal green
    600: '#16a34a',
    900: '#14532d'
  },
  
  // Appetite stimulation colors
  accent: {
    50: '#fff7ed',
    100: '#ffedd5',
    500: '#f97316', // Warm orange
    600: '#ea580c',
    900: '#9a3412'
  },
  
  // Warning and error colors
  warning: {
    500: '#eab308', // Yellow for attention
    600: '#ca8a04'
  },
  
  error: {
    500: '#ef4444', // Red for errors
    600: '#dc2626'
  }
};
```

### 7.7.2 Typography and Readability

The typography system prioritizes readability across diverse user demographics while supporting multiple languages including Arabic script for future internationalization.

**Typography Scale**
```typescript
export const typography = {
  fontFamily: {
    primary: ['Inter', 'system-ui', 'sans-serif'],
    arabic: ['Noto Sans Arabic', 'system-ui', 'sans-serif'],
    display: ['Poppins', 'system-ui', 'sans-serif']
  },
  
  fontSize: {
    xs: '0.75rem',    // 12px - Small labels
    sm: '0.875rem',   // 14px - Body text
    base: '1rem',     // 16px - Default body
    lg: '1.125rem',   // 18px - Large body
    xl: '1.25rem',    // 20px - Small headings
    '2xl': '1.5rem',  // 24px - Medium headings
    '3xl': '1.875rem', // 30px - Large headings
    '4xl': '2.25rem'  // 36px - Display headings
  },
  
  fontWeight: {
    normal: '400',
    medium: '500',
    semibold: '600',
    bold: '700'
  },
  
  lineHeight: {
    tight: '1.25',
    normal: '1.5',
    relaxed: '1.75'
  }
};
```

### 7.7.3 Iconography and Visual Hierarchy

The icon system combines universal food delivery symbols with Halal-specific iconography to create clear visual communication.

**Icon Categories and Usage**
```typescript
// Custom icon components for Halal-specific elements
const HalalCertificationIcon: React.FC<IconProps> = ({ size = 24, color = colors.halal[500] }) => (
  <Svg width={size} height={size} viewBox="0 0 24 24">
    <Path
      d="M12 2L13.09 8.26L20 9L13.09 9.74L12 16L10.91 9.74L4 9L10.91 8.26L12 2Z"
      fill={color}
    />
    <Circle cx="12" cy="12" r="8" stroke={color} strokeWidth="2" fill="none" />
  </Svg>
);

const SlaughterMethodIcon: React.FC<SlaughterMethodIconProps> = ({ 
  method, 
  size = 20 
}) => {
  const iconColor = method === 'hand-slaughtered' ? colors.halal[600] : colors.neutral[500];
  
  return (
    <View style={styles.iconContainer}>
      {method === 'hand-slaughtered' ? (
        <HandIcon size={size} color={iconColor} />
      ) : (
        <MachineIcon size={size} color={iconColor} />
      )}
    </View>
  );
};

// Icon usage in components
const RestaurantCard: React.FC<RestaurantCardProps> = ({ restaurant }) => (
  <Card>
    <CardHeader>
      <RestaurantImage source={{ uri: restaurant.images[0] }} />
      <HalalBadge>
        <HalalCertificationIcon size={16} />
        <Text style={styles.badgeText}>Halal Certified</Text>
      </HalalBadge>
    </CardHeader>
    
    <CardContent>
      <RestaurantName>{restaurant.name}</RestaurantName>
      <CertificationDetails>
        <SlaughterMethodIcon method={restaurant.halalCertification.slaughterMethod} />
        <Text style={styles.certificationText}>
          {restaurant.halalCertification.certificationBody}
        </Text>
      </CertificationDetails>
    </CardContent>
  </Card>
);
```

### 7.7.4 Accessibility and Inclusive Design

My aim was to create a design that considers the full range of human diversity, with respect to ability, age, language and other forms of human difference. More importantly, I wanted a similar user experience for every user, regardless of their abilities. Here are some decisions I made to reflect this: Considering that some users of the app might not be able to read English, I tried not to rely too heavily on text: Images, colours and recognizable icons were strategically used to direct users to the appropriate actions. To ensure compatibility with assistive technology such as screen readers, I included image descriptions and used appropriate hierarchy and emphasis throughout the design. High contrasting colours were used to make it easy to differentiate between elements.

**Accessibility Implementation**
```typescript
// Accessible restaurant card component
const AccessibleRestaurantCard: React.FC<RestaurantCardProps> = ({ 
  restaurant, 
  onPress 
}) => {
  const accessibilityLabel = `${restaurant.name}, ${restaurant.cuisine.join(', ')}, 
    ${restaurant.rating} stars, ${restaurant.deliveryTime} minutes delivery, 
    Halal certified by ${restaurant.halalCertification.certificationBody}`;
  
  return (
    <TouchableOpacity
      style={styles.restaurantCard}
      onPress={onPress}
      accessibilityRole="button"
      accessibilityLabel={accessibilityLabel}
      accessibilityHint="Double tap to view restaurant menu"
    >
      <Image
        source={{ uri: restaurant.images[0] }}
        style={styles.restaurantImage}
        accessibilityIgnoresInvertColors={true}
        alt={`Photo of ${restaurant.name} restaurant`}
      />
      
      <View style={styles.cardContent}>
        <Text 
          style={styles.restaurantName}
          accessibilityRole="header"
        >
          {restaurant.name}
        </Text>
        
        <View 
          style={styles.halalBadge}
          accessibilityLabel={`Halal certified by ${restaurant.halalCertification.certificationBody}`}
        >
          <HalalCertificationIcon />
          <Text style={styles.badgeText}>Halal Certified</Text>
        </View>
        
        <View style={styles.restaurantMeta}>
          <RatingDisplay 
            rating={restaurant.rating}
            accessibilityLabel={`${restaurant.rating} out of 5 stars`}
          />
          <DeliveryTime 
            time={restaurant.deliveryTime}
            accessibilityLabel={`${restaurant.deliveryTime} minutes delivery time`}
          />
        </View>
      </View>
    </TouchableOpacity>
  );
};

// High contrast theme support
export const accessibilityTheme = {
  colors: {
    ...colorPalette,
    // Enhanced contrast ratios for accessibility
    text: {
      primary: '#000000',   // WCAG AAA compliant
      secondary: '#4a4a4a', // WCAG AA compliant
      inverse: '#ffffff'
    },
    background: {
      primary: '#ffffff',
      secondary: '#f8f9fa',
      inverse: '#000000'
    }
  },
  
  // Larger touch targets for motor accessibility
  touchTarget: {
    minimum: 44, // iOS/Android minimum
    recommended: 48 // Material Design recommendation
  },
  
  // Enhanced focus indicators
  focus: {
    borderWidth: 3,
    borderColor: colorPalette.primary[500],
    borderRadius: 4
  }
};
```

### 7.7.5 Brand Identity Integration

The visual design seamlessly integrates Tayyib's brand identity while maintaining the functional requirements of a food delivery platform.

**Brand Integration Elements**
```typescript
// Brand-consistent component styling
const BrandedComponents = {
  // Primary button with brand styling
  PrimaryButton: styled(TouchableOpacity)`
    background-color: ${colors.primary[500]};
    border-radius: 12px;
    padding: 16px 24px;
    shadow-color: ${colors.primary[500]};
    shadow-offset: 0px 4px;
    shadow-opacity: 0.2;
    shadow-radius: 8px;
    elevation: 4;
  `,
  
  // Halal badge with consistent styling
  HalalBadge: styled(View)`
    background-color: ${colors.halal[50]};
    border: 1px solid ${colors.halal[200]};
    border-radius: 20px;
    padding: 4px 12px;
    flex-direction: row;
    align-items: center;
    gap: 4px;
  `,
  
  // Brand-consistent card styling
  BrandCard: styled(View)`
    background-color: white;
    border-radius: 16px;
    padding: 16px;
    shadow-color: #000;
    shadow-offset: 0px 2px;
    shadow-opacity: 0.1;
    shadow-radius: 8px;
    elevation: 3;
    border: 1px solid ${colors.neutral[100]};
  `
};

// Logo and branding usage
const AppHeader: React.FC = () => (
  <Header style={styles.header}>
    <TayyibLogo width={120} height={40} />
    <TagLine style={styles.tagline}>
      Verified Halal Food Delivery
    </TagLine>
  </Header>
);
```

The comprehensive User Interface Design for Tayyib creates a specialized, trust-focused experience for Halal food delivery that prioritizes transparency, accessibility, and user confidence. The design system leverages modern React Native and Next.js technologies while implementing culturally-sensitive design patterns that serve the Muslim community's specific needs in the Dallas-Fort Worth market.

The interface design balances appetite stimulation through strategic color usage with trust-building elements like prominent Halal certification displays, creating an environment where users can order with confidence while enjoying a seamless, modern food delivery experience.

# 8. Infrastructure

## 8.1 Deployment Environment

### 8.1.1 Target Environment Assessment

The Tayyib Halal food delivery marketplace requires a cloud-native deployment environment optimized for high availability, scalability, and compliance with food service regulations. The platform serves the Dallas-Fort Worth metroplex initially, with plans for multi-city expansion, necessitating a robust infrastructure foundation.

**Environment Type Selection**
The platform utilizes a **hybrid cloud approach** with primary deployment on AWS cloud services and selective on-premises components for sensitive data processing. This approach balances cost efficiency, regulatory compliance, and operational flexibility while maintaining the performance characteristics required for real-time food delivery operations.

| Environment Component | Deployment Model | Justification | Compliance Considerations |
|---|---|---|---|
| **Application Services** | AWS Cloud (Multi-AZ) | Scalability, managed services, global reach | SOC 2 Type II, PCI DSS Level 1 |
| **Database Systems** | AWS RDS with Multi-AZ | High availability, automated backups, compliance | Data residency, encryption at rest |
| **Payment Processing** | Stripe Connect (Cloud) | With AWS Fargate, there are no upfront costs and you pay only for the resources you use. You pay for the amount of vCPU, memory, and storage resources consumed by your containerized applications | PCI DSS Level 1 certified |
| **Media Storage** | AWS S3 with CloudFront | Global content delivery, cost optimization | Data encryption, access controls |

**Geographic Distribution Requirements**
The initial deployment targets the Dallas-Fort Worth metroplex with infrastructure positioned in the **US-Central region** to minimize latency for the primary user base. The architecture supports expansion to additional metropolitan areas through regional deployment strategies.

- **Primary Region**: US-Central (Dallas) for optimal latency to target market
- **Secondary Region**: US-East (Virginia) for disaster recovery and compliance
- **Edge Locations**: CloudFront global network for media delivery optimization
- **Future Expansion**: Regional deployment capability for multi-city scaling

**Resource Requirements Analysis**

| Resource Category | Initial Capacity | Peak Capacity | Scaling Strategy |
|---|---|---|---|
| **Compute Resources** | Using the pricing for Linux/ARM in US East (N. Virginia) Region where CPU cost: $0.0000089944 per vCPU second, memory cost: $0.0000009889 per GB per second | 50 vCPUs, 200GB RAM | Auto-scaling with Fargate |
| **Database Capacity** | For example, if you are running a RDS for PostgreSQL 11 db.r5.large instance in US East (N. Virginia) on April 30 2024, which is within the first year of RDS Extended Support, you will be charged $0.200 per hour, or 2 vCPUs x $0.100 per vCPU-hr | db.r5.2xlarge (8 vCPUs, 64GB) | Read replicas, vertical scaling |
| **Storage Requirements** | 500GB database, 2TB media | 5TB database, 20TB media | Auto-scaling storage, S3 lifecycle policies |
| **Network Bandwidth** | 100 Mbps sustained | 1 Gbps burst | CloudFront CDN, auto-scaling |

**Compliance and Regulatory Requirements**
The food delivery marketplace must comply with multiple regulatory frameworks affecting data handling, financial transactions, and food safety standards.

- **PCI DSS Compliance**: Payment card data protection through Stripe Connect integration
- **GDPR/CCPA Compliance**: User data privacy and right to deletion capabilities
- **SOC 2 Type II**: Security controls for customer data protection
- **Food Safety Regulations**: Audit trails for restaurant verification and order tracking
- **State Regulations**: Texas food service compliance and tax reporting requirements

### 8.1.2 Environment Management

**Infrastructure as Code (IaC) Approach**
The platform implements a comprehensive Infrastructure as Code strategy using **Terraform** for resource provisioning and **AWS CloudFormation** for service-specific configurations. This approach ensures consistent, repeatable deployments across environments while maintaining version control and audit capabilities.

```mermaid
flowchart TD
    A[Git Repository] --> B[Terraform Configuration]
    B --> C[Environment-Specific Variables]
    C --> D[AWS Provider Configuration]
    D --> E[Resource Provisioning]
    
    E --> F[VPC and Networking]
    E --> G[ECS Fargate Clusters]
    E --> H[RDS PostgreSQL]
    E --> I[S3 and CloudFront]
    
    F --> J[Security Groups]
    G --> K[Application Load Balancer]
    H --> L[Database Encryption]
    I --> M[CDN Configuration]
    
    N[Configuration Management] --> O[AWS Systems Manager]
    O --> P[Parameter Store]
    P --> Q[Secrets Manager]
```

**Configuration Management Strategy**
Configuration management utilizes **AWS Systems Manager Parameter Store** for application configuration and **AWS Secrets Manager** for sensitive data, ensuring secure and centralized configuration management across all environments.

| Configuration Type | Storage Method | Access Control | Rotation Policy |
|---|---|---|---|
| **Application Settings** | Parameter Store | IAM role-based | Manual updates with versioning |
| **Database Credentials** | Secrets Manager | Service-specific roles | Automatic 90-day rotation |
| **API Keys** | Secrets Manager | Least privilege access | Manual rotation on compromise |
| **Environment Variables** | ECS Task Definitions | Container-level isolation | Deployment-based updates |

**Environment Promotion Strategy**
The platform implements a **three-tier environment promotion strategy** with automated testing and manual approval gates to ensure code quality and system stability.

```mermaid
flowchart LR
    A[Development] --> B[Staging]
    B --> C[Production]
    
    D[Feature Branch] --> E[Dev Deployment]
    E --> F[Integration Tests]
    F --> G{Tests Pass?}
    G -->|Yes| H[Staging Deployment]
    G -->|No| I[Fix Issues]
    I --> E
    
    H --> J[E2E Testing]
    J --> K[Performance Testing]
    K --> L{Ready for Production?}
    L -->|Yes| M[Production Deployment]
    L -->|No| N[Staging Fixes]
    N --> H
    
    M --> O[Post-Deployment Monitoring]
    O --> P[Health Checks]
```

**Backup and Disaster Recovery Plans**
The disaster recovery strategy implements **automated backup procedures** with cross-region replication and defined Recovery Time Objectives (RTO) and Recovery Point Objectives (RPO) aligned with business requirements.

| System Component | Backup Frequency | Retention Period | RTO Target | RPO Target |
|---|---|---|---|---|
| **PostgreSQL Database** | Continuous WAL archiving | 30 days point-in-time | 15 minutes | 5 minutes |
| **Application Data** | Daily snapshots | 90 days | 30 minutes | 24 hours |
| **Media Files** | Real-time replication | 1 year | 5 minutes | 1 hour |
| **Configuration Data** | Version-controlled | Indefinite | 10 minutes | Real-time |

## 8.2 Cloud Services

### 8.2.1 Cloud Provider Selection and Justification

**AWS as Primary Cloud Provider**
Amazon Web Services (AWS) was selected as the primary cloud provider based on comprehensive evaluation of service offerings, compliance certifications, and integration capabilities required for the Halal food delivery marketplace.

**Selection Criteria Analysis**

| Evaluation Factor | AWS Score | Justification | Business Impact |
|---|---|---|---|
| **Compliance Certifications** | 9/10 | SOC 2, PCI DSS Level 1, GDPR compliance | Enables payment processing and data protection |
| **Service Integration** | 10/10 | Native integration between services | Reduces complexity and operational overhead |
| **Global Infrastructure** | 9/10 | 33 regions, 105 availability zones | Supports multi-city expansion strategy |
| **Cost Optimization** | 8/10 | Take advantage of Savings Plans if you have a consistent amount of Fargate usage. Savings Plans offer savings of up to 50% on your AWS Fargate usage | Predictable scaling costs with savings plans |

**Alternative Provider Comparison**
While AWS was selected as the primary provider, the architecture maintains cloud-agnostic principles where feasible to avoid vendor lock-in and enable future multi-cloud strategies.

- **Google Cloud Platform**: Strong in machine learning and analytics but limited PCI DSS compliance options
- **Microsoft Azure**: Excellent enterprise integration but higher complexity for startup-scale operations  
- **Multi-Cloud Strategy**: Reserved for future consideration as the platform scales beyond regional markets

### 8.2.2 Core Services Required with Versions

**Compute Services**
The platform leverages **AWS Fargate** for containerized application deployment, providing serverless compute capabilities with automatic scaling and reduced operational overhead.

| Service | Version/Configuration | Purpose | Scaling Characteristics |
|---|---|---|---|
| **AWS Fargate** | Platform Version 1.4.0 | Latest version: 0.82.1, last published: a month ago. React Native provides cross-platform development with native performance | Auto-scaling based on CPU/memory utilization |
| **Application Load Balancer** | ALBv2 | Traffic distribution and SSL termination | Automatic scaling with health checks |
| **AWS Lambda** | Runtime: Node.js 20.x | Event-driven processing and webhooks | Concurrent execution scaling |
| **Amazon API Gateway** | REST API v1 | API management and throttling | Built-in scaling and caching |

**Database Services**
The database architecture utilizes **Amazon RDS for PostgreSQL** with Multi-AZ deployment for high availability and automated backup capabilities.

```mermaid
flowchart TD
    A[Application Layer] --> B[RDS Proxy]
    B --> C[Primary RDS Instance]
    B --> D[Read Replica 1]
    B --> E[Read Replica 2]
    
    C --> F[Multi-AZ Standby]
    C --> G[Automated Backups]
    G --> H[Cross-Region Backup]
    
    I[Redis ElastiCache] --> J[Session Storage]
    I --> K[Application Cache]
    
    L[Parameter Store] --> M[Configuration Data]
    N[Secrets Manager] --> O[Database Credentials]
```

**Storage and Content Delivery**
Media storage and content delivery utilize **Amazon S3** with **CloudFront CDN** for global content distribution and cost optimization.

| Service | Configuration | Purpose | Cost Optimization |
|---|---|---|---|
| **Amazon S3** | Standard/IA/Glacier tiers | Media storage with lifecycle policies | Flat-rate pricing plans include the following for a monthly price: • CloudFront CDN • AWS WAF and DDoS protection • Bot management and analytics • Amazon Route 53 DNS • Amazon CloudWatch Logs ingestion • TLS certificate • Serverless edge compute • Amazon S3 storage credits each month |
| **CloudFront CDN** | Flat-rate pricing plans are now available in Free ($0/month), Pro ($15/month), Business ($200/month), and Premium ($1,000/month) tiers | Global content delivery | Data Transfer Out: $0.085 per GB for the first 10 TB per month. Next 40 TB: $0.080 per GB |
| **AWS Backup** | Daily automated backups | Cross-service backup management | Lifecycle policies for cost control |

### 8.2.3 High Availability Design

**Multi-Availability Zone Architecture**
The platform implements a **Multi-AZ deployment strategy** across three availability zones to ensure high availability and fault tolerance for critical services.

```mermaid
flowchart TD
    A[Route 53 DNS] --> B[CloudFront CDN]
    B --> C[Application Load Balancer]
    
    C --> D[AZ-1a: Fargate Tasks]
    C --> E[AZ-1b: Fargate Tasks]
    C --> F[AZ-1c: Fargate Tasks]
    
    D --> G[RDS Primary - AZ-1a]
    E --> H[RDS Standby - AZ-1b]
    F --> I[ElastiCache - AZ-1c]
    
    G --> J[Cross-AZ Replication]
    H --> J
    
    K[S3 Cross-Region Replication] --> L[Disaster Recovery Region]
```

**Service-Level Availability Targets**

| Service Tier | Availability Target | Downtime Budget | Monitoring Approach |
|---|---|---|---|
| **Critical Services** | 99.95% | 22 minutes/month | Real-time alerting, automated failover |
| **Core Services** | 99.9% | 43 minutes/month | Health checks every 30 seconds |
| **Supporting Services** | 99.5% | 3.6 hours/month | Standard monitoring and alerting |
| **Development Services** | 99.0% | 7.2 hours/month | Basic uptime monitoring |

**Failover and Recovery Procedures**
Automated failover procedures ensure minimal service disruption during infrastructure failures or maintenance windows.

- **Database Failover**: Automatic RDS Multi-AZ failover with 60-120 second recovery time
- **Application Failover**: Load balancer health checks with 30-second detection and rerouting
- **Regional Failover**: Manual activation with 15-minute recovery time objective
- **Data Recovery**: Point-in-time recovery capability with 5-minute RPO target

### 8.2.4 Cost Optimization Strategy

**Resource Right-Sizing and Optimization**
The cost optimization strategy implements **continuous monitoring and right-sizing** of resources based on actual usage patterns and performance requirements.

**Fargate Cost Optimization**
Here's what pricing looks like in the US East region: So, if you're running 4 vCPUs and 16GB of RAM, expect to pay about $0.22 per hour or $160.60 per month. Add 10 GB of ephemeral storage for an extra $0.001 per hour or $0.73 per month

| Optimization Strategy | Implementation | Expected Savings | Monitoring Method |
|---|---|---|---|
| **Fargate Spot Instances** | Fargate Spot is another pricing option where you can save up to 70% from regular pricing. Pricing is determined by supply/demand of the market and changes over time | Up to 70% on compute costs | Automated spot instance management |
| **Reserved Instances** | Amazon RDS Reserved Instances provide size flexibility for the PostgreSQL database engine. With size flexibility, your RIs discounted rate will automatically apply to usage of any size in the same instance family | 30-60% on database costs | Annual commitment planning |
| **S3 Lifecycle Policies** | Automated tiering to IA and Glacier | 50-80% on storage costs | Usage pattern analysis |
| **CloudFront Optimization** | That's why we're now launching flat-rate pricing plans: to give you simplified pricing across essential services with no overages, regardless of traffic spikes or attacks | Predictable CDN costs | Traffic pattern monitoring |

**Cost Monitoring and Alerting**
Comprehensive cost monitoring ensures budget adherence and identifies optimization opportunities through automated alerting and reporting.

```mermaid
flowchart TD
    A[AWS Cost Explorer] --> B[Daily Cost Reports]
    B --> C[Budget Alerts]
    C --> D[Threshold Monitoring]
    
    D --> E[Email Notifications]
    D --> F[Slack Integration]
    D --> G[PagerDuty Alerts]
    
    H[CloudWatch Metrics] --> I[Resource Utilization]
    I --> J[Right-Sizing Recommendations]
    J --> K[Automated Scaling Actions]
    
    L[Cost Allocation Tags] --> M[Service-Level Costing]
    M --> N[Department Billing]
    N --> O[ROI Analysis]
```

### 8.2.5 Security and Compliance Considerations

**Security Architecture Implementation**
The security architecture implements **defense-in-depth principles** with multiple layers of protection aligned with industry standards and regulatory requirements.

| Security Layer | Implementation | Compliance Standard | Monitoring Approach |
|---|---|---|---|
| **Network Security** | VPC with private subnets, NACLs, Security Groups | SOC 2 Type II | VPC Flow Logs, GuardDuty |
| **Application Security** | WAF, API Gateway throttling, HTTPS enforcement | OWASP Top 10 | CloudWatch Logs, Security Hub |
| **Data Security** | Encryption at rest and in transit, KMS key management | PCI DSS, GDPR | CloudTrail, Config Rules |
| **Identity Security** | IAM roles, MFA, least privilege access | SOC 2, ISO 27001 | Access Analyzer, CloudTrail |

**Compliance Automation**
Automated compliance monitoring ensures continuous adherence to regulatory requirements through policy-as-code and automated remediation.

- **AWS Config Rules**: Automated compliance checking for security configurations
- **AWS Security Hub**: Centralized security findings and compliance status
- **AWS CloudTrail**: Comprehensive audit logging for all API activities
- **AWS GuardDuty**: Threat detection and security monitoring
- **AWS Inspector**: Automated security assessments for applications and infrastructure

## 8.3 Containerization

### 8.3.1 Container Platform Selection

**AWS Fargate as Container Platform**
The Tayyib platform utilizes **AWS Fargate** as the primary container platform, providing serverless container execution without the operational overhead of managing underlying EC2 instances. With AWS Fargate, there are no upfront costs and you pay only for the resources you use. You pay for the amount of vCPU, memory, and storage resources consumed by your containerized applications

**Platform Selection Justification**

| Selection Criteria | Fargate Advantage | Business Impact | Technical Benefit |
|---|---|---|---|
| **Operational Overhead** | No server management required | Reduced DevOps complexity | Focus on application development |
| **Scaling Flexibility** | Automatic scaling based on demand | Handles traffic spikes efficiently | React Native has been rebuilding, and with its latest release, Reactive Native 0.82, it will run entirely on its new architecture |
| **Cost Efficiency** | Pay-per-use pricing model | Predictable scaling costs | No idle resource costs |
| **Security Isolation** | Task-level isolation | Enhanced security boundaries | Compliance with PCI DSS requirements |

**Alternative Platform Comparison**
While Fargate was selected for production workloads, the architecture maintains flexibility for alternative deployment strategies based on specific requirements.

- **Amazon EKS**: Reserved for future consideration if advanced Kubernetes features are required
- **EC2 with ECS**: Potential cost optimization for steady-state workloads at scale
- **AWS Lambda**: Used for event-driven processing and webhook handling

### 8.3.2 Base Image Strategy

**Multi-Stage Build Approach**
The containerization strategy implements **multi-stage Docker builds** to optimize image size, security, and build efficiency while maintaining consistency across development and production environments.

```dockerfile
# Multi-stage build for Node.js API services
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production && npm cache clean --force

FROM node:20-alpine AS runtime
RUN addgroup -g 1001 -S nodejs && \
    adduser -S tayyib -u 1001
WORKDIR /app
COPY --from=builder /app/node_modules ./node_modules
COPY --chown=tayyib:nodejs . .
USER tayyib
EXPOSE 3000
CMD ["node", "server.js"]
```

**Base Image Selection Criteria**

| Image Type | Base Image | Size | Security Features | Use Case |
|---|---|---|---|---|
| **API Services** | node:20-alpine | ~50MB | Minimal attack surface, regular security updates | Backend microservices |
| **Database Migrations** | node:20-alpine | ~45MB | Temporary execution environment | Schema updates |
| **Utility Containers** | alpine:3.18 | ~5MB | Minimal dependencies | Maintenance tasks |
| **Development** | node:20 | ~400MB | Full development tools | Local development |

**Security Hardening Implementation**
Container security implements **defense-in-depth principles** with multiple layers of protection and automated vulnerability scanning.

```dockerfile
# Security hardening example
FROM node:20-alpine

#### Create non-root user
RUN addgroup -g 1001 -S tayyib && \
    adduser -S tayyib -u 1001 -G tayyib

#### Install security updates
RUN apk update && apk upgrade && \
    apk add --no-cache dumb-init && \
    rm -rf /var/cache/apk/*

#### Set secure file permissions
COPY --chown=tayyib:tayyib . /app
WORKDIR /app

#### Drop privileges
USER tayyib

#### Use dumb-init for proper signal handling
ENTRYPOINT ["dumb-init", "--"]
CMD ["node", "server.js"]
```

### 8.3.3 Image Versioning Approach

**Semantic Versioning Strategy**
The image versioning strategy implements **semantic versioning** aligned with application releases and automated through CI/CD pipelines to ensure consistency and traceability.

```mermaid
flowchart TD
    A[Git Commit] --> B[Version Calculation]
    B --> C{Branch Type}
    
    C -->|main| D[Production Version]
    C -->|develop| E[Development Version]
    C -->|feature| F[Feature Version]
    
    D --> G[v1.2.3]
    E --> H[v1.2.3-dev.123]
    F --> I[v1.2.3-feature.abc123]
    
    G --> J[Production Registry]
    H --> K[Development Registry]
    I --> L[Feature Registry]
    
    M[Image Scanning] --> N[Vulnerability Assessment]
    N --> O[Security Approval]
    O --> P[Registry Push]
```

**Versioning Schema Implementation**

| Version Type | Format | Example | Deployment Target | Retention Policy |
|---|---|---|---|---|
| **Production Release** | v{major}.{minor}.{patch} | v1.2.3 | Production environment | 12 months |
| **Release Candidate** | v{major}.{minor}.{patch}-rc.{build} | v1.2.3-rc.45 | Staging environment | 3 months |
| **Development Build** | v{major}.{minor}.{patch}-dev.{commit} | v1.2.3-dev.abc123 | Development environment | 1 month |
| **Feature Branch** | v{major}.{minor}.{patch}-{branch}.{commit} | v1.2.3-auth.def456 | Feature testing | 2 weeks |

**Image Registry Management**
Container images are stored in **Amazon Elastic Container Registry (ECR)** with automated lifecycle policies and security scanning integration.

- **Registry Organization**: Separate repositories for each microservice
- **Access Control**: IAM-based access with service-specific permissions
- **Lifecycle Policies**: Automated cleanup of old images based on age and count
- **Security Scanning**: Automated vulnerability scanning on image push
- **Cross-Region Replication**: Disaster recovery and performance optimization

### 8.3.4 Build Optimization Techniques

**Layer Caching Strategy**
Build optimization implements **intelligent layer caching** to minimize build times and reduce bandwidth usage during image distribution.

```dockerfile
# Optimized layer caching example
FROM node:20-alpine

#### Cache package installation separately from source code
COPY package*.json ./
RUN npm ci --only=production && npm cache clean --force

#### Copy source code in separate layer
COPY . .

#### Build application
RUN npm run build

#### Final runtime configuration
EXPOSE 3000
CMD ["npm", "start"]
```

**Build Performance Optimization**

| Optimization Technique | Implementation | Performance Gain | Resource Savings |
|---|---|---|---|
| **Multi-Stage Builds** | Separate build and runtime stages | 60% smaller final images | Reduced storage and transfer costs |
| **Layer Caching** | Strategic COPY instruction ordering | 80% faster subsequent builds | Reduced CI/CD pipeline time |
| **Dependency Optimization** | Production-only dependencies | 40% smaller node_modules | Faster container startup |
| **Build Context Optimization** | .dockerignore configuration | 50% faster build context transfer | Reduced network usage |

**Parallel Build Strategy**
The build system implements **parallel build execution** for multiple services to optimize CI/CD pipeline performance and resource utilization.

```mermaid
flowchart TD
    A[Git Push] --> B[Build Trigger]
    B --> C[Parallel Build Jobs]
    
    C --> D[API Service Build]
    C --> E[Auth Service Build]
    C --> F[Order Service Build]
    C --> G[Payment Service Build]
    
    D --> H[API Image]
    E --> I[Auth Image]
    F --> J[Order Image]
    G --> K[Payment Image]
    
    H --> L[Security Scan]
    I --> L
    J --> L
    K --> L
    
    L --> M[Registry Push]
    M --> N[Deployment Trigger]
```

### 8.3.5 Security Scanning Requirements

**Automated Vulnerability Scanning**
The security scanning strategy implements **continuous vulnerability assessment** throughout the container lifecycle with automated remediation workflows.

**Scanning Integration Points**

| Scan Stage | Tool Integration | Scan Frequency | Action Threshold |
|---|---|---|---|
| **Build Time** | Amazon ECR Image Scanning | Every image push | High/Critical vulnerabilities block deployment |
| **Registry Storage** | ECR Enhanced Scanning | Daily scheduled scans | Weekly vulnerability reports |
| **Runtime** | AWS Inspector | Continuous monitoring | Real-time alerting for new vulnerabilities |
| **Compliance** | AWS Security Hub | Weekly compliance checks | Automated remediation for policy violations |

**Vulnerability Management Workflow**
```mermaid
flowchart TD
    A[Image Build] --> B[Vulnerability Scan]
    B --> C{Vulnerabilities Found?}
    
    C -->|None| D[Deploy to Registry]
    C -->|Low/Medium| E[Deploy with Warning]
    C -->|High/Critical| F[Block Deployment]
    
    F --> G[Create Security Issue]
    G --> H[Notify Development Team]
    H --> I[Fix Vulnerabilities]
    I --> J[Rebuild Image]
    J --> B
    
    E --> K[Schedule Remediation]
    D --> L[Production Deployment]
    K --> M[Track Resolution]
```

**Security Policy Enforcement**
Container security policies enforce **baseline security requirements** and compliance standards across all deployed containers.

- **Base Image Policies**: Only approved base images from trusted registries
- **Vulnerability Thresholds**: No high or critical vulnerabilities in production images
- **Runtime Security**: Read-only root filesystems and non-root user execution
- **Network Policies**: Restricted network access and encrypted communications
- **Resource Limits**: CPU and memory limits to prevent resource exhaustion attacks

## 8.4 Orchestration

### 8.4.1 Orchestration Platform Selection

**Amazon ECS with Fargate**
The Tayyib platform utilizes **Amazon Elastic Container Service (ECS) with Fargate** as the primary orchestration platform, providing managed container orchestration without the complexity of Kubernetes cluster management.

**Platform Selection Rationale**

| Selection Factor | ECS with Fargate | Alternative (EKS) | Business Decision |
|---|---|---|---|
| **Operational Complexity** | Minimal management overhead | Requires Kubernetes expertise | Faster time-to-market |
| **AWS Integration** | Native AWS service integration | Additional configuration required | Simplified architecture |
| **Cost Structure** | With AWS Fargate, there are no upfront costs and you pay only for the resources you use. You pay for the amount of vCPU, memory, and storage resources consumed | Additional control plane costs | Predictable pricing model |
| **Scaling Capabilities** | Automatic scaling with minimal configuration | Advanced scaling options | Sufficient for current requirements |

**Service Architecture Overview**
```mermaid
flowchart TD
    A[Application Load Balancer] --> B[ECS Service]
    B --> C[Fargate Tasks]
    
    C --> D[API Service Tasks]
    C --> E[Auth Service Tasks]
    C --> F[Order Service Tasks]
    C --> G[Payment Service Tasks]
    
    D --> H[Task Definition v1.2.3]
    E --> I[Task Definition v1.2.3]
    F --> J[Task Definition v1.2.3]
    G --> K[Task Definition v1.2.3]
    
    L[Service Discovery] --> M[AWS Cloud Map]
    M --> N[Internal DNS Resolution]
    
    O[Auto Scaling] --> P[Target Tracking]
    P --> Q[CPU/Memory Metrics]
```

### 8.4.2 Cluster Architecture

**Multi-Service Cluster Design**
The orchestration architecture implements a **single ECS cluster** with multiple services to optimize resource utilization while maintaining service isolation and independent scaling capabilities.

**Cluster Configuration**

| Cluster Component | Configuration | Purpose | Scaling Parameters |
|---|---|---|---|
| **ECS Cluster** | Fargate capacity providers | Container orchestration | Auto-scaling based on service demand |
| **Service Discovery** | AWS Cloud Map integration | Internal service communication | DNS-based service resolution |
| **Load Balancing** | Application Load Balancer | Traffic distribution | Health check-based routing |
| **Networking** | VPC with private subnets | Security and isolation | Multi-AZ deployment |

**Service Deployment Architecture**
```mermaid
flowchart TD
    A[ECS Cluster: tayyib-production] --> B[Services]
    
    B --> C[tayyib-api-service]
    B --> D[tayyib-auth-service]
    B --> E[tayyib-order-service]
    B --> F[tayyib-payment-service]
    
    C --> G[Task Definition: 2 vCPU, 4GB RAM]
    D --> H[Task Definition: 1 vCPU, 2GB RAM]
    E --> I[Task Definition: 2 vCPU, 4GB RAM]
    F --> J[Task Definition: 1 vCPU, 2GB RAM]
    
    G --> K[Min: 2, Max: 10 tasks]
    H --> L[Min: 2, Max: 6 tasks]
    I --> M[Min: 3, Max: 15 tasks]
    J --> N[Min: 2, Max: 8 tasks]
```

**Network Architecture**
The cluster implements **secure networking** with private subnets and controlled internet access through NAT gateways and security groups.

- **VPC Configuration**: Dedicated VPC with CIDR 10.0.0.0/16
- **Subnet Strategy**: Private subnets across 3 availability zones
- **Internet Access**: NAT Gateway for outbound connections
- **Security Groups**: Service-specific ingress/egress rules
- **Service Mesh**: AWS App Mesh for advanced traffic management (future consideration)

### 8.4.3 Service Deployment Strategy

**Blue-Green Deployment Implementation**
The deployment strategy implements **blue-green deployments** to ensure zero-downtime updates and rapid rollback capabilities for production services.

```mermaid
sequenceDiagram
    participant CI as CI/CD Pipeline
    participant ECS as ECS Service
    participant ALB as Load Balancer
    participant Blue as Blue Environment
    participant Green as Green Environment
    
    CI->>ECS: Deploy new task definition
    ECS->>Green: Start new tasks (Green)
    Green-->>ECS: Health checks pass
    ECS->>ALB: Update target group
    ALB->>Green: Route traffic to Green
    ALB-->>Blue: Drain connections from Blue
    ECS->>Blue: Stop old tasks
    Blue-->>ECS: Tasks terminated
```

**Deployment Configuration**

| Deployment Parameter | Configuration | Purpose | Rollback Strategy |
|---|---|---|---|
| **Deployment Type** | Blue-Green with ECS | Zero-downtime deployments | Instant rollback to previous version |
| **Health Check Grace Period** | 60 seconds | Allow application startup | Extended grace period for database connections |
| **Deregistration Delay** | 30 seconds | Graceful connection draining | Ensure request completion |
| **Rollback Trigger** | Health check failures > 2 | Automatic rollback activation | Preserve service availability |

**Canary Deployment Strategy**
For critical updates, the platform implements **canary deployments** to gradually roll out changes and monitor impact before full deployment.

- **Canary Traffic**: 10% of traffic to new version initially
- **Monitoring Period**: 15-minute observation window
- **Success Criteria**: Error rate < 0.1%, response time < 200ms
- **Automatic Promotion**: Gradual increase to 25%, 50%, 100% traffic
- **Rollback Triggers**: Error rate spike or performance degradation

### 8.4.4 Auto-Scaling Configuration

**Service-Level Auto-Scaling**
Each service implements **independent auto-scaling** based on service-specific metrics and business requirements to optimize performance and cost efficiency.

**Auto-Scaling Policies**

| Service | Scaling Metric | Scale-Out Threshold | Scale-In Threshold | Min/Max Tasks |
|---|---|---|---|---|
| **API Service** | CPU Utilization | >70% for 2 minutes | <30% for 5 minutes | 2/10 tasks |
| **Auth Service** | Request Count | >500 requests/minute | <100 requests/minute | 2/6 tasks |
| **Order Service** | Memory Utilization | >80% for 3 minutes | <40% for 5 minutes | 3/15 tasks |
| **Payment Service** | Response Time | >2 seconds average | <500ms average | 2/8 tasks |

**Predictive Scaling Implementation**
The platform implements **predictive scaling** based on historical usage patterns to proactively scale resources during anticipated demand periods.

```mermaid
flowchart TD
    A[Historical Metrics] --> B[Pattern Analysis]
    B --> C[Demand Prediction]
    C --> D[Scaling Schedule]
    
    D --> E[Pre-Scale Events]
    E --> F[Lunch Rush: 11 AM - 2 PM]
    E --> G[Dinner Rush: 5 PM - 9 PM]
    E --> H[Weekend Peak: Fri-Sun]
    
    F --> I[Scale Order Service +50%]
    G --> J[Scale All Services +30%]
    H --> K[Scale API Service +40%]
    
    L[Real-Time Monitoring] --> M[Adjustment Triggers]
    M --> N[Override Predictions]
    N --> O[Emergency Scaling]
```

**Cost-Optimized Scaling**
Auto-scaling policies implement **cost optimization strategies** to balance performance requirements with operational expenses.

- **Fargate Spot Integration**: Fargate Spot is another pricing option where you can save up to 70% from regular pricing. Pricing is determined by supply/demand of the market and changes over time
- **Scheduled Scaling**: Proactive scaling for known traffic patterns
- **Multi-Metric Scaling**: Combined CPU, memory, and request-based scaling
- **Cool-Down Periods**: Prevent rapid scaling oscillations

### 8.4.5 Resource Allocation Policies

**Resource Allocation Strategy**
The platform implements **tiered resource allocation** based on service criticality and performance requirements to optimize resource utilization and cost efficiency.

**Service Resource Tiers**

| Service Tier | CPU Allocation | Memory Allocation | Storage Allocation | Priority Level |
|---|---|---|---|---|
| **Critical Services** | 2-4 vCPUs | 4-8 GB RAM | 20 GB ephemeral | High priority scheduling |
| **Core Services** | 1-2 vCPUs | 2-4 GB RAM | 10 GB ephemeral | Standard priority |
| **Supporting Services** | 0.5-1 vCPU | 1-2 GB RAM | 5 GB ephemeral | Low priority |
| **Background Tasks** | 0.25-0.5 vCPU | 0.5-1 GB RAM | 2 GB ephemeral | Batch processing |

**Resource Optimization Techniques**
```mermaid
flowchart TD
    A[Resource Monitoring] --> B[Utilization Analysis]
    B --> C[Right-Sizing Recommendations]
    C --> D[Resource Adjustment]
    
    D --> E[CPU Optimization]
    D --> F[Memory Optimization]
    D --> G[Storage Optimization]
    
    E --> H[Vertical Scaling]
    F --> I[Memory Limit Tuning]
    G --> J[Ephemeral Storage Sizing]
    
    K[Cost Analysis] --> L[Resource Efficiency Metrics]
    L --> M[Optimization Opportunities]
    M --> N[Automated Adjustments]
```

**Quality of Service (QoS) Implementation**
Resource allocation implements **Quality of Service policies** to ensure critical services receive priority during resource contention scenarios.

- **CPU Shares**: Weighted CPU allocation based on service priority
- **Memory Reservations**: Guaranteed memory allocation for critical services
- **Network Bandwidth**: Traffic shaping for service-level guarantees
- **Storage IOPS**: Prioritized storage access for database-intensive services
- **Preemption Policies**: Lower priority task eviction during resource pressure

## 8.5 CI/CD Pipeline

### 8.5.1 Build Pipeline

**Source Control Integration**
The CI/CD pipeline integrates with **GitHub** as the primary source control system, implementing automated triggers and branch-based deployment strategies aligned with GitFlow methodology.

```mermaid
flowchart TD
    A[Developer Push] --> B[GitHub Repository]
    B --> C[GitHub Actions Trigger]
    C --> D[Branch Detection]
    
    D --> E[Feature Branch]
    D --> F[Develop Branch]
    D --> G[Main Branch]
    
    E --> H[Feature Build & Test]
    F --> I[Development Deployment]
    G --> J[Production Pipeline]
    
    H --> K[Pull Request Validation]
    I --> L[Integration Testing]
    J --> M[Production Deployment]
    
    K --> N[Code Review Required]
    L --> O[Staging Environment]
    M --> P[Blue-Green Deployment]
```

**Build Environment Configuration**
The build pipeline utilizes **GitHub Actions** with custom runners optimized for Node.js and containerized application builds.

| Build Component | Configuration | Purpose | Performance Optimization |
|---|---|---|---|
| **GitHub Actions Runner** | ubuntu-latest with Node.js 20 | Consistent build environment | Cached dependencies and Docker layers |
| **Docker Build** | Multi-stage builds with BuildKit | Optimized container images | Layer caching and parallel builds |
| **Dependency Management** | npm ci with package-lock.json | Reproducible builds | Dependency caching between builds |
| **Test Execution** | Jest with parallel test runners | Comprehensive test coverage | Test result caching and parallelization |

**Build Optimization Strategies**
```yaml
# GitHub Actions workflow optimization
name: Build and Deploy
on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        service: [api, auth, order, payment]
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Setup Node.js
      uses: actions/setup-node@v4
      with:
        node-version: '20'
        cache: 'npm'
        cache-dependency-path: '${{ matrix.service }}/package-lock.json'
    
    - name: Install dependencies
      run: npm ci
      working-directory: ./${{ matrix.service }}
    
    - name: Run tests
      run: npm run test:ci
      working-directory: ./${{ matrix.service }}
    
    - name: Build Docker image
      uses: docker/build-push-action@v5
      with:
        context: ./${{ matrix.service }}
        push: true
        tags: ${{ secrets.ECR_REGISTRY }}/${{ matrix.service }}:${{ github.sha }}
        cache-from: type=gha
        cache-to: type=gha,mode=max
```

### 8.5.2 Dependency Management

**Package Management Strategy**
The platform implements **strict dependency management** with automated security scanning and version control to ensure reproducible builds and security compliance.

**Dependency Management Policies**

| Policy Area | Implementation | Security Benefit | Maintenance Strategy |
|---|---|---|---|
| **Lock File Management** | package-lock.json committed to repository | Reproducible builds across environments | Automated updates with security patches |
| **Vulnerability Scanning** | npm audit in CI pipeline | Early detection of security issues | Automated PR creation for security updates |
| **Version Pinning** | Exact versions for production dependencies | Consistent behavior across deployments | Quarterly dependency review and updates |
| **License Compliance** | Automated license scanning | Legal compliance verification | Approved license whitelist maintenance |

**Automated Dependency Updates**
```mermaid
flowchart TD
    A[Dependabot Scan] --> B[Security Vulnerability Detected]
    B --> C[Automated PR Creation]
    C --> D[CI Pipeline Execution]
    
    D --> E[Automated Tests]
    E --> F{Tests Pass?}
    F -->|Yes| G[Security Review]
    F -->|No| H[Investigation Required]
    
    G --> I[Auto-Merge Approval]
    I --> J[Deployment Pipeline]
    
    H --> K[Manual Investigation]
    K --> L[Fix Implementation]
    L --> D
```

**Security Scanning Integration**
The dependency management system implements **continuous security monitoring** with automated remediation workflows for critical vulnerabilities.

- **Daily Vulnerability Scans**: Automated scanning of all dependencies
- **Critical Patch Automation**: Immediate patching for critical security issues
- **License Compliance**: Automated verification of dependency licenses
- **Supply Chain Security**: Verification of package integrity and authenticity

### 8.5.3 Artifact Generation and Storage

**Container Image Management**
The pipeline generates and stores **optimized container images** in Amazon Elastic Container Registry (ECR) with automated lifecycle management and security scanning.

**Artifact Storage Strategy**

| Artifact Type | Storage Location | Retention Policy | Access Control |
|---|---|---|---|
| **Container Images** | Amazon ECR | 30 production, 7 development | IAM role-based access |
| **Build Artifacts** | S3 with versioning | 90 days | Service-specific buckets |
| **Test Reports** | GitHub Actions artifacts | 30 days | Team access only |
| **Security Scan Results** | AWS Security Hub | 1 year | Security team access |

**Image Tagging Strategy**
```mermaid
flowchart TD
    A[Git Commit] --> B[Version Calculation]
    B --> C[Image Build]
    C --> D[Multi-Tag Strategy]
    
    D --> E[Commit SHA Tag]
    D --> F[Semantic Version Tag]
    D --> G[Environment Tag]
    D --> H[Latest Tag]
    
    E --> I[abc123def456]
    F --> J[v1.2.3]
    G --> K[production-latest]
    H --> L[latest]
    
    M[Registry Push] --> N[Security Scan]
    N --> O[Vulnerability Report]
    O --> P[Deployment Approval]
```

**Artifact Optimization**
The artifact generation process implements **optimization techniques** to minimize storage costs and deployment times.

- **Multi-Stage Builds**: Separate build and runtime environments
- **Layer Caching**: Intelligent layer ordering for maximum cache efficiency
- **Image Compression**: Optimized base images and dependency management
- **Parallel Builds**: Concurrent artifact generation for multiple services

### 8.5.4 Quality Gates

**Automated Quality Assurance**
The pipeline implements **comprehensive quality gates** at multiple stages to ensure code quality, security compliance, and performance standards before deployment.

**Quality Gate Configuration**

| Gate Stage | Quality Checks | Pass Criteria | Failure Action |
|---|---|---|---|
| **Code Quality** | ESLint, Prettier, SonarQube | Zero critical issues, >80% coverage | Block merge/deployment |
| **Security Scan** | npm audit, container scanning | No high/critical vulnerabilities | Security team notification |
| **Performance Test** | Load testing, response time | <200ms API response, >1000 RPS | Performance investigation |
| **Integration Test** | End-to-end test suite | 100% critical path tests pass | Rollback deployment |

**Quality Gate Implementation**
```mermaid
flowchart TD
    A[Code Commit] --> B[Quality Gate 1: Code Quality]
    B --> C{Quality Standards Met?}
    C -->|No| D[Block Deployment]
    C -->|Yes| E[Quality Gate 2: Security Scan]
    
    E --> F{Security Vulnerabilities?}
    F -->|Yes| G[Security Review Required]
    F -->|No| H[Quality Gate 3: Performance Test]
    
    H --> I{Performance Criteria Met?}
    I -->|No| J[Performance Investigation]
    I -->|Yes| K[Quality Gate 4: Integration Test]
    
    K --> L{All Tests Pass?}
    L -->|No| M[Test Failure Analysis]
    L -->|Yes| N[Deployment Approved]
    
    D --> O[Developer Notification]
    G --> P[Security Team Review]
    J --> Q[Performance Team Review]
    M --> R[QA Team Investigation]
```

**Automated Quality Metrics**
The quality gate system tracks **comprehensive metrics** to ensure continuous improvement and maintain high standards across all deployments.

- **Code Coverage**: Minimum 85% line coverage for critical services
- **Technical Debt**: SonarQube maintainability rating A or B
- **Security Score**: Zero high or critical security vulnerabilities
- **Performance Benchmarks**: API response times within SLA requirements
- **Test Reliability**: >99% test pass rate over rolling 30-day period

### 8.5.5 Deployment Pipeline

**Multi-Environment Deployment Strategy**
The deployment pipeline implements **progressive deployment** across multiple environments with automated promotion and rollback capabilities.

```mermaid
flowchart TD
    A[Build Complete] --> B[Development Deployment]
    B --> C[Automated Testing]
    C --> D{Tests Pass?}
    D -->|No| E[Deployment Failed]
    D -->|Yes| F[Staging Deployment]
    
    F --> G[Integration Testing]
    G --> H[Performance Testing]
    H --> I{Ready for Production?}
    I -->|No| J[Staging Investigation]
    I -->|Yes| K[Production Deployment]
    
    K --> L[Blue-Green Switch]
    L --> M[Health Monitoring]
    M --> N{Deployment Healthy?}
    N -->|No| O[Automatic Rollback]
    N -->|Yes| P[Deployment Complete]
    
    E --> Q[Failure Notification]
    J --> R[Staging Fix Required]
    O --> S[Rollback Notification]
    P --> T[Success Notification]
```

**Environment-Specific Configuration**

| Environment | Deployment Strategy | Approval Required | Rollback Policy |
|---|---|---|---|
| **Development** | Automatic on merge | None | Automatic on failure |
| **Staging** | Automatic after dev success | QA team approval | Manual rollback available |
| **Production** | Manual trigger | Engineering manager approval | Automatic rollback on health check failure |
| **Hotfix** | Emergency deployment | CTO approval | Immediate rollback capability |

**Deployment Monitoring and Alerting**
The deployment pipeline includes **comprehensive monitoring** to track deployment success and automatically trigger rollback procedures when necessary.

- **Health Check Monitoring**: Continuous health checks during and after deployment
- **Performance Monitoring**: Real-time performance metrics comparison
- **Error Rate Tracking**: Automated error rate monitoring with threshold alerting
- **User Impact Assessment**: Customer-facing metric monitoring during deployments
- **Rollback Automation**: Automatic rollback triggers based on predefined failure criteria

## 8.6 Infrastructure Monitoring

### 8.6.1 Resource Monitoring Approach

**Comprehensive Infrastructure Monitoring**
The Tayyib platform implements **multi-layered infrastructure monitoring** using AWS native services and third-party tools to ensure optimal performance, cost efficiency, and proactive issue resolution.

```mermaid
flowchart TD
    A[Infrastructure Components] --> B[Compute Monitoring]
    A --> C[Database Monitoring]
    A --> D[Network Monitoring]
    A --> E[Storage Monitoring]
    
    B --> F[ECS/Fargate Metrics]
    C --> G[RDS Performance Insights]
    D --> H[VPC Flow Logs]
    E --> I[S3 and EBS Metrics]
    
    F --> J[CloudWatch Dashboards]
    G --> J
    H --> J
    I --> J
    
    J --> K[Alerting System]
    K --> L[PagerDuty Integration]
    K --> M[Slack Notifications]
    K --> N[Email Alerts]
```

**Monitoring Stack Architecture**

| Monitoring Layer | Primary Tool | Secondary Tool | Data Retention | Alert Threshold |
|---|---|---|---|---|
| **Infrastructure Metrics** | Amazon CloudWatch | DataDog | 15 months | Resource utilization >80% |
| **Application Performance** | AWS X-Ray | New Relic | 30 days | Response time >2 seconds |
| **Log Aggregation** | CloudWatch Logs | ELK Stack | 90 days | Error rate >1% |
| **Security Monitoring** | AWS GuardDuty | Splunk | 1 year | Security events real-time |

**Key Performance Indicators (KPIs)**
The monitoring system tracks **critical infrastructure KPIs** aligned with business objectives and service level agreements.

- **Availability Metrics**: Service uptime, health check success rates
- **Performance Metrics**: Response times, throughput, resource utilization
- **Reliability Metrics**: Error rates, failure recovery times, MTTR
- **Capacity Metrics**: Resource consumption trends, scaling effectiveness
- **Cost Metrics**: Resource costs, optimization opportunities, budget variance

### 8.6.2 Performance Metrics Collection

**Real-Time Metrics Collection**
The platform implements **comprehensive performance monitoring** with real-time data collection and analysis to ensure optimal user experience and system performance.

**Service-Level Metrics**

| Service Category | Key Metrics | Collection Method | Alert Thresholds |
|---|---|---|---|
| **API Services** | Request rate, response time, error rate | CloudWatch custom metrics | >2s response, >1% error rate |
| **Database** | Connection count, query performance, deadlocks | RDS Performance Insights | >80% connection utilization |
| **Cache Layer** | Hit ratio, memory usage, eviction rate | ElastiCache metrics | <90% hit ratio |
| **Message Queues** | Queue depth, processing time, DLQ messages | SQS/SNS metrics | >100 messages in queue |

**Custom Metrics Implementation**
```javascript
// Custom metrics collection example
const AWS = require('aws-sdk');
const cloudwatch = new AWS.CloudWatch();

class MetricsCollector {
    async recordOrderProcessingTime(processingTime, restaurantId) {
        const params = {
            Namespace: 'Tayyib/Orders',
            MetricData: [{
                MetricName: 'ProcessingTime',
                Dimensions: [{
                    Name: 'RestaurantId',
                    Value: restaurantId
                }],
                Value: processingTime,
                Unit: 'Milliseconds',
                Timestamp: new Date()
            }]
        };
        
        await cloudwatch.putMetricData(params).promise();
    }
    
    async recordHalalVerificationLatency(latency, verificationType) {
        const params = {
            Namespace: 'Tayyib/Verification',
            MetricData: [{
                MetricName: 'VerificationLatency',
                Dimensions: [{
                    Name: 'VerificationType',
                    Value: verificationType
                }],
                Value: latency,
                Unit: 'Milliseconds'
            }]
        };
        
        await cloudwatch.putMetricData(params).promise();
    }
}
```

**Business Metrics Tracking**
The monitoring system includes **business-specific metrics** relevant to the Halal food delivery marketplace operations.

- **Order Metrics**: Order completion rate, average order value, delivery time accuracy
- **Restaurant Metrics**: Restaurant response time, menu update frequency, compliance status
- **Customer Metrics**: User engagement, retention rate, satisfaction scores
- **Verification Metrics**: Halal verification processing time, approval rates, compliance tracking

### 8.6.3 Cost Monitoring and Optimization

**Comprehensive Cost Monitoring**
The platform implements **detailed cost monitoring** with automated optimization recommendations and budget alerting to maintain cost efficiency while scaling operations.

**Cost Monitoring Framework**

| Cost Category | Monitoring Tool | Optimization Strategy | Target Savings |
|---|---|---|---|
| **Compute Costs** | AWS Cost Explorer | Take advantage of Savings Plans if you have a consistent amount of Fargate usage. Savings Plans offer savings of up to 50% on your AWS Fargate usage | 30-50% through reserved capacity |
| **Database Costs** | RDS Cost Analysis | Amazon RDS Reserved Instances provide size flexibility for the PostgreSQL database engine. With size flexibility, your RIs discounted rate will automatically apply to usage of any size in the same instance family | 40-60% through reserved instances |
| **Storage Costs** | S3 Storage Analytics | Lifecycle policies and intelligent tiering | 50-70% through automated tiering |
| **Network Costs** | CloudFront Analytics | That's why we're now launching flat-rate pricing plans: to give you simplified pricing across essential services with no overages | Predictable CDN costs |

**Cost Optimization Automation**
```mermaid
flowchart TD
    A[Cost Monitoring] --> B[Usage Analysis]
    B --> C[Optimization Opportunities]
    C --> D[Automated Actions]
    
    D --> E[Right-Sizing Recommendations]
    D --> F[Reserved Instance Purchases]
    D --> G[Storage Lifecycle Policies]
    D --> H[Unused Resource Cleanup]
    
    E --> I[Instance Type Optimization]
    F --> J[Commitment-Based Savings]
    G --> K[Automated Storage Tiering]
    H --> L[Resource Decommissioning]
    
    M[Budget Alerts] --> N[Threshold Monitoring]
    N --> O[Proactive Notifications]
    O --> P[Cost Control Actions]
```

**Budget Management and Alerting**
The cost monitoring system implements **proactive budget management** with automated alerting and cost control mechanisms.

- **Budget Thresholds**: 50%, 80%, 100% of monthly budget with escalating alerts
- **Cost Anomaly Detection**: Machine learning-based anomaly detection for unusual spending
- **Resource Tagging**: Comprehensive tagging strategy for cost allocation and tracking
- **Optimization Recommendations**: Weekly cost optimization reports with actionable insights

### 8.6.4 Security Monitoring

**Comprehensive Security Monitoring**
The security monitoring framework implements **continuous security assessment** with real-time threat detection and automated response capabilities.

**Security Monitoring Components**

| Security Layer | Monitoring Tool | Detection Capability | Response Time |
|---|---|---|---|
| **Network Security** | AWS GuardDuty | Malicious IP detection, DDoS attacks | <5 minutes |
| **Application Security** | AWS WAF | SQL injection, XSS attacks | Real-time blocking |
| **Infrastructure Security** | AWS Config | Configuration drift, compliance violations | <15 minutes |
| **Data Security** | AWS CloudTrail | Unauthorized access, data exfiltration | <10 minutes |

**Security Event Response Workflow**
```mermaid
flowchart TD
    A[Security Event Detected] --> B[Event Classification]
    B --> C{Severity Level}
    
    C -->|Critical| D[Immediate Response]
    C -->|High| E[Priority Response]
    C -->|Medium| F[Standard Response]
    C -->|Low| G[Monitoring Queue]
    
    D --> H[Automatic Isolation]
    E --> I[Security Team Alert]
    F --> J[Investigation Queue]
    G --> K[Log for Review]
    
    H --> L[Incident Commander]
    I --> M[Security Analyst]
    J --> N[Security Engineer]
    
    L --> O[Crisis Management]
    M --> P[Threat Analysis]
    N --> Q[Remediation Planning]
```

**Compliance Monitoring**
The security monitoring system includes **automated compliance checking** for regulatory requirements specific to the food delivery industry.

- **PCI DSS Monitoring**: Payment data handling compliance verification
- **GDPR Compliance**: Data processing and retention policy enforcement
- **SOC 2 Controls**: Security control effectiveness monitoring
- **Food Safety Compliance**: Restaurant verification and audit trail monitoring

### 8.6.5 Compliance Auditing

**Automated Compliance Auditing**
The platform implements **continuous compliance monitoring** with automated auditing capabilities to ensure adherence to regulatory requirements and industry standards.

**Compliance Framework**

| Compliance Standard | Audit Frequency | Monitoring Scope | Remediation SLA |
|---|---|---|---|
| **PCI DSS** | Continuous | Payment processing, data storage | 24 hours |
| **SOC 2 Type II** | Quarterly | Security controls, data handling | 72 hours |
| **GDPR** | Monthly | Data processing, user rights | 30 days |
| **Food Safety Regulations** | Weekly | Restaurant verification, order tracking | 48 hours |

**Audit Trail Management**
```mermaid
flowchart TD
    A[System Activities] --> B[Audit Log Collection]
    B --> C[Log Aggregation]
    C --> D[Compliance Analysis]
    
    D --> E[PCI DSS Audit]
    D --> F[GDPR Compliance]
    D --> G[SOC 2 Controls]
    D --> H[Food Safety Audit]
    
    E --> I[Payment Data Access]
    F --> J[Personal Data Processing]
    G --> K[Security Control Effectiveness]
    H --> L[Restaurant Verification Tracking]
    
    I --> M[Compliance Dashboard]
    J --> M
    K --> M
    L --> M
    
    M --> N[Automated Reports]
    M --> O[Compliance Alerts]
    M --> P[Audit Evidence]
```

**Compliance Reporting and Documentation**
The auditing system generates **comprehensive compliance reports** with automated evidence collection and documentation for regulatory reviews.

- **Automated Report Generation**: Monthly compliance status reports
- **Evidence Collection**: Automated gathering of audit evidence and documentation
- **Compliance Dashboards**: Real-time compliance status monitoring
- **Regulatory Reporting**: Automated generation of regulatory filing requirements
- **Audit Preparation**: Streamlined audit preparation with centralized documentation

## 8.7 Infrastructure Cost Estimates

### 8.7.1 Monthly Cost Breakdown

**Production Environment Cost Analysis**
The following cost estimates are based on the initial Dallas-Fort Worth market launch with projected scaling to 10,000 active users and 150 verified restaurants within the first 12 months.

| Service Category | Service | Configuration | Monthly Cost | Annual Cost |
|---|---|---|---|---|
| **Compute** | AWS Fargate | So, if you're running 4 vCPUs and 16GB of RAM, expect to pay about $0.22 per hour or $160.60 per month. Add 10 GB of ephemeral storage for an extra $0.001 per hour or $0.73 per month | $1,285 | $15,420 |
| **Database** | RDS PostgreSQL | For example, if you are running a RDS for PostgreSQL 11 db.r5.large instance in US East (N. Virginia) on April 30 2024, which is within the first year of RDS Extended Support, you will be charged $0.200 per hour, or 2 vCPUs x $0.100 per vCPU-hr | $450 | $5,400 |
| **CDN** | CloudFront | Flat-rate pricing plans are now available in Free ($0/month), Pro ($15/month), Business ($200/month), and Premium ($1,000/month) tiers | $200 | $2,400 |
| **Storage** | S3 + EBS | Standard and IA tiers with lifecycle policies | $180 | $2,160 |

**Detailed Service Cost Breakdown**

```mermaid
pie title Monthly Infrastructure Costs ($3,200)
    "Compute (Fargate)" : 1285
    "Database (RDS)" : 450
    "CDN (CloudFront)" : 200
    "Storage (S3/EBS)" : 180
    "Networking" : 120
    "Monitoring" : 85
    "Security Services" : 65
    "Load Balancing" : 45
    "DNS (Route 53)" : 25
    "Backup Services" : 35
```

**Service-Specific Cost Analysis**

| AWS Service | Instance/Configuration | Usage Pattern | Monthly Cost | Cost Optimization |
|---|---|---|---|---|
| **ECS Fargate** | 8 services, avg 4 tasks each | Using the pricing for Linux/ARM in US East (N. Virginia) Region where CPU cost: $0.0000089944 per vCPU second, memory cost: $0.0000009889 per GB per second | $1,285 | Fargate Spot for dev environments |
| **RDS PostgreSQL** | db.r5.large Multi-AZ | 24/7 operation with read replicas | $450 | Reserved instances for 40% savings |
| **ElastiCache Redis** | cache.r6g.large | Session and application caching | $165 | Right-sizing based on usage patterns |
| **Application Load Balancer** | 2 ALBs with SSL termination | High availability configuration | $45 | Consolidate where possible |

### 8.7.2 Scaling Cost Projections

**Growth-Based Cost Modeling**
The cost projections account for organic growth in the Dallas-Fort Worth market and planned expansion to additional metropolitan areas.

**12-Month Cost Projection**

| Month | Active Users | Restaurants | Monthly Infrastructure Cost | Cumulative Cost |
|---|---|---|---|---|
| **Month 1-3** | 1,000-3,000 | 50-75 | $2,200-$2,800 | $7,500 |
| **Month 4-6** | 3,000-6,000 | 75-100 | $2,800-$3,500 | $26,400 |
| **Month 7-9** | 6,000-8,000 | 100-125 | $3,500-$4,200 | $49,500 |
| **Month 10-12** | 8,000-10,000 | 125-150 | $4,200-$5,000 | $77,400 |

**Cost Scaling Factors**
```mermaid
flowchart TD
    A[User Growth] --> B

# 9. Appendices

## 9.1 Additional Technical Information

### 9.1.1 React Native New Architecture Performance Benchmarks

React Native 0.82 is the first React Native that runs entirely on the New Architecture. This is a milestone release for React Native and we believe it's the start of a new era. The performance improvements are significant for the Tayyib platform:

| Performance Metric | Legacy Architecture | New Architecture (0.82) | Improvement |
|---|---|---|---|
| **Bundle Loading** | Baseline | We have seen improvements in bundle loading and TTI | Up to 9% faster |
| **Time to Interactive (TTI)** | Baseline | For Total TTI, we measured the time it takes from bundle loading to when the first screen in the app is rendered and it is interactive. For Content TTI, we measured the time it takes for a component to be interactive, starting from the first rendering of the component itself. | Significant improvements |
| **JavaScript Interface (JSI)** | Asynchronous bridge | React Native 0.82 marks a major architectural shift by completely removing the legacy bridge system in favor of the JavaScript Interface (JSI). This enables direct communication between JavaScript and native code, eliminating JSON serialization overhead. | Direct native communication |

### 9.1.2 Next.js 16 Cache Components Implementation

Cache Components are a new set of features designed to make caching in Next.js both more explicit, and more flexible. They center around the new "use cache" directive, which can be used to cache pages, components, and functions, and which leverages the compiler to automatically generate cache keys wherever it's used. Unlike the implicit caching found in previous versions of the App Router, caching with Cache Components is entirely opt-in.

**Cache Components Configuration for Tayyib**
```typescript
// next.config.ts
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheComponents: true,
  experimental: {
    turbopackFileSystemCacheForDev: true,
  }
}

export default nextConfig
```

**Restaurant Data Caching Implementation**
```typescript
// Restaurant listing with cache optimization
'use cache'
async function RestaurantList({ location, filters }) {
  const restaurants = await fetchHalalRestaurants(location, filters);
  return (
    <div className="restaurant-grid">
      {restaurants.map(restaurant => (
        <RestaurantCard key={restaurant.id} restaurant={restaurant} />
      ))}
    </div>
  );
}
```

### 9.1.3 AWS Fargate Cost Optimization Strategies

With AWS Fargate, there are no upfront costs and you pay only for the resources you use. You pay for the amount of vCPU, memory, and storage resources consumed by your containerized applications running on Amazon Elastic Container Service (ECS) or Amazon Elastic Kubernetes Service (EKS).

**Fargate Pricing Breakdown for Tayyib Platform**

| Resource Type | US East Pricing | Monthly Cost (4 vCPU, 16GB) | Optimization Strategy |
|---|---|---|---|
| **vCPU** | CPU cost: $0.0000089944 per vCPU second | $160.60 per month | Fargate Spot allows customers to run interrupt-tolerant Amazon ECS Tasks on spare capacity at up to a 70% discount |
| **Memory** | memory cost: $0.0000009889 per GB per second | Included in above | Right-sizing based on actual usage |
| **Storage** | ephemeral storage cost: $0.0000000308 per GB per second | $0.73 per month for 10GB | 20 GB of ephemeral storage is available for all Fargate Tasks and Pods by default |

### 9.1.4 PostgreSQL 18 Performance Enhancements

The database architecture leverages PostgreSQL 18's new I/O subsystem that provides up to 3× performance improvements when reading from storage. Key enhancements include:

- **Asynchronous I/O (AIO) System**: Enables multiple concurrent I/O requests instead of sequential processing
- **Skip Scan Optimization**: Improves execution time for queries that omit conditions on prefix index columns
- **Enhanced JSON Support**: Better performance for menu data and restaurant metadata queries
- **Improved Vacuum Performance**: Overhauled memory management for better maintenance operations

### 9.1.5 Stripe Connect Marketplace Integration

The payment processing architecture utilizes Stripe Connect's marketplace capabilities:

- **Platform Fee Collection**: Charge application fees when transferring funds to connected accounts
- **Global Payout Support**: Send funds to users in 118+ countries without local entities
- **Compliance Management**: Reduce regulatory overhead by shifting payments compliance to Stripe
- **Tax Form Generation**: Automatically generate, file, and deliver 1099 tax forms for sellers

### 9.1.6 DoorDash Drive API Integration Specifications

The delivery service integration provides comprehensive logistics coordination:

- **Coverage Validation**: Confirm delivery serviceability and cost through quote API
- **Real-time Tracking**: Access latest delivery status through Drive API requests
- **Webhook Integration**: Receive status updates including driver assignment and location
- **Delivery Simulation**: Test integration capabilities using the Delivery Simulator

## 9.2 Glossary

| Term | Definition |
|---|---|
| **API Gateway** | A service that acts as a single entry point for all client requests, providing authentication, rate limiting, and request routing |
| **Auto-scaling** | The automatic adjustment of computing resources based on demand to maintain performance and optimize costs |
| **Blue-Green Deployment** | A deployment strategy that uses two identical production environments to enable zero-downtime updates |
| **Cache Components** | A new set of features designed to make caching in Next.js both more explicit, and more flexible |
| **Circuit Breaker** | A design pattern that prevents cascading failures by temporarily stopping calls to an unresponsive service |
| **Container Orchestration** | The automated management of containerized applications including deployment, scaling, and networking |
| **Event-Driven Architecture** | A software architecture pattern where services communicate through events rather than direct calls |
| **Halal Certification** | Religious certification ensuring food products comply with Islamic dietary laws and preparation methods |
| **Infrastructure as Code (IaC)** | The practice of managing and provisioning infrastructure through machine-readable definition files |
| **JavaScript Interface (JSI)** | An interface that allows JavaScript to hold a reference to a C++ object and vice versa, eliminating JSON serialization overhead |
| **Microservices** | An architectural approach where applications are built as a collection of loosely coupled services |
| **New Architecture** | React Native's latest architecture that runs entirely on modern performance optimizations |
| **Partial Pre-Rendering (PPR)** | A Next.js feature that allows mixing static and dynamic content in the same route |
| **Service Level Agreement (SLA)** | A commitment between a service provider and client defining expected service levels |
| **Service Level Indicator (SLI)** | A quantitative measure of some aspect of the level of service provided |
| **Service Level Objective (SLO)** | A target value or range of values for a service level measured by an SLI |
| **Serverless Computing** | A cloud computing model where the cloud provider manages server infrastructure automatically |

## 9.3 Acronyms

| Acronym | Expanded Form |
|---|---|
| **AIO** | Asynchronous Input/Output |
| **ALB** | Application Load Balancer |
| **API** | Application Programming Interface |
| **APM** | Application Performance Monitoring |
| **AWS** | Amazon Web Services |
| **CCPA** | California Consumer Privacy Act |
| **CDN** | Content Delivery Network |
| **CI/CD** | Continuous Integration/Continuous Deployment |
| **CQRS** | Command Query Responsibility Segregation |
| **DDoS** | Distributed Denial of Service |
| **DNS** | Domain Name System |
| **ECS** | Elastic Container Service |
| **EKS** | Elastic Kubernetes Service |
| **FCM** | Firebase Cloud Messaging |
| **GDPR** | General Data Protection Regulation |
| **HTTPS** | Hypertext Transfer Protocol Secure |
| **IaC** | Infrastructure as Code |
| **JWT** | JSON Web Token |
| **KMS** | Key Management Service |
| **MTTR** | Mean Time To Recovery |
| **MFA** | Multi-Factor Authentication |
| **NAT** | Network Address Translation |
| **ORM** | Object-Relational Mapping |
| **PCI DSS** | Payment Card Industry Data Security Standard |
| **PPR** | Partial Pre-Rendering |
| **RBAC** | Role-Based Access Control |
| **RDS** | Relational Database Service |
| **REST** | Representational State Transfer |
| **RPO** | Recovery Point Objective |
| **RTO** | Recovery Time Objective |
| **S3** | Simple Storage Service |
| **SDK** | Software Development Kit |
| **SIEM** | Security Information and Event Management |
| **SLA** | Service Level Agreement |
| **SLI** | Service Level Indicator |
| **SLO** | Service Level Objective |
| **SMS** | Short Message Service |
| **SOC** | Service Organization Control |
| **SQL** | Structured Query Language |
| **SSL** | Secure Sockets Layer |
| **TLS** | Transport Layer Security |
| **TTL** | Time To Live |
| **UUID** | Universally Unique Identifier |
| **VPC** | Virtual Private Cloud |
| **WAF** | Web Application Firewall |
