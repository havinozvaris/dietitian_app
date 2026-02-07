from db import get_connection

def add_client(full_name , phone=None , birth_year=None , height=None):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
         INSERT INTO clients (full_name , phone , birth_year , height_cm )
         VALUES (?,?,?,?)              
""" , (full_name , phone , birth_year , height ))
        conn.commit()

def list_clients():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        SELECT id , full_name , phone , birth_year , height_cm , created_at FROM clients
        ORDER BY id ASC
""")
        rows = cursor.fetchall()
        return rows
    
def delete_client(client_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(""" 
        DELETE FROM clients
        WHERE id = ?
        """ , (client_id,)) 
        conn.commit()
        return cursor.rowcount
    
def get_client_by_id(client_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        SELECT id , full_name , phone , birth_year , height_cm
        FROM clients
        WHERE id = ?
""" , (client_id,))
        return cursor.fetchone()
    
def update_client(client_id , full_name , phone , birth_year , height_cm):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        UPDATE clients 
        SET full_name = ? , phone = ? , birth_year = ? , height_cm = ? 
        WHERE id = ?
""" , (full_name , phone , birth_year , height_cm , client_id))
        conn.commit()
        return cursor.rowcount
    
def add_bmi_record(client_id: int , weight_kg: float , bmi: float)->int:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO bmi_records (client_id , weight_kg , bmi)
        VALUES(?,?,?)
""" , (client_id , weight_kg , bmi))
        conn.commit()
        return cursor.lastrowid
    
def list_bmi_records(client_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        SELECT id , record_date , weight_kg , bmi
        FROM bmi_records
        WHERE client_id = ?
        ORDER BY record_date DESC
""" ,(client_id,))
        return cursor.fetchall()
    
def add_diet_plan(client_id: int ,diet_type: str)->int:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        UPDATE diet_plans
        SET end_date = date('now')
        WHERE client_id = ? AND end_date IS NULL
""",
    (client_id,),)
    
        cursor.execute("""
        INSERT INTO diet_plans(client_id , diet_type)
        VALUES(?, ?)
""", 
   (client_id ,diet_type),)
        conn.commit()
        return cursor.rowcount
    
def get_active_diet(client_id : int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        SELECT diet_type , start_date
        FROM diet_plans
       WHERE client_id = ? AND end_date IS NULL
""" , 
    (client_id,),)
        return cursor.fetchone()
    
def list_diet_plans(client_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(""" 
        SELECT diet_type , start_date , end_date 
        FROM diet_plans
        WHERE client_id = ?
        ORDER BY start_date DESC
""", 
    (client_id,),)
        return cursor.fetchall()
    
def get_diet_by_client(client_id , record_date):
    cursor= get_connection().cursor()
    cursor.execute("""
       SELECT diet_type
       FROM diet_plans
       WHERE client_id = ?
        AND start_date <= date (?)
        AND (end_date IS NULL OR end_date >= date(?))
      ORDER BY start_date DESC
        LIMIT 1
""" , (client_id , record_date , record_date))
    row = cursor.fetchone()
    return row[0] if row else "-"
       

