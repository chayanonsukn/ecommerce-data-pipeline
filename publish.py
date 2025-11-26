import pandas as pd
from sqlalchemy import create_engine
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from gspread_dataframe import set_with_dataframe

# 1. ตั้งค่า Database
db_connection_str = 'postgresql://admin:root@localhost:5432/ecommerce_db'
db_connection = create_engine(db_connection_str)

# 2. ตั้งค่า Google Sheets
# ใส่ชื่อไฟล์ JSON Key ที่โหลดมา
JSON_KEYFILE = 'service_account.json' 
# ใส่ชื่อไฟล์ Google Sheets ที่สร้างไว้บน Cloud
SHEET_NAME = 'Ecommerce_Project_Data' 

def publish_to_sheets():
    print("🚀 เริ่มกระบวนการ Publish ข้อมูลสู่ Google Sheets...")

    # --- เชื่อมต่อ Google Sheets API ---
    try:
        scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
        creds = ServiceAccountCredentials.from_json_keyfile_name(JSON_KEYFILE, scope)
        client = gspread.authorize(creds)
        
        # เปิดไฟล์ Google Sheets
        sh = client.open(SHEET_NAME)
        print(f"✅ เชื่อมต่อกับ Google Sheet '{SHEET_NAME}' สำเร็จ")
    except Exception as e:
        print(f"❌ Error เชื่อมต่อ Google Sheets ไม่ได้: {e}")
        print("   (คำแนะนำ: เช็คชื่อไฟล์ JSON, ชื่อ Google Sheet, และอย่าลืมกดแชร์ Sheet ให้ email ใน JSON)")
        return

    # --- ส่วนที่ A: อัปโหลดข้อมูลสรุป (Aggregated Data) ---
    # ข้อมูลนี้มีขนาดเล็ก
    print("\n📄 1. กำลังโหลดข้อมูลสรุป (Monthly Sales)...")
    df_summary = pd.read_sql("SELECT * FROM production.monthly_sales_summary", db_connection)
    
    # เลือก (หรือสร้าง) Worksheet ชื่อ 'Summary'
    try:
        worksheet_summary = sh.worksheet('Summary')
    except:
        worksheet_summary = sh.add_worksheet(title='Summary', rows="100", cols="20")
    
    worksheet_summary.clear() # ล้างข้อมูลเก่า
    set_with_dataframe(worksheet_summary, df_summary)
    print("   -> อัปโหลดหน้า Summary เรียบร้อย")

    # --- ส่วนที่ B: อัปโหลดข้อมูลดิบ (Raw Data) ---
    print("\n📄 2. กำลังโหลดข้อมูลดิบ (Cleaned Data)...")
    
    # ดึงข้อมูลมาแค่ 5,000 แถวแรก เพื่อไม่ให้ Google Sheets ค้าง หรือติด Limit
    query_limit = "SELECT * FROM production.cleaned_ecommerce_data LIMIT 5000"
    df_raw = pd.read_sql(query_limit, db_connection)
    
    print(f"   -> ดึงข้อมูลมา {len(df_raw)} แถว (จาก Database)")

    try:
        worksheet_raw = sh.worksheet('Raw_Data')
    except:
        worksheet_raw = sh.add_worksheet(title='Raw_Data', rows="6000", cols="25")

    worksheet_raw.clear()
    set_with_dataframe(worksheet_raw, df_raw)
    print("   -> อัปโหลดหน้า Raw_Data เรียบร้อย")

    print("\n🎉 เสร็จสิ้น! ข้อมูลขึ้นไปอยู่บน Google Sheets แล้วครับ")

if __name__ == '__main__':
    publish_to_sheets()