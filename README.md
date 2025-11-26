# E-commerce Data Pipeline Project 🚀

โปรเจกต์ Data Pipeline สำหรับดึงข้อมูล E-commerce วิเคราะห์ และแสดงผลบน Dashboard แบบอัตโนมัติ

## Architecture
Raw CSV -> Python (ETL) -> PostgreSQL (Docker) -> Google Sheets -> Looker Studio

## How to Run
1. Start Database: `docker-compose up -d`
2. Install Libs: `pip install -r requirements.txt`
3. Run Pipeline: `python run_pipeline.py`