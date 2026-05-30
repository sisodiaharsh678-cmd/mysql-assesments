-- 1.all CREATE TABLE statements
USE analytics_db;


CREATE TABLE IF NOT EXISTS locations (
    location_id INT AUTO_INCREMENT PRIMARY KEY,
    location_name VARCHAR(255) NOT NULL,
    city VARCHAR(100) DEFAULT 'Bangalore'
);


CREATE TABLE IF NOT EXISTS cuisines (
    cuisine_id INT AUTO_INCREMENT PRIMARY KEY,
    cuisine_name VARCHAR(255) NOT NULL
);


CREATE TABLE IF NOT EXISTS restaurants (
    restaurant_id INT AUTO_INCREMENT PRIMARY KEY,
    restaurant_name VARCHAR(255) NOT NULL,
    location_id INT,
    online_order VARCHAR(5),
    book_table VARCHAR(5),
    approx_cost INT,
    restaurant_type VARCHAR(255),
    FOREIGN KEY (location_id) REFERENCES locations(location_id)
    ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS restaurant_cuisines (
    restaurant_id INT,
    cuisine_id INT,
    PRIMARY KEY (restaurant_id, cuisine_id),
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
    ON DELETE CASCADE,
    FOREIGN KEY (cuisine_id) REFERENCES cuisines(cuisine_id)
    ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS ratings (
    rating_id INT AUTO_INCREMENT PRIMARY KEY,
    restaurant_id INT,
    rating DECIMAL(3,1),
    votes INT,
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
    ON DELETE CASCADE
);


CREATE INDEX idx_location_id ON restaurants(location_id);
CREATE INDEX idx_cuisines ON restaurant_cuisines(cuisine_id);
CREATE INDEX idx_rating ON ratings(rating);
