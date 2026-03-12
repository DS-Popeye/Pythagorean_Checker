# Python Pythagorean Web Server

A simple Python web-based application that implements a login system and checks whether three numbers satisfy the Pythagorean Theorem.

This project is built **without using frameworks like Flask or Django**. It uses Python's built-in **http.server** module to create a lightweight web server.

---

note: After click live demo please refresh page 3-4 time for load the website.

[![Live Demo](https://img.shields.io/badge/Live-Demo-green)](https://pythagorean-checker.onrender.com)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Repository-blue)](https://github.com/DS-Popeye/Pythagorean_Checker)

---

# Live Demo

You can try the application here:

https://pythagorean-checker.onrender.com

---

# Features

- Simple login system
- Username validation
- Password validation containing **SWUSTCST**
- Pythagorean theorem checker
- Modern UI using **Tailwind CSS**
- Implemented using pure Python and JavaScript
- Built using Python's built-in **http.server** module

---

# Project Structure

```
Pythagorean_Checker
│
├── Pythagorean.py     # Main Python server
├── requirements.txt   # Deployment dependency file
└── README.md          # Project documentation
```

---

# How the System Works

## 1. Login System

The system validates the username and password before allowing access.

### Username Rules

- Must be exactly **6 characters**
- Must **not start with a number**
- Must **not contain only numbers**

Example valid usernames:

```
abc123
hello1
swust1
```

Invalid usernames:

```
123456
1abcd2
abc
```

---

### Password Rules

The password must contain the keyword:

```
SWUSTCST
```

Example valid passwords:

```
abcSWUSTCST
SWUSTCST123
testSWUSTCSTpass
```

---

## 2. Pythagorean Checker

After successful login, the user can input three numbers **a, b, and c**.

The system checks whether they satisfy the Pythagorean equation:

```
a² + b² = c²
```

Example:

```
a = 3
b = 4
c = 5
```

Result:

```
3² + 4² = 9 + 16 = 25 = 5²
```

Therefore, these numbers form a **Pythagorean triple**.

---

# Installation

Clone the repository:

```bash
git clone https://github.com/DS-Popeye/Pythagorean_Checker.git
```

Navigate to the project folder:

```bash
cd Pythagorean_Checker
```

---

# Running the Application Locally

Run the Python server:

```bash
python Pythagorean.py
```

The server will start at:

```
http://127.0.0.1:8000
```

Open this URL in your web browser.

---

# Deployment

This application is deployed using **Render** and connected directly to **GitHub** for automatic deployment.

Deployment platform:

Render

Live application:

https://pythagorean-checker.onrender.com

---

# Technologies Used

- Python
- http.server module
- JavaScript (Fetch API)
- Tailwind CSS
- Render (Cloud Deployment)
- GitHub (Version Control)

---

# API Endpoints

## Login

**Endpoint**

```
POST /login
```

**Request**

```json
{
  "username": "abc123",
  "password": "SWUSTCST123"
}
```

**Response**

```json
{
  "success": true,
  "message": "Login successful."
}
```

---

## Pythagorean Check

**Endpoint**

```
POST /pythagorean
```

**Request**

```json
{
  "a": 3,
  "b": 4,
  "c": 5
}
```

**Response**

```json
{
  "success": true,
  "message": "These numbers are Pythagorean."
}
```

---

# Learning Purpose

This project demonstrates:

- Building a web server using pure Python
- Handling HTTP GET and POST requests
- Creating REST-style API endpoints
- Connecting frontend and backend without frameworks
- Deploying Python applications to the cloud

---

# Author

**MD RABIUL AWAL SHUVO**

GitHub: https://github.com/DS-Popeye