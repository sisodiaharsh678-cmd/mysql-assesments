from sqlalchemy import create_engine, text

engine = create_engine('mysql+pymysql://root:root123@localhost/analytics_db')

with engine.connect() as conn:
    
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS restaurants (
            restaurant_id INT AUTO_INCREMENT PRIMARY KEY,
            restaurant_name VARCHAR(255) NOT NULL,
            location VARCHAR(255),
            cuisines VARCHAR(255),
            approx_cost INT,
            online_order VARCHAR(5),
            book_table VARCHAR(5)
        )
    """))

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS ratings (
            restaurant_id INT,
            rating_type VARCHAR(50),
            rating DECIMAL(3,1),
            votes INT,
            PRIMARY KEY (restaurant_id, rating_type)
        )
    """))

    conn.commit()
    print("Tables created successfully!")