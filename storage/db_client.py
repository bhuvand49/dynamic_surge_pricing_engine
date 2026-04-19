# US-017 implementation
import psycopg2
from datetime import datetime


class DBClient:
    def __init__(self):
        self.conn = psycopg2.connect(
            host="localhost",
            database="surge_db",
            user="postgres",
            password="****"
        )
        self.cursor = self.conn.cursor()

    # -------------------------------
    # CREATE TABLE
    # -------------------------------
    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS surge_pricing (
            id SERIAL PRIMARY KEY,
            zone VARCHAR(50),
            demand INT,
            supply INT,
            surge_multiplier FLOAT,
            timestamp TIMESTAMP
        );
        """
        self.cursor.execute(query)
        self.conn.commit()

    # -------------------------------
    # INSERT DATA
    # -------------------------------
    def insert_record(self, zone, demand, supply, surge_multiplier):
        query = """
        INSERT INTO surge_pricing (zone, demand, supply, surge_multiplier, timestamp)
        VALUES (%s, %s, %s, %s, %s);
        """
        self.cursor.execute(query, (
            zone,
            demand,
            supply,
            surge_multiplier,
            datetime.now()
        ))
        self.conn.commit()

    # -------------------------------
    # GET ALL RECORDS (JSON FORMAT)
    # -------------------------------
    def get_all_records(self):
        query = "SELECT * FROM surge_pricing;"
        self.cursor.execute(query)
        rows = self.cursor.fetchall()

        result = []
        for row in rows:
            result.append({
                "id": row[0],
                "zone": row[1],
                "demand": row[2],
                "supply": row[3],
                "surge_multiplier": row[4],
                "timestamp": str(row[5])
            })

        return result

    # -------------------------------
    # GET BY ZONE (JSON FORMAT)
    # -------------------------------
    def get_records_by_zone(self, zone):
        query = "SELECT * FROM surge_pricing WHERE zone = %s;"
        self.cursor.execute(query, (zone,))
        rows = self.cursor.fetchall()

        result = []
        for row in rows:
            result.append({
                "id": row[0],
                "zone": row[1],
                "demand": row[2],
                "supply": row[3],
                "surge_multiplier": row[4],
                "timestamp": str(row[5])
            })

        return result

    # -------------------------------
    # GET RECENT (JSON FORMAT)
    # -------------------------------
    def get_recent_records(self):
        query = """
        SELECT * FROM surge_pricing
        WHERE timestamp >= NOW() - INTERVAL '10 minutes';
        """
        self.cursor.execute(query)
        rows = self.cursor.fetchall()

        result = []
        for row in rows:
            result.append({
                "id": row[0],
                "zone": row[1],
                "demand": row[2],
                "supply": row[3],
                "surge_multiplier": row[4],
                "timestamp": str(row[5])
            })

        return result

    # -------------------------------
    # CLOSE CONNECTION
    # -------------------------------
    def close(self):
        self.cursor.close()
        self.conn.close()