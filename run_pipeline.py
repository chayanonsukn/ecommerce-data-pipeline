import time
# นำเข้าฟังก์ชันจากไฟล์ที่เราเขียนไว้ก่อนหน้านี้
# (ถ้าไฟล์ของคุณชื่อต่างจากนี้ ให้แก้ชื่อตรง import นะครับ)
from ingest import load_data
from transform import transform_data
from publish import publish_to_sheets

def run_pipeline():
    print("========================================")
    print("🚀 AUTOMATED PIPELINE STARTED")
    print("========================================")
    start_time = time.time()

    # --- STEP 1: Ingest ---
    print("\n[Step 1/3] Ingesting Data (Extraction & Load)...")
    try:
        load_data() # เรียกฟังก์ชันจาก ingest.py
        print("✅ Step 1 Completed Successfully.")
    except Exception as e:
        print(f"❌ Step 1 Failed: {e}")
        return # ถ้าพังให้หยุดทันที ไม่ไปต่อ

    # --- STEP 2: Transform ---
    print("\n[Step 2/3] Transforming Data (The Refinery)...")
    try:
        transform_data() # เรียกฟังก์ชันจาก transform.py
        print("✅ Step 2 Completed Successfully.")
    except Exception as e:
        print(f"❌ Step 2 Failed: {e}")
        return

    # --- STEP 3: Publish ---
    print("\n[Step 3/3] Publishing to Google Sheets (Publication)...")
    try:
        publish_to_sheets() # เรียกฟังก์ชันจาก publish.py
        print("✅ Step 3 Completed Successfully.")
    except Exception as e:
        print(f"❌ Step 3 Failed: {e}")
        return

    # --- สรุปผล ---
    end_time = time.time()
    duration = end_time - start_time
    print("\n========================================")
    print(f"🎉 PIPELINE FINISHED in {duration:.2f} seconds")
    print("ข้อมูลทั้งหมดถูกอัปเดตเรียบร้อยแล้ว!")
    print("========================================")

if __name__ == "__main__":
    run_pipeline()