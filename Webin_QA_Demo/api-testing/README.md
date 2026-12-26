# API Testing

The demo API uses JSON over HTTP. Base URL defaults to http://127.0.0.1:3100 and can be overridden with BASE_URL.

Endpoints: GET /health, GET /api/products, GET /api/products/{id}, POST /api/products.

REST Assured/JUnit covers health, listing, retrieval, successful creation, invalid price and missing resource. Manual negative/boundary cases are in ../manual-qa/TEST_SCENARIOS.csv. Run with the sample app running: mvn test.

Import postman-collection.json into Postman and set baseUrl to http://localhost:3100.
