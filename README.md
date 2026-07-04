# Student Management System (Flask + MySQL)

## Project Overview

This is a simple **Student Management System** built using:

* **Frontend:** HTML
* **Backend:** Python (Flask)
* **Database:** MySQL

The application allows users to:

* Login
* Add a student
* View all students
* Update student details
* Delete student details
* Logout

---

# Technology Stack

* Python 3.x
* Flask
* MySQL
* mysql-connector-python
* HTML

---

# Project Structure

```
StudentApp/
│
├── app.py
├── requirements.txt
│
├── templates/
│   ├── login.html
│   ├── index.html
│   └── edit.html
│
└── README.md
```

---

# Database

## Database Name

```
studentdb
```

---

## Students Table

```sql
CREATE TABLE students(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);
```

---

## Users Table

```sql
CREATE TABLE users(
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(100)
);
```

Insert a sample user:

```sql
INSERT INTO users(username,password)
VALUES('admin','admin123');
```

---

# Install Required Packages

```bash
pip install flask
pip install mysql-connector-python
```

or

```bash
pip install -r requirements.txt
```

---

# Configure Database Connection

Open **app.py**

```python
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="studentdb"
    )
```

Replace the username and password with your MySQL credentials if necessary.

---

# Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# Application Workflow

```
Login Page
      │
      ▼
Validate User
      │
      ▼
Student Dashboard
      │
      ├───────────────┐
      │               │
      ▼               ▼
 Add Student     View Students
      │               │
      └──────┬────────┘
             ▼
     Student Records
             │
      ┌──────┴───────┐
      ▼              ▼
   Update         Delete
      │              │
      └──────┬───────┘
             ▼
      Updated Records
```

---

# Routes

| Route          | Method | Description          |
| -------------- | ------ | -------------------- |
| `/`            | GET    | Login page           |
| `/login`       | POST   | Validate login       |
| `/students`    | GET    | Display all students |
| `/submit`      | POST   | Insert a new student |
| `/edit/<id>`   | GET    | Open update page     |
| `/update/<id>` | POST   | Update student       |
| `/delete/<id>` | GET    | Delete student       |
| `/logout`      | GET    | Logout user          |

---

# CRUD Operations

### Create

Insert a new student into the database.

```
User → Form → Flask → INSERT → MySQL
```

---

### Read

Retrieve all student records.

```
Browser → Flask → SELECT → MySQL
```

---

### Update

Edit an existing student's information.

```
Select Student
      │
      ▼
Edit Form
      │
      ▼
UPDATE students
```

---

### Delete

Delete a student record.

```
Click Delete
      │
      ▼
DELETE FROM students
```

---

# Login Process

```
Username + Password
         │
         ▼
Flask receives data
         │
         ▼
Checks users table
         │
    ┌────┴────┐
    │         │
 Valid     Invalid
    │         │
    ▼         ▼
Dashboard   Login Page
```

---

# Features

* User Login
* Student Registration
* Display Student Records
* Edit Student Details
* Delete Student Records
* Logout
* MySQL Database Integration

---

# Future Improvements

* Password hashing
* User registration
* Search students
* Pagination
* Bootstrap UI
* Form validation
* Flash success/error messages
* Student photo upload
* Role-based authentication (Admin/User)
* REST API support

---

# Author

**Esh**
