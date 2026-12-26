# Database Testing & Automation

Database: PostgreSQL. Create a database named webin_demo, then apply sql/schema.sql. Configure DB_URL, DB_USER and DB_PASSWORD. Run mvn test.

Assets cover schema constraints, primary key uniqueness, positive price, non-negative stock, non-empty names, SQL validation queries and JDBC/JUnit insert-read-delete plus negative constraint verification.

Important distinction: the demo Node API currently uses in-memory data. The PostgreSQL schema is a separate database-testing lab. API writes do not persist into this database. Expand with transactional rollback, duplicate-key, nullability, reconciliation and referential-integrity tests as related tables are introduced.
