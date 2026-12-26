# Manual QA Test Plan

## Objective
Validate the synthetic storefront's core product browsing and API behaviour across supported browsers and viewport sizes.

## Scope
In scope: health endpoint, product list/detail/create, required-field validation, responsive layout, keyboard access and negative/error paths. Out of scope: payment processing, production authentication, security certification and production-scale capacity.

## Entry and exit criteria
Entry: app starts locally and /health returns UP. Exit: critical scenarios executed, defects logged with reproducible evidence, and unresolved high-severity issues explicitly reported. Test design alone is not execution.

## Environment record
Record OS, browser/device, app commit, Node version, database version where relevant, and test data before execution.

## Deliverables
Completed execution matrix, defect log, screenshots/video, API request/response evidence, DB query output and JMeter dashboard where applicable.
