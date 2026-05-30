CREATE DATABASE analytics_db;
USE analytics_db;

CREATE TABLE restaurants (
  restaurant_id INT PRIMARY KEY AUTO_INCREMENT,
  restaurant_name VARCHAR(255) NOT NULL,
  location VARCHAR(255),
  cuisine VARCHAR(255),
  approx_cost INT,
  online_order VARCHAR(5),
  book_table VARCHAR(5)
);

CREATE TABLE ratings (
  rating_id INT PRIMARY KEY AUTO_INCREMENT,
  restaurant_id INT,
  rating DECIMAL(3,1),
  votes INT,
  FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
);

-- Q2. What is a primary key, and why must its values be unique?
-- A primary key is a column that uniquely identifies each row in a table. In the restaurants table, restaurant_id is the primary key.
-- Values must be unique because:

-- The database uses it to locate exact records
-- If two rows had the same ID, MySQL wouldn't know which restaurant you're referring to
-- It also cannot be NULL — every row must have an identity



-- Q3. What is a foreign key, and what integrity rule does it enforce?
-- A foreign key is a column in one table that references the primary key of another table.
-- Here: ratings.restaurant_id → references → restaurants.restaurant_id
-- It enforces Referential Integrity meaning:

-- You cannot add a rating for a restaurant that doesn't exist
-- You cannot delete a restaurant that still has ratings linked to it

-- Q4. What does a NOT NULL constraint prevent?
-- It prevents empty/missing values from being inserted. So if restaurant_name is NOT NULL

-- Q5. What does an ER diagram represent?
-- An ER (Entity-Relationship) diagram is a visual blueprint of the database before writing any SQL. It shows:
-- SymbolRepresentsRectangleEntity (Table) e.g. RestaurantsOvalAttribute (Column) e.g. restaurant_nameDiamondRelationship between tables
