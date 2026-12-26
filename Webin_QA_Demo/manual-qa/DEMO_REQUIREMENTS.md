# Demo Store — Requirement Baseline

> Synthetic training requirements for the local Webin Demo Store. Confirm the app build and scope before executing.

## Business context
A small storefront allows visitors to browse seeded products and add a product to a demo cart. The app also exposes product APIs for QA practice. There is no real payment, account authentication, order processing or persistent cart.

## Requirements and acceptance criteria

| Requirement ID | Requirement | Acceptance criteria | Priority |
|---|---|---|---|
| REQ-001 | Store landing page | Opening / displays the Webin Demo Store heading and synthetic application notice | High |
| REQ-002 | Product catalogue | GET /api/products returns seeded product records; UI renders product names, prices and stock | High |
| REQ-003 | Product details | GET /api/products/{id} returns matching product; unknown ID returns 404 with safe error | High |
| REQ-004 | Demo cart confirmation | Selecting Add to cart displays a confirmation identifying the selected product ID | Medium |
| REQ-005 | Product creation API | Valid name, positive numeric price and non-negative integer stock create a product with HTTP 201 | High |
| REQ-006 | Product input validation | Blank name, non-positive price, non-integer or negative stock are rejected with HTTP 400 | High |
| REQ-007 | Health check | GET /health returns HTTP 200 and status UP | High |
| REQ-008 | Responsive storefront | At 360px viewport width, page content has no document-level horizontal overflow | Medium |
| REQ-009 | Basic keyboard access | Heading/content can be reached; Add to cart buttons are keyboard operable and confirmation is exposed as a live status message | Medium |

## Explicit exclusions
Production authentication, payment, order lifecycle, persistent cart, database-backed API persistence, real customer data, security certification and production capacity are not part of this sample application.

## Story examples

- US-001: As a visitor, I want to see available products and their price/stock so I can browse the catalogue.
- US-002: As a visitor, I want confirmation when I add an item to the demo cart so I know my action was received.
- US-003: As an API consumer, I want valid product creation requests accepted and invalid data rejected so the catalogue remains valid.
- US-004: As a visitor on a phone, I want the storefront to fit my screen so I can use it without horizontal scrolling.

## Definition of Ready
A requirement has a unique ID, observable acceptance criteria, agreed priority, known dependencies and an identifiable test environment.

## Definition of Done for this demo
Test design is reviewed, execution has an actual recorded result, failures link to a defect and evidence record, retest is recorded against a named build, and reports clearly distinguish NOT RUN from PASS.
