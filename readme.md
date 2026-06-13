# README.md

# Photofolio - Django Photography Portfolio Website

## Project Overview

Photofolio is a modern photography portfolio website developed using the Django Framework. The project is designed to showcase photography work, galleries, services, and contact information through a clean and responsive user interface.

The website follows Django best practices by implementing Template Inheritance, Static File Management, and Class-Based Views (CBV) for better code organization, maintainability, and scalability.

---

## Features

### Frontend Features

* Responsive and Modern Design
* Photography Portfolio Showcase
* Professional Gallery Section
* Gallery Single Page View
* About Page
* Services Page
* Contact Page
* Starter Page
* Reusable Base Template
* Smooth Navigation
* Mobile-Friendly Layout

### Django Features

* Django Project Setup
* Application Configuration
* Template Inheritance
* Static File Management
* Class-Based Views (CBV)
* URL Routing
* Organized Project Structure
* Easy Maintenance and Scalability

---

## Technologies Used

* Python
* Django
* HTML5
* CSS3
* JavaScript
* Bootstrap
* Django Template Language (DTL)

---

## Project Structure

```text
photofolio/
│
├── manage.py
│
├── photofolio/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── website/
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── about.html
│   │   ├── services.html
│   │   ├── contact.html
│   │   ├── gallery.html
│   │   ├── gallery-single.html
│   │   └── starter-page.html
│   │
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── README.md
```

---

## Pages Included

| Page           | Description                             |
| -------------- | --------------------------------------- |
| Home           | Main landing page                       |
| About          | Photographer information                |
| Services       | Photography services                    |
| Gallery        | Portfolio gallery showcase              |
| Gallery Single | Individual gallery details              |
| Contact        | Contact information and inquiry section |
| Starter Page   | Additional template page                |
| Base Template  | Common layout for all pages             |

---

## Django Concepts Implemented

### 1. Static Files Management

All CSS, JavaScript, and Images are managed through Django Static Files.

```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
<script src="{% static 'js/main.js' %}"></script>
<img src="{% static 'images/photo.jpg' %}" alt="">
```

---

### 2. Template Inheritance

A common `base.html` template is used across all pages to avoid code duplication.

```html
{% extends 'base.html' %}

{% block content %}
Page Content Here
{% endblock %}
```

---

### 3. Class-Based Views (CBV)

All pages are rendered using Django Class-Based Views.

```python
from django.views.generic import TemplateView

class HomeView(TemplateView):
    template_name = "index.html"
```

---

### 4. URL Routing

```python
from django.urls import path
from .views import HomeView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
]
```

---

## Installation Guide

### Step 1: Clone Repository

```bash
git clone https://github.com/your-username/photofolio.git
```

### Step 2: Navigate to Project Folder

```bash
cd photofolio
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install django
```

### Step 6: Run Migrations

```bash
python manage.py migrate
```

### Step 7: Start Development Server

```bash
python manage.py runserver
```

### Step 8: Open Browser

```text
http://127.0.0.1:8000/
```

---

## Learning Objectives

This project helped in understanding:

* Django Project Setup
* Django Application Structure
* Static Files Configuration
* Template Inheritance
* Class-Based Views
* URL Routing
* Frontend Integration with Django
* Website Structure Management

---

## Future Enhancements

* Dynamic Gallery using Database
* User Authentication
* Admin Dashboard Customization
* Contact Form Backend Integration
* Image Upload System
* Search Functionality
* Portfolio Categories
* Deployment on Cloud Server

---

## Author

**Dharvi Prajapati**

Python & Django Developer

---

## License

This project is developed for educational and portfolio purposes. Feel free to use and modify it for learning and personal projects.

---

### Project Status

✅ Project Setup Completed
✅ Static Files Configured
✅ Template Inheritance Implemented
✅ Class-Based Views Implemented
✅ Responsive UI Integrated
✅ Portfolio Pages Created

