# TEST PLAN – FLIGHT RESERVATION SYSTEM (FRS)

| Field | Detail |
|---|---|
| Document ID | TP-FRS-001 |
| Version | 1.0 |
| Prepared by | Test Lead |

## 1. Objective
Verify that the online Flight Reservation System allows users to search flights, book tickets, pay, receive confirmation, and manage/cancel bookings correctly, securely and reliably.

## 2. Scope
**In-scope:** User registration/login · Flight search (source, destination, date, class, passengers) · Fare display & filters · Passenger details · Seat selection · Payment (test mode) · E-ticket/confirmation email · Booking modification & cancellation/refund · Admin: flight & schedule management · Reports.

**Out-of-scope:** Real payment gateway/bank internals · Airline backend (GDS) systems · Mobile native apps · Loyalty programme · Penetration testing by third party.

## 3. Approach & Testing Types
| Type | Purpose |
|---|---|
| Smoke | Verify build stability (login, search) |
| Functional | Search, booking, payment, cancellation flows |
| Integration | Payment gateway sandbox, email/SMS service |
| Regression | Re-test after fixes (automated) |
| Usability | Ease of booking, navigation |
| Compatibility | Chrome, Firefox, Edge, mobile browsers |
| Performance (basic) | Search response time, 100 concurrent users |
| Security | Session handling, data encryption, input validation |
| UAT | Business acceptance |

Techniques: EP, BVA, decision table (fare/refund rules), state transition (booking status), error guessing.

## 4. Tools
| Purpose | Tool |
|---|---|
| Automation | Selenium WebDriver (Python) |
| Defect tracking | Jira / Bugzilla |
| Test management | TestRail / Excel |
| API testing | Postman |
| Performance | JMeter |
| Cross-browser | BrowserStack (optional) |

## 5. Schedule
| Activity | Duration |
|---|---|
| Planning & requirement analysis | 1 week |
| Test design & review | 2 weeks |
| Environment setup & smoke test | 3 days |
| Execution – Cycle 1 | 2 weeks |
| Retest & Cycle 2 | 1 week |
| Regression, performance & UAT | 1.5 weeks |
| Closure | 3 days |

## 6. Test Environment
| Item | Specification |
|---|---|
| Client | Windows 11 / Android / iOS devices |
| Browsers | Chrome, Firefox, Edge, Safari (latest) |
| Server | QA web + app server, test DB with dummy flights |
| Integrations | Payment sandbox, SMTP/SMS test service |
| Network | Broadband, 4G throttling |

## 7. Resources
| Role | Count |
|---|---|
| Test Manager | 1 |
| Test Engineers | 3 |
| Automation Engineer | 1 |
| Performance Tester | 1 |
| Developers (support) | 2 |
| Business Analyst | 1 |

## 8. Risks
| Risk | Mitigation |
|---|---|
| Payment sandbox unavailable | Mock gateway; schedule early integration tests |
| Frequent fare-rule changes | Change control; update decision tables/RTM |
| Date/time-zone defects | Dedicated time-zone test set |
| Peak-load failures | Early performance tests; capacity planning |
| Late build | Buffer time; risk-based prioritisation |

## 9. Deliverables
Test Plan · Test Scenarios & Cases · RTM · Test Data · Automation Scripts · Defect Reports · Weekly Status Reports · Performance Report · Test Summary Report.

## 10. Entry / Exit Criteria
**Entry:** SRS approved · test cases reviewed · build deployed & smoke passed · test environment & data ready.

**Exit:** 100% planned test cases executed · no open Critical/High defects · ≥ 95% pass · performance targets met · summary report approved.
