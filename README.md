# 📘 MatrixSols – Manual Gaming Top-Up (Django + MySQL)

## 🧩 Project Overview
This is a simple Django web application to manually collect gaming top-up requests.  
Users can fill a form with their game UID, amount, payment UTR, and upload a payment screenshot.  
Admin can log in to update the request status (Pending / Processing / Completed).

---

## ⚙️ Features
- Submit Top-Up form (Game UID, Amount, UTR, Screenshot)
- Save request details in MySQL database
- Simple admin panel to manage order status
- Upload and view payment screenshot
- View all top-up requests list

---

## 🧠 Technology Used
- **Backend:** Django (Python)
- **Database:** MySQL
- **Frontend:** HTML Templates
- **Other:** Pillow (for image uploads)

---

## 🪜 Step-by-Step Setup Instructions

### 1️⃣ Install Required Software
Make sure these are installed on your computer:
- Python 3.10 or above  
- MySQL Server  
- pip (Python package manager)

---

### 2️⃣ Create MySQL Database
Open MySQL command line or MySQL Workbench and run:
```sql
CREATE DATABASE topupdb;
CREATE USER 'topupuser'@'localhost' IDENTIFIED BY '1234';
GRANT ALL PRIVILEGES ON topupdb.* TO 'topupuser'@'localhost';
FLUSH PRIVILEGES;
"# ShaliniShakya1999" 
