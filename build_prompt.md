## Tayyib - Halal Food Delivery Marketplace

### WHY - VISION & PURPOSE

**What problem are you solving and for whom?** Muslim consumers in Western markets (starting with Dallas-Fort Worth) face significant friction when ordering food delivery. They must manually verify Halal status for each restaurant, navigate inconsistent or missing certification information on mainstream platforms like Uber Eats and DoorDash, and often discover after ordering that a restaurant doesn't meet their standards. This creates anxiety, wasted time, and limits their participation in the convenience economy that others take for granted.

**What does your application do?** Tayyib is a food delivery marketplace exclusively featuring verified Halal restaurants, with transparent certification information (hand-slaughtered vs. machine-slaughtered, certification body, alcohol policies) displayed upfront. It connects Muslim consumers with Halal-certified restaurants through a curated, trust-first delivery experience.

**Who will use it?**

- **Primary**: Practicing Muslims aged 22-45 who regularly order food delivery but feel underserved by mainstream platforms
- **Secondary**: Non-Muslim consumers seeking Halal food for dietary, ethical, or taste preferences
- **Tertiary**: Halal restaurant owners looking for a dedicated audience and reduced commission fees compared to mainstream platforms

**Why will they use it instead of alternatives?**

- **Trust**: Every restaurant is pre-verified; no guesswork required
- **Transparency**: Clear labeling of certification type (not just "Halal" as a checkbox)
- **Community**: Supporting a platform built for and by the Muslim community
- **Discovery**: Finding Halal restaurants they didn't know existed locally
- **Lower fees for restaurants**: More competitive commission structure attracts better restaurant participation

---

### WHAT - CORE REQUIREMENTS

**What must your application do?**

- System must verify and onboard only Halal-certified restaurants with documented certification
- System must display certification details (certifying body, slaughter method, alcohol policy) prominently on each restaurant listing
- Users must be able to browse, search, and filter restaurants by cuisine, certification type, distance, and rating
- Users must be able to place orders for delivery or pickup
- System must process payments securely and distribute funds to restaurants (minus commission)
- Restaurant partners must be able to manage menus, hours, and order fulfillment through a dashboard
- System must coordinate delivery logistics (initially via third-party integration or driver network)
- Users must be able to rate and review restaurants and orders
- System must send real-time order status notifications

**What actions need to happen?**

1. Restaurant onboarding and Halal verification workflow
2. Menu management and pricing by restaurant partners
3. Customer browsing, cart building, and checkout
4. Order transmission to restaurant
5. Delivery coordination and tracking
6. Payment processing and settlement
7. Review and rating submission
8. Customer support escalation

**What should the outcomes be?**

- **For consumers**: Confident, convenient ordering with zero Halal verification anxiety
- **For restaurants**: Increased orders from a targeted, loyal customer base with fair commission rates
- **For the business**: Sustainable unit economics through commission revenue, with potential expansion to multiple markets

---

### HOW - PLANNING & IMPLEMENTATION

**What are the required stack components?**

```plaintext
LayerTechnologyFrontend (Mobile)React Native (iOS + Android)Frontend (Web)Next.jsBackendNode.js with Express or NestJSDatabasePostgreSQL (primary), Redis (caching/sessions)AuthenticationFirebase Auth or Auth0PaymentsStripe Connect (marketplace payouts)Maps/LocationGoogle Maps API or MapboxNotificationsFirebase Cloud Messaging, Twilio (SMS)Delivery IntegrationDoorDash Drive API, Uber Direct, or in-house driver app (Phase 2)HostingAWS or Vercel (frontend), Railway or AWS (backend)Media StorageAWS S3 or Cloudflare R2
```

**What are the system requirements?**

- **Performance**: Page load under 2 seconds; order placement under 3 seconds
- **Scalability**: Support 10,000 concurrent users at launch scale, horizontally scalable
- **Reliability**: 99.9% uptime target; graceful degradation if third-party services fail
- **Security**: PCI-DSS compliance for payments, encrypted data at rest and in transit, SOC 2 considerations
- **Integration**: Restaurant POS integration (Phase 2), delivery partner APIs, payment processor webhooks

**What are the key user flows?**

*Customer Order Flow:*

1. Entry: App home screen or search
2. Browse restaurants by location/cuisine/certification type
3. Select restaurant → view menu with dietary tags
4. Add items to cart → review order
5. Checkout: address, payment, tip, order notes
6. Confirmation → real-time tracking
7. Delivery received → rate and review
8. Alternative: Pickup option skips delivery tracking

*Restaurant Partner Flow:*

1. Entry: Partner portal login
2. View incoming orders → accept/prepare
3. Mark order ready for pickup/delivery
4. View daily/weekly earnings dashboard
5. Manage menu items, availability, hours

*Onboarding Flow (Restaurant):*

1. Submit application with certification documents
2. Admin review and verification
3. Approval → guided menu setup
4. Go live on platform

**What are the core interfaces?**

```plaintext
InterfacePurposeKey FunctionalityHome/DiscoveryRestaurant browsingLocation-based listings, filters, featured restaurants, searchRestaurant PageMenu explorationMenu categories, item details, certification badge, add to cartCart/CheckoutOrder completionCart review, address input, payment, promo codes, order placementOrder TrackingDelivery updatesReal-time map, status updates, driver contactAccount/ProfileUser managementOrder history, saved addresses, payment methods, preferencesRestaurant DashboardPartner operationsOrder queue, menu management, earnings, analyticsAdmin PanelPlatform managementRestaurant verification, support tickets, analytics, payouts
```

---

### BUSINESS REQUIREMENTS

**What are your access and authentication needs?**

```plaintext
User TypeAuthenticationAccess LevelCustomerEmail/password, social login (Google, Apple), phone OTPBrowse, order, review, manage accountRestaurant PartnerEmail/password with 2FAManage own restaurant only, view own orders/earningsDelivery Driver (Phase 2)Phone OTP, background check verifiedAccept deliveries, navigation, earningsAdminEmail/password with 2FA, IP allowlistFull platform access, verification, payouts, support
```

**What business rules must be followed?**

- **Halal Verification**: No restaurant goes live without verified certification documentation; annual re-verification required
- **Commission Structure**: 15-18% commission (lower than Uber Eats' 30%) to attract restaurant partners
- **Minimum Order**: Configurable per restaurant (suggested $15 minimum for delivery)
- **Delivery Radius**: Maximum 8 miles from restaurant (configurable)
- **Refund Policy**: Full refund for order issues within 24 hours; partial refund at admin discretion
- **Data Retention**: Order history retained 7 years for tax/compliance; user data deletable upon request (GDPR/CCPA)
- **SLA**: Orders transmitted to restaurant within 60 seconds; customer support response within 4 hours

**What are your implementation priorities?**

```plaintext
PriorityFeaturesHigh (MVP)Customer mobile app (iOS), restaurant dashboard, Halal verification workflow, core ordering flow, Stripe payments, third-party delivery integration, basic search/filtersMedium (V1.1)Android app, web ordering, ratings/reviews, promo codes, customer support chat, push notifications, restaurant analyticsLower (V2+)In-house driver network, POS integrations, subscription/loyalty program, catering orders, multi-city expansion, Arabic/Urdu language support
```