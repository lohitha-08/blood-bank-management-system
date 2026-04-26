
# 🩸 BloodVault - Blood Bank Management System

A web-based Blood Bank Management System designed to manage donors, patients, and blood stock efficiently in real-time.

# 📌 Project Overview

BloodVault is developed to replace manual blood bank processes with an automated, centralized system. It helps in managing donor records, patient requests, and blood stock with improved accuracy and transparency.


# 🚀 Features

### 👨‍⚕️ Admin

* Manage donors & patients
* Approve / reject blood requests
* Update blood stock
* View reports & history

### 🧑‍🤝‍🧑 Donor

* Register & login
* Donate blood
* View donation history

### 🏥 Patient

* Register & login
* Request blood
* Track request status



## Installation

## Installation

1. Clone the repository:

```bash
git clone https://github.com/lohitha-08/bloodvault.git
```

2. Navigate to the project folder:

```bash
cd bloodvault
```

3. Create virtual environment (recommended):

```bash
python -m venv venv
```

4. Activate virtual environment:

* Windows:

```bash
venv\Scripts\activate
```

* Mac/Linux:

```bash
source venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Apply migrations:

```bash
python manage.py migrate
```

7. Create superuser (admin):

```bash
python manage.py createsuperuser
```

8. Run the server:

```bash
python manage.py runserver
```

9. Open in browser:

```
http://127.0.0.1:8000/
```
## Requirements

* Python 3.8+
* Django 4.x
* SQLite (default DB)

### Python Dependencies (example)

```bash
Django==4.2
```

## Demo

https://github.com/user-attachments/assets/bdc7b891-cfc5-4a1e-9907-8447f23f6f04

## 🛠️Technologies Used

* **Frontend:** HTML, CSS, JavaScript, Bootstrap
* **Backend:** Python, Django
* **Database:** SQLite

##  🎯 Project Impact
Reduces manual errors in blood management
Provides real-time stock visibility
Improves emergency response time
Enhances transparency between donors, patients, and admins

##  ⚠️ Limitations
Uses SQLite (not ideal for large-scale systems)
No SMS/Email notification system
Basic authentication (no advanced security yet)

## 🔮 Future Enhancements
* 📩 SMS & Email Notifications
* 🏥 Hospital integration
* 📊 Analytics dashboard
* 🔐 Advanced security (2FA, encryption)
* 🗄 Upgrade to PostgreSQL

## Author

Lohitha V

## Support

If you like this project, give it a ⭐ on GitHub!
