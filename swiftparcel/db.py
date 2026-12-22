import os
import psycopg

def get_connection():
    url = os.environ.get("DATABASE_URL")
    if url is None:
        raise RuntimeError("DATABASE_URL is not set")
    try:
        return psycopg.connect(url)
    except psycopg.OperationalError as e:
        raise RuntimeError(f"Cannot reach the database: {e}") from e
    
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
        sender_id = create_sender(conn, *sender)
        receiver_id = create_receiver(conn, *receiver)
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
