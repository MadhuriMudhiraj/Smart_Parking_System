# 🚗 Smart Parking System

A web-based Smart Parking Management System built using **Python (Flask)** and **SQLite** to efficiently manage vehicle parking, slot allocation, entry/exit records, and billing.
## Screenshots

### Signup Page
![Signup Page](images/signup.png)
### Login Page
![Login Page](images/loginpage.png)
### Dashboard
![DashBoard](<images/dashboard .png>)
### Park Vehicle
![park Vehicle](<images/park_vehicle .png>)
### Parked Vehicle
![parked Vehicle](<images/parked_vehicles .png>)
### Parking Layout
![parking layout](<images/parking_layout .png>)

### History Page
![History](screenshots/history.png)
## 📌 Project Overview
The Smart Parking System helps automate parking operations by:
- Managing parking slots
- Tracking vehicle entries and exits
- Generating parking fees
- Maintaining parking history
- Monitoring slot availability in real-time
This project reduces manual work and improves parking management efficiency.

---
## ✨ Features
### 👤 User Authentication
- User Signup
- User Login
- Secure Session Management
- Logout functionality
### 🚘 Vehicle Parking
- Add vehicle details
- Automatic slot allocation
- Prevent duplicate parking entries
- Detect parking full condition
### 🅿 Parking Layout
- Visual representation of all parking slots
- Shows occupied and available slots
### 📋 Vehicle Management
- View all parked vehicles
- Track vehicle details
### 🚪 Vehicle Exit System
- Remove vehicle from parking
- Calculate parking fee automatically
- Store vehicle history
### 📜 Parking History
- Displays all previous vehicle records
- Entry time
- Exit time
- Fee collected
### 📊 Dashboard
- Total parking slots
- Occupied slots
- Available slots
- Total revenue generated
---
## 🛠 Technologies Used
- **Python**
- **Flask**
- **SQLite3**
- **HTML**
- **CSS**
- **Jinja2 Templates**

---
## 📂 Project Structure

```bash
Smart_Parking_System/
│── app.py
│── parking.db
│── templates/
│   │── login.html
│   │── signup.html
│   │── dashboard.html
│   │── parking_layout.html
│   │── park_vehicle.html
│   │── slots.html
│   │── exit_vehicle.html
│   │── history.html
│── static/
│   │── style.css
│── README.md
```

---
## ⚙ Installation & Setup
### 1️⃣ Clone the repository

```bash
git clone https://github.com/MadhuriMudhiraj/Smart_Parking_System.git
```
### 2️⃣ Navigate to project folder

```bash
cd Smart_Parking_System
```
### 3️⃣ Install dependencies

```bash
pip install flask
```
### 4️⃣ Run the application

```bash
python app.py
```
### 5️⃣ Open in browser

```bash
http://127.0.0.1:5000/
```

---
## 🗄 Database Tables
### Users Table
Stores registered user details.
| Field | Type |
|---|---|
| id | Integer |
| username | Text |
| password | Text |

### Vehicles Table
Stores currently parked vehicles.
| Field | Type |
|---|---|
| id | Integer |
| vehicle_number | Text |
| owner_name | Text |
| vehicle_type | Text |
| slot_number | Integer |
| entry_time | Text |

### History Table
Stores exited vehicle details.
| Field | Type |
|---|---|
| id | Integer |
| vehicle_number | Text |
| owner_name | Text |
| vehicle_type | Text |
| slot_number | Integer |
| entry_time | Text |
| exit_time | Text |
| fee | Integer |

---

## 🔮 Future Enhancements

- Online slot booking
- QR code-based vehicle entry
- Payment gateway integration
- Admin dashboard
- Email/SMS notifications
- Camera-based vehicle detection

---
## 👩‍💻 Author
**Madhuri Mudhiraj**  
CSE Student | Python Developer | Data Analyst

---
## 📜 License
This project is for educational purposes.