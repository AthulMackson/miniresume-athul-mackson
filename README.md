# Mini Resume Collector API

A lightweight REST API built using FastAPI to collect and store candidate resume details in memory.  
This application demonstrates structured REST endpoints, input validation, and clean project organization.

---

## 🚀 Tech Stack

- Python 3.14.3
- FastAPI
- Uvicorn
- Pydantic

---

## 📦 Setup & Installation

### 1️⃣ Clone the Repository

git clone https://github.com/AthulMackson/miniresume-athul-mackson.git  
cd miniresume-athul-mackson  

### 2️⃣ Create a Virtual Environment

python -m venv venv  

### 3️⃣ Activate the Virtual Environment (Windows)

venv\Scripts\activate  

### 4️⃣ Install Dependencies

pip install -r requirements.txt  

---

## ▶️ Running the Application

Start the FastAPI server:

uvicorn main:app --reload  

The application will run at:

http://127.0.0.1:8000  

Interactive API documentation (Swagger UI):

http://127.0.0.1:8000/docs  

---

## 📌 API Endpoints

### 1️⃣ Health Check

**GET /health**

Response:

{
  "status": "ok"
}

---

### 2️⃣ Add Resume

**POST /resumes**

Request Body:

{
  "name": "Athul",
  "email": "athul@gmail.com",
  "phone": "9876543210",
  "skills": ["Python", "FastAPI"],
  "experience": 2
}

Response (201 Created):

{
  "message": "Resume added successfully",
  "data": {
    "name": "Athul",
    "email": "athul@gmail.com",
    "phone": "9876543210",
    "skills": ["Python", "FastAPI"],
    "experience": 2
  }
}

---

### 3️⃣ Get All Resumes

**GET /resumes**

Response:

[
  {
    "name": "Athul",
    "email": "athul@gmail.com",
    "phone": "9876543210",
    "skills": ["Python", "FastAPI"],
    "experience": 2
  }
]

---

## 📝 Key Notes

- Resume data is stored in memory (no database integration).
- Input validation is implemented using Pydantic models.
- REST status codes follow standard HTTP conventions.
- The FastAPI application instance is named `app` as required.
- A health check endpoint (`/health`) is implemented as specified in the assignment.

---