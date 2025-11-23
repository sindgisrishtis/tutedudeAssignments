📘 REST API Project Using Django & Django REST Framework
This project is an implementation of Module 20: REST APIs Using Django, covering API creation, authentication, pagination, permissions, filtering, searching, and ordering.
It includes all 12 concepts taught in the module with working screenshots and code.
🔧 Tech Stack
Python 3
Django 5
Django REST Framework
Django Filter
Token Authentication
SQLite Database
📁 Project Structure
myapi_project/
│
├── api/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── filters.py
│   ├── permissions.py
│   ├── admin.py
│   └── home.py
│
├── myapi_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── db.sqlite3
└── manage.py

📌 API Endpoints
Method	Endpoint	Description
GET	/api/hello/	Hello world response
GET	/api/posts/	List all posts + filtering/search/ordering
POST	/api/posts/	Create a new post (requires token)
GET	/api/posts/<id>/	Retrieve a single post
PUT/PATCH	/api/posts/<id>/	Update your own post
DELETE	/api/posts/<id>/	Delete your own post
🔑 Authentication
Use token authentication:
Authorization: Token your_token_here
To generate token:
python manage.py drf_create_token <username>
🛠 Setup Instructions
1. Clone the project
git clone <your-repo-link>
cd assignment9
2. Create a virtual environment
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
pip install django djangorestframework django-filter djangorestframework-simplejwt
4. Run migrations
python manage.py makemigrations
python manage.py migrate
5. Create superuser
python manage.py createsuperuser
6. Start the server
python manage.py runserver

