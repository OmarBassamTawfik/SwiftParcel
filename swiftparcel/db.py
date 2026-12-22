import os
import psycopg

def get_connection():
    return psycopg.connect(os.environ["DATABASE_URL"])

def create_sender(conn, first_name, last_name, phone_number):
    cur = conn.execute(
        """
        INSERT INTO senders (first_name, last_name, phone_number)
        VALUES (%s, %s, %s) 
        RETURNING sender_id
        """,
        (first_name, last_name, phone_number)
    )
    sender_id = cur.fetchone()[0]
    return sender_id

def create_receiver(conn, first_name, last_name, phone_number):
    cur = conn.execute(
            """
            INSERT INTO receivers (first_name, last_name, phone_number)
            VALUES (%s, %s, %s) 
            RETURNING receiver_id
            """,
            (first_name, last_name, phone_number)
        )
    receiver_id = cur.fetchone()[0]
    return receiver_id

def create_shipment(sender, receiver, city, price, items_count):
    with get_connection() as conn:
        sender_id = create_sender(conn, sender[0], sender[1], sender[2])
        receiver_id = create_receiver(conn, receiver[0], receiver[1], receiver[2])
        cur = conn.execute(
        """
        INSERT INTO shipments (sender_id, receiver_id, city, price, items_count)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING order_id
        """,
        (sender_id, receiver_id, city, price, items_count)
        )
        order_id = cur.fetchone()[0]
        conn.execute(
        """
        INSERT INTO history (order_id, status)
        VALUES (%s, 'created')
        """,
        (order_id, )
        )
    return order_id    

if __name__ == "__main__":
    with get_connection() as conn:
        print(create_shipment(('Anas', 'Bassam', '0105060105420'), ('Nourhan', 'Nouh', '01020416660'), 'Haram', 500, -5))