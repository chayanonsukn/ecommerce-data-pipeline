import pandas as pd
from sqlalchemy import create_engine, text

# 1. ตั้งค่าการเชื่อมต่อ (Config) - เหมือนกับ ingest.py
db_user = 'admin'
db_password = 'root'
db_host = 'localhost'
db_port = '5432'
db_name = 'ecommerce_db'

connection_string = f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}'
engine = create_engine(connection_string)

def transform_data():
    print("🚀 เริ่มกระบวนการ Transform ข้อมูล...")

    # ---------------------------------------------------------
    # 2. อ่านข้อมูล (Extract from Raw)
    # ---------------------------------------------------------
    read_query = "SELECT * FROM raw_data.ecommerce_dashboard_data"
    try:
        df = pd.read_sql(read_query, engine)
        print(f"✅ อ่านข้อมูลจาก raw_data สำเร็จ: {len(df)} แถว")
    except Exception as e:
        print(f"❌ Error ในการอ่านข้อมูล: {e}")
        return

    # ---------------------------------------------------------
    # 3. การทำความสะอาด (Cleaning)
    # ---------------------------------------------------------
    print("🧹 กำลังทำความสะอาดข้อมูล (Cleaning)...")
    
    # 3.1 จัดการ Data Type: แปลงวันที่จาก String เป็น Datetime
    # เพื่อให้เอาไปพลอตกราฟตามเวลาได้ (ตอบโจทย์ข้อ 3)
    date_columns = ['SignUpDate', 'PurchaseDate', 'LastLogin']
    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors='coerce') # errors='coerce' คือถ้าแปลงไม่ได้ให้เป็น NaT

    # 3.2 จัดการ Missing Values (ถ้ามี)
    # เช็คว่าแถวไหน PurchaseDate หายไป ให้ลบทิ้ง (เพราะวิเคราะห์ไม่ได้)
    df.dropna(subset=['PurchaseDate', 'TotalAmount'], inplace=True)
    
    # 3.3 ลบข้อมูลซ้ำ (Duplicates)
    initial_count = len(df)
    df.drop_duplicates(inplace=True)
    if len(df) < initial_count:
        print(f"   - ลบข้อมูลซ้ำไป {initial_count - len(df)} แถว")

    # ---------------------------------------------------------
    # 4. การแปลงข้อมูลและสร้างฟีเจอร์ใหม่ (Transformation & Feature Engineering)
    # ---------------------------------------------------------
    print("⚙️ กำลังสร้างคอลัมน์ใหม่ (Feature Engineering)...")

    # 4.1 แตกวันที่ออกมาเป็น เดือน และ ปี (เพื่อตอบโจทย์ข้อ 3: แนวโน้มรายเดือน/ปี)
    df['Purchase_Year'] = df['PurchaseDate'].dt.year
    df['Purchase_Month'] = df['PurchaseDate'].dt.month_name() # เช่น January, February
    df['Purchase_Month_Num'] = df['PurchaseDate'].dt.month   # เช่น 1, 2 (ใช้เรียงลำดับ)
    
    # 4.2 สร้างช่วงอายุ (Age Group) (เพื่อตอบโจทย์ข้อ 2: ลูกค้ากลุ่มอายุ)
    bins = [0, 18, 25, 35, 45, 55, 65, 100]
    labels = ['<18', '18-25', '26-35', '36-45', '46-55', '56-65', '65+']
    df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)

    # ---------------------------------------------------------
    # 5. การสรุปข้อมูล (Aggregation) - *Optional*
    # ---------------------------------------------------------
    # Aggregation สร้างตารางสรุปยอดขายรายเดือนแยกไว้ดูง่ายๆ
    monthly_sales = df.groupby(['Purchase_Year', 'Purchase_Month_Num', 'Purchase_Month'])['TotalAmount'].sum().reset_index()
    monthly_sales.rename(columns={'TotalAmount': 'Monthly_Revenue'}, inplace=True)
    print("   - สร้างตารางสรุปยอดขายรายเดือนเรียบร้อย")

    # ---------------------------------------------------------
    # 6. นำข้อมูลเข้าสู่ Production Schema (Load)
    # ---------------------------------------------------------
    print("💾 กำลังบันทึกข้อมูลลง Production Schema...")

    # สร้าง Schema 'production' ถ้ายังไม่มี
    with engine.connect() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS production;"))
        conn.commit()

    # 6.1 บันทึกตารางหลัก (Cleaned Data) - ใช้ทำ Dashboard หลัก
    main_table_name = 'cleaned_ecommerce_data'
    df.to_sql(name=main_table_name, con=engine, schema='production', if_exists='replace', index=False)
    print(f"✅ บันทึกตารางหลัก: production.{main_table_name}")

    # 6.2 บันทึกตารางสรุป (Aggregated Data) - เอาไว้ดูเทรนด์เร็วๆ
    agg_table_name = 'monthly_sales_summary'
    monthly_sales.to_sql(name=agg_table_name, con=engine, schema='production', if_exists='replace', index=False)
    print(f"✅ บันทึกตารางสรุป: production.{agg_table_name}")

    print("🎉 เสร็จสิ้นกระบวนการ Transform! พร้อมสำหรับ Dashboard")

if __name__ == '__main__':
    transform_data()