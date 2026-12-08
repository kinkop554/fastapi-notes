import sqlite3
def find_product(db,product_id: int):
        cursor = db.cursor()
        cursor.execute("""
        SELECT * FROM products 
        WHERE id = ? 
        """,(product_id,))
        product = cursor.fetchone()
        return product
def create_product_db(db,product):
    try:

        cursor = db.cursor()

        cursor.execute("""
        INSERT INTO products (name, price, stock, category) 
        VALUES (?, ?, ?, ?)
        """,(
            product.name,
            product.price,
            product.stock,
            product.category
        ))
        product_id = cursor.lastrowid
        db.commit()
        cursor.execute("""
        SELECT * FROM products 
        WHERE id = ?
        """,(product_id,))
        product = cursor.fetchone()
        return product
    except sqlite3.Error:
        db.rollback()
        raise
def update_product_db(db,product_id: int, product):
    try:

        cursor = db.cursor()

        cursor.execute("""
        UPDATE products 
        SET name = ?, price = ?, stock = ?, category = ?
        WHERE id = ?
        """,(
            product.name,
            product.price,
            product.stock,
            product.category,
            product_id
        ))

        if cursor.rowcount == 0:
            return None
        cursor.execute("""
        SELECT * FROM products 
        WHERE id = ?
        """,(product_id,))
        updateted_product = cursor.fetchone()
        db.commit()
        return updateted_product
    except sqlite3.Error:
        db.rollback()
        raise
def delete_product_db(db,product_id: int):
    try:
        cursor = db.cursor()
        cursor.execute("""
        DELETE FROM products
        WHERE id = ?
        """,(product_id,))
        if cursor.rowcount == 0:
            return False
        db.commit()
        return True
    except sqlite3.Error:
        db.rollback()
        raise
