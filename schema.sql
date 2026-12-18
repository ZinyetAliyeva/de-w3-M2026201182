-- DuckDB star schema: one fitness visit per fact row.
CREATE TABLE dim_branch (
 branch_sk INTEGER PRIMARY KEY,
 branch_name VARCHAR NOT NULL UNIQUE
);
CREATE TABLE dim_date (
 day DATE PRIMARY KEY,
 year_num SMALLINT NOT NULL,
 month_num SMALLINT NOT NULL CHECK (month_num BETWEEN 1 AND 12),
 month_start DATE NOT NULL,
 day_num SMALLINT NOT NULL CHECK (day_num BETWEEN 1 AND 31)
);
CREATE TABLE dim_item (
 item_sk INTEGER PRIMARY KEY,
 item_id INTEGER NOT NULL UNIQUE,
 title VARCHAR NOT NULL,
 category VARCHAR NOT NULL CHECK (category IN ('A','B','C','D')),
 price DECIMAL(12,2) NOT NULL CHECK (price >= 0)
);
CREATE TABLE dim_person (
 person_sk INTEGER PRIMARY KEY,
 person_id INTEGER NOT NULL,
 name VARCHAR NOT NULL,
 home_branch_sk INTEGER NOT NULL REFERENCES dim_branch(branch_sk),
 plan VARCHAR NOT NULL CHECK (plan IN ('standart','premium')),
 valid_from DATE NOT NULL,
 valid_to DATE NOT NULL,
 is_current BOOLEAN NOT NULL,
 UNIQUE (person_id, valid_from),
 CHECK (valid_to > valid_from)
);
CREATE TABLE fact_visit (
 event_id INTEGER PRIMARY KEY,
 person_sk INTEGER NOT NULL REFERENCES dim_person(person_sk),
 item_sk INTEGER NOT NULL REFERENCES dim_item(item_sk),
 event_branch_sk INTEGER NOT NULL REFERENCES dim_branch(branch_sk),
 event_day DATE NOT NULL REFERENCES dim_date(day),
 quantity INTEGER NOT NULL CHECK (quantity > 0),
 unit_price DECIMAL(12,2) NOT NULL CHECK (unit_price >= 0),
 revenue DECIMAL(16,2) NOT NULL CHECK (revenue = quantity * unit_price)
);
