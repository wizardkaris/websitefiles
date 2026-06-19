# Wizard Tech Hub - Developer Quick Reference

## 🚀 Get Started in 5 Minutes

```bash
# 1. Clone and install
git clone <repo>
cd wizad
pip install -r requirements.txt

# 2. Setup environment
cp .env.example .env
# Edit .env with your settings

# 3. Setup database
python manage.py migrate
python manage.py createsuperuser

# 4. Run server
python manage.py runserver

# 5. Visit
# Admin: http://localhost:8000/admin
# API: http://localhost:8000/api
# Site: http://localhost:8000
```

---

## 📝 Common Development Tasks

### Create New Blog Post
```python
python manage.py shell
from blog.models import Post, Category
cat = Category.objects.get_or_create(name="Django", slug="django")[0]
Post.objects.create(
    title="My First Post",
    slug="my-first-post",
    body="Content here",
    category=cat,
    status="published"
)
```

### Add Portfolio Project
```python
from portfolio.models import Project, ProjectCategory
cat = ProjectCategory.objects.get_or_create(name="Web", slug="web")[0]
Project.objects.create(
    title="My Website",
    slug="my-website",
    category=cat,
    description="A great project",
    technologies="Django, React, PostgreSQL"
)
```

### Create Service
```python
from services.models import Service
Service.objects.create(
    name="Web Development",
    slug="web-development",
    description="Custom web apps",
    price=5000,
    booking_enabled=True
)
```

---

## 🔌 API Testing Examples

### Using cURL

**Register:**
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "email": "john@example.com",
    "password": "secure123",
    "password2": "secure123"
  }'
```

**Login:**
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "john", "password": "secure123"}'
```

**Create Booking (with token):**
```bash
curl -X POST http://localhost:8000/api/bookings/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "service_name": "Web Dev",
    "scheduled_for": "2024-07-01T10:00:00Z",
    "device_details": "Laptop",
    "issue_description": "Need a website"
  }'
```

**Search Posts:**
```bash
curl "http://localhost:8000/api/posts/?search=django&ordering=-created_at"
```

### Using Python Requests

```python
import requests

BASE_URL = "http://localhost:8000/api"

# Register
response = requests.post(f"{BASE_URL}/auth/register/", json={
    "username": "john",
    "email": "john@example.com",
    "password": "secure123",
    "password2": "secure123"
})
token = response.json()['token']

# Create booking
headers = {"Authorization": f"Token {token}"}
response = requests.post(f"{BASE_URL}/bookings/", 
    headers=headers,
    json={
        "service_name": "Web Development",
        "scheduled_for": "2024-07-01T10:00:00Z",
        "device_details": "MacBook",
        "issue_description": "Custom website needed"
    }
)
```

---

## 📱 API Query Cheat Sheet

### Search
```
GET /api/posts/?search=django
GET /api/projects/?search=machine
GET /api/services/?search=development
```

### Filter
```
GET /api/posts/?status=published&category=1
GET /api/projects/?is_featured=true
GET /api/products/?is_active=true
```

### Sort
```
GET /api/posts/?ordering=-created_at
GET /api/products/?ordering=price
GET /api/projects/?ordering=title
```

### Combine
```
GET /api/posts/?search=django&ordering=-created_at&status=published
GET /api/projects/?is_featured=true&ordering=title&search=web
```

---

## 🛠️ Django Management Commands

```bash
# Database
python manage.py migrate                # Apply migrations
python manage.py makemigrations         # Create migrations
python manage.py showmigrations         # Show migration status
python manage.py sqlmigrate app 0001    # Show SQL for migration

# Data
python manage.py dumpdata > backup.json # Backup data
python manage.py loaddata backup.json   # Restore data
python manage.py flush                  # Clear database

# Files
python manage.py collectstatic          # Collect static files
python manage.py findstatic site.css    # Find static file
python manage.py clearsessions          # Clear expired sessions

# Development
python manage.py shell                  # Interactive shell
python manage.py createsuperuser        # Create admin user
python manage.py changepassword user    # Change user password

# Debugging
python manage.py runserver              # Run dev server
python manage.py runserver 0.0.0.0:8000 # Run on different port
python manage.py test                   # Run tests
python manage.py check                  # Check for errors
```

---

## 🐳 Docker Commands

```bash
# Build & Run
docker-compose up -d                # Start all services
docker-compose down                 # Stop all services
docker-compose logs -f web          # View logs
docker-compose ps                   # Show running containers

# Database
docker-compose exec db psql -U postgres -d wizad
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser

# Debugging
docker-compose exec web python manage.py shell
docker-compose exec web python manage.py check
docker exec wizad-db pg_dump -U postgres wizad > backup.sql
```

---

## 📂 File Organization

```
Create new app:
  python manage.py startapp myapp
  
Add app to INSTALLED_APPS in settings.py

Structure for each app:
  myapp/
  ├── models.py        # Define models
  ├── views.py         # Regular views
  ├── serializers.py   # DRF serializers
  ├── viewsets.py      # DRF viewsets
  ├── urls.py          # URL patterns
  ├── admin.py         # Admin config
  ├── apps.py          # App config
  └── migrations/      # Database migrations
```

---

## 🔑 Important Files to Know

| File | Purpose |
|------|---------|
| `settings.py` | All Django configuration |
| `urls.py` | URL routing (both root and app-level) |
| `models.py` | Database model definitions |
| `views.py` | Business logic |
| `serializers.py` | DRF data serialization |
| `admin.py` | Django admin interface |
| `requirements.txt` | Python dependencies |
| `.env` | Environment variables (SECRET!) |
| `.gitignore` | What to exclude from git |

---

## 🧠 Architecture

```
User Request
  ↓
urls.py (routing)
  ↓
views.py / viewsets.py (logic)
  ↓
serializers.py (data validation)
  ↓
models.py (database)
  ↓
Database
  ↓
Response (JSON for API, HTML for web)
```

---

## 🔐 Security Reminders

- ❌ Never commit `.env` file
- ❌ Never hardcode secrets in code
- ✅ Use environment variables
- ✅ Keep `SECRET_KEY` secret
- ✅ Set `DEBUG=False` in production
- ✅ Use HTTPS in production
- ✅ Keep dependencies updated
- ✅ Validate all user input

---

## 🐛 Debugging Tips

### Check what queries are running
```python
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as context:
    # code here
    print(len(context), "queries")
    for q in context:
        print(q['sql'])
```

### Profile performance
```python
import time
start = time.time()
# code
print(f"Took {time.time() - start:.2f}s")
```

### Print SQL for a queryset
```python
from django.db.models import Q
qs = Post.objects.filter(Q(title__icontains="django"))
print(qs.query)
```

---

## 📞 Getting Help

1. Check `API_DOCUMENTATION.md` for API details
2. Check `STARTUP_GUIDE.md` for setup help
3. Check `COMPLETION_SUMMARY.md` for overview
4. Check Django docs: https://docs.djangoproject.com/
5. Check DRF docs: https://www.django-rest-framework.org/

---

**Happy Coding! 🚀**
