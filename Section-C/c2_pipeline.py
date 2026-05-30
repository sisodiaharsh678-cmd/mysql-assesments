import pandas as pd
from sqlalchemy import create_engine, text

# =============================================
# Section C: Python Data Ingestion Pipeline
# =============================================

# Connect to MySQL
engine = create_engine('mysql+pymysql://root:root123@localhost/analytics_db')

# Step 1: Load and clean CSV
print("Loading dataset...")
df = pd.read_csv('/Users/harshsisodiya678/TOPS/ML/zomato.csv', encoding='latin-1')

print(f"Raw rows: {len(df)}")

# Step 2: Clean rating column
df['rate'] = df['rate'].astype(str)
df['rate'] = df['rate'].str.replace('/5', '', regex=False).str.strip()
df['rate'] = df['rate'].replace({'NEW': None, '-': None, 'nan': None})
df['rate'] = pd.to_numeric(df['rate'], errors='coerce')

# Step 3: Clean votes column
df['votes'] = pd.to_numeric(df['votes'], errors='coerce').fillna(0).astype(int)

# Step 4: Clean cost column
df['approx_cost(for two people)'] = df['approx_cost(for two people)'].astype(str)
df['approx_cost(for two people)'] = df['approx_cost(for two people)'].str.replace(',', '')
df['approx_cost(for two people)'] = pd.to_numeric(
    df['approx_cost(for two people)'], errors='coerce'
)

# Step 5: Drop duplicates
df = df.drop_duplicates(subset=['name', 'location'])
print(f"Clean rows after dedup: {len(df)}")

with engine.connect() as conn:

    # Step 6: Insert locations
    print("Inserting locations...")
    locations = df['location'].dropna().unique()
    for loc in locations:
        conn.execute(text("""
            INSERT IGNORE INTO locations (location_name)
            VALUES (:loc)
        """), {"loc": loc})
    conn.commit()

    # Step 7: Insert cuisines
    print("Inserting cuisines...")
    all_cuisines = set()
    for c in df['cuisines'].dropna():
        for cuisine in c.split(','):
            all_cuisines.add(cuisine.strip())
    for cuisine in all_cuisines:
        conn.execute(text("""
            INSERT IGNORE INTO cuisines (cuisine_name)
            VALUES (:cuisine)
        """), {"cuisine": cuisine})
    conn.commit()

    # Step 8: Insert restaurants
    print("Inserting restaurants...")
    for _, row in df.iterrows():
        # Get location_id
        loc_result = conn.execute(text("""
            SELECT location_id FROM locations
            WHERE location_name = :loc
        """), {"loc": row['location']}).fetchone()

        if loc_result:
            conn.execute(text("""
                INSERT INTO restaurants
                (restaurant_name, location_id, online_order,
                 book_table, approx_cost, restaurant_type)
                VALUES (:name, :loc_id, :online, :book, :cost, :rtype)
            """), {
                "name": row['name'],
                "loc_id": loc_result[0],
                "online": row.get('online_order', 'No'),
                "book": row.get('book_table', 'No'),
                "cost": row.get('approx_cost(for two people)'),
                "rtype": row.get('rest_type')
            })
    conn.commit()

   
    print("Inserting ratings...")
    for _, row in df.iterrows():
        if pd.notna(row['rate']):
            res_result = conn.execute(text("""
                SELECT restaurant_id FROM restaurants
                WHERE restaurant_name = :name
                LIMIT 1
            """), {"name": row['name']}).fetchone()

            if res_result:
                conn.execute(text("""
                    INSERT INTO ratings (restaurant_id, rating, votes)
                    VALUES (:rid, :rating, :votes)
                """), {
                    "rid": res_result[0],
                    "rating": row['rate'],
                    "votes": row['votes']
                })
    conn.commit()

