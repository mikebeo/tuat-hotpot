from database.connection import get_connection

def get_open_order(table_id):
    with get_connection() as conn:
        return conn.execute("SELECT * FROM orders WHERE table_id=? AND status NOT IN ('Paid','Cancelled') ORDER BY id DESC LIMIT 1",
                            (table_id,)).fetchone()

def create_order(table_id, staff_id, guests):
    with get_connection() as conn:
        cur = conn.execute("INSERT INTO orders(table_id,staff_id,guest_count) VALUES (?,?,?)",
                           (table_id, staff_id, guests))
        conn.execute("UPDATE dining_tables SET status='Occupied' WHERE id=?", (table_id,))
        conn.commit()
        return cur.lastrowid

def add_item(order_id, menu_item_id, quantity, note=""):
    with get_connection() as conn:
        item = conn.execute("SELECT name,price FROM menu_items WHERE id=? AND available=1", (menu_item_id,)).fetchone()
        if not item:
            raise ValueError("Món không tồn tại hoặc đã ngừng bán.")
        conn.execute("""INSERT INTO order_items(order_id,menu_item_id,item_name,unit_price,quantity,note)
                        VALUES (?,?,?,?,?,?)""",
                     (order_id, menu_item_id, item["name"], item["price"], quantity, note))
        conn.commit()

def get_order_items(order_id):
    with get_connection() as conn:
        return conn.execute("SELECT * FROM order_items WHERE order_id=? AND status!='Cancelled' ORDER BY id", (order_id,)).fetchall()

def order_total(order_id):
    return sum(r["unit_price"] * r["quantity"] for r in get_order_items(order_id))

def send_to_kitchen(order_id):
    with get_connection() as conn:
        conn.execute("UPDATE order_items SET status='New' WHERE order_id=? AND status='New'", (order_id,))
        conn.execute("UPDATE orders SET status='Sent' WHERE id=?", (order_id,))
        conn.commit()

def update_item_status(item_id, status):
    with get_connection() as conn:
        conn.execute("UPDATE order_items SET status=? WHERE id=?", (status, item_id))
        conn.commit()

def close_order(order_id, discount, service_fee, vat, method):
    with get_connection() as conn:
        subtotal = conn.execute("SELECT COALESCE(SUM(unit_price*quantity),0) FROM order_items WHERE order_id=? AND status!='Cancelled'",
                                (order_id,)).fetchone()[0]
        taxable = max(0, subtotal - discount)
        vat_amount = round(taxable * vat / 100)
        total = taxable + service_fee + vat_amount
        cur = conn.execute("""INSERT INTO payments(order_id,subtotal,discount,service_fee,vat,total,method)
                              VALUES (?,?,?,?,?,?,?)""",
                           (order_id, subtotal, discount, service_fee, vat_amount, total, method))
        conn.execute("UPDATE orders SET status='Paid',closed_at=CURRENT_TIMESTAMP WHERE id=?", (order_id,))
        conn.execute("UPDATE dining_tables SET status='Available' WHERE id=(SELECT table_id FROM orders WHERE id=?)", (order_id,))
        conn.commit()
        return total, cur.lastrowid
