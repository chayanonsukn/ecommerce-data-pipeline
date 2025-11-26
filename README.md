# 🛒 E-commerce Data Engineering Pipeline Project

โปรเจกต์นี้เป็นการจำลองระบบ Data Pipeline แบบ End-to-End สำหรับข้อมูล E-commerce โดยเริ่มตั้งแต่การนำเข้าข้อมูลดิบ (Ingestion), การทำความสะอาดและแปลงข้อมูล (Transformation), การจัดเก็บลงฐานข้อมูล (Storage), และการนำเสนอผลลัพธ์ผ่าน Dashboard (Visualization)

## 🎯 Project Overview
- **Objective:** เพื่อวิเคราะห์พฤติกรรมการซื้อสินค้า, ประสิทธิภาพของสินค้า, และกลุ่มลูกค้าเป้าหมาย
- **Data Source:** [Ecommerce Dashboard Data (Kaggle)](https://www.kaggle.com/)
- **Tools:** Python, PostgreSQL, Docker, Google Sheets API, Looker Studio

## 🏗️ Architecture
1. **Extraction:** อ่านข้อมูลจากไฟล์ CSV (`ingest.py`)
2. **Load (Raw):** บันทึกลง PostgreSQL ใน schema `raw_data`
3. **Transformation:** ทำความสะอาด, จัดการ Data Type, และสร้าง Feature ใหม่ เช่น Age Group (`transform.py`)
4. **Load (Production):** บันทึกข้อมูลที่พร้อมใช้งานลง schema `production`
5. **Publication:** ส่งข้อมูลขึ้น Google Sheets ผ่าน API (`publish.py`)
6. **Visualization:** แสดงผลบน Looker Studio Dashboard

## 📂 Project Structure
- `ingest.py`: สคริปต์นำเข้าข้อมูลเข้า Database
- `transform.py`: สคริปต์แปลงและทำความสะอาดข้อมูล
- `publish.py`: สคริปต์ส่งข้อมูลขึ้น Google Sheets
- `run_pipeline.py`: **Main script** สำหรับรันทุกขั้นตอนอัตโนมัติ
- `docker-compose.yml`: การตั้งค่า Database (PostgreSQL)
- `requirements.txt`: รายชื่อ Python Libraries ที่ต้องใช้
- `.gitignore`: ไฟล์สำหรับยกเว้นการอัปโหลด Credentials

## 🚀 How to Run (วิธีรันโปรเจกต์)

### 1. Prerequisites
- ติดตั้ง [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- ติดตั้ง [Python 3.x](https://www.python.org/downloads/)

### 2. Setup Environment
1. **Clone Repository:**
    ```bash
    git clone https://github.com/chayanonsukn/ecommerce-data-pipeline.git
    cd ecommerce-data-pipeline
    ```
2. **Setup Credentials:**
    - นำไฟล์ `service_account.json` (Google Cloud Key) มาวางไว้ในโฟลเดอร์หลักของโปรเจกต์
    - *(ไฟล์นี้ไม่ได้ถูกอัปโหลดขึ้น GitHub เพื่อความปลอดภัย)*

3. **Start Database:**
    ```bash
    docker-compose up -d
    ```

4. **Install Libraries:**
    ```bash
    pip install -r requirements.txt
    ```

### 3. Execution (เริ่มทำงาน)
- **รัน Pipeline ทั้งหมด:**
    ```bash
    python run_pipeline.py
    ```

## 📊 Dashboard
สามารถดูผลการวิเคราะห์ข้อมูลได้ที่ Looker Studio Report:
👉 **[คลิกเพื่อดู Dashboard](https://lookerstudio.google.com/reporting/16b52a5e-6f6e-4568-8acb-79c6ff92b8ab)**

---
**Developed by:**
- นายชยนนท์ สุขเนาวรัตน์ (Student ID: 1670903523)
- น.ส. กัญญพัชร รอดคล้าย (Student ID: 1670902111)
- น.ส. คันธมาทน์ จันทร์สว่าง (Student ID: 1670901428)