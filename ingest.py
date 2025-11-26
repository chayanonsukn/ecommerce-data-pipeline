import pandas as pd
from sqlalchemy import create_engine, text

db_user = 'admin'
db_password = 'root'
db_host = 'localhost'
db_port = '5432'
db_name = 'ecommerce_db'

connection_string = f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}'
engine = create_engine(connection_string)

def load_data():
    file_path = 'Ecommerce Dashboard Data - Sheet1.csv'
    print(f"กำลังอ่านไฟล์: {file_path} ...")
    
    try:
        df = pd.read_csv(file_path)
        print(f"อ่านข้อมูลสำเร็จ! พบข้อมูลทั้งหมด {len(df)} แถว")
    except FileNotFoundError:
        print("Error: ไม่พบไฟล์ CSV กรุณาเช็คชื่อไฟล์หรือ path ให้ถูกต้อง")
        return

    with engine.connect() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS raw_data;"))
        conn.commit()
        print("ตรวจสอบ/สร้าง Schema 'raw_data' เรียบร้อย")

    table_name = 'ecommerce_dashboard_data'

    print(f"กำลังนำข้อมูลเข้าตาราง: raw_data.{table_name} ...")
    df.to_sql(name=table_name, 
              con=engine, 
              schema='raw_data', 
              if_exists='replace',
              index=False)
    
    print("✅ เสร็จสิ้น! นำข้อมูลเข้า Database เรียบร้อยแล้ว")

if __name__ == '__main__':
    load_data()