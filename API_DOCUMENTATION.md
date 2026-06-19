# Wizard Tech Hub - Django Website

A comprehensive Django-based website and API for a tech services company featuring a blog, portfolio, services, bookings, and e-store.

## Features

- **Blog System**: Create and manage blog posts with categories and tags
- **Portfolio**: Showcase projects with technologies and links
- **Services**: List and manage services with pricing
- **Bookings System**: Allow customers to book services
- **E-Store**: Product listing and management
- **User Management**: Custom user model with role-based access
- **REST API**: Complete REST API with authentication
- **Admin Interface**: Comprehensive Django admin panel

## Technology Stack

- **Framework**: Django 5.1+
- **API**: Django REST Framework 3.15+
- **Database**: PostgreSQL (with SQLite support)
- **Task Queue**: Celery + Redis
- **Authentication**: Token-based (DRF)
- **Storage**: Pillow for image handling
- **Rich Text**: Django CKEditor
- **Filtering**: django-filter

## Setup & Installation

### 1. Clone & Install Dependencies

```bash
git clone <repository-url>
cd wizad
pip install -r requirements.txt
```

### 2. Environment Configuration

Create a `.env` file in the project root:

```env
# Django Settings
SECRET_KEY=your-secure-secret-key-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# Database (Optional - defaults to SQLite)
# DATABASE_URL=postgresql://user:password@localhost:5432/wizad

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
DEFAULT_FROM_EMAIL=Wizard Tech Hub <noreply@wizardtechhub.local>

# Redis (for Celery)
REDIS_URL=redis://localhost:6379/0

# OpenAI (if using AI features)
# OPENAI_API_KEY=your-api-key
```

### 3. Database Migrations

```bash
python manage.py migrate
```

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

### 5. Collect Static Files

```bash
python manage.py collectstatic
```

### 6. Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## Project Structure

```
wizad/
├── apps/
│   ├── accounts/       # User management & authentication
│   ├── api/            # REST API endpoints
│   ├── blog/           # Blog system
│   ├── bookings/       # Service booking system
│   ├── core/           # Core views (home, about)
│   ├── dashboard/      # User dashboard
│   ├── portfolio/      # Portfolio & projects
│   ├── services/       # Services management
│   └── store/          # E-commerce products
├── config/             # Django configuration
├── static/             # CSS, JS, images
├── templates/          # HTML templates
└── manage.py
```

## API Documentation

### Base URL
```
http://localhost:8000/api/
```

### Authentication Endpoints

#### Register
```
POST /api/auth/register/
{
  "username": "newuser",
  "email": "user@example.com",
  "password": "securepass123",
  "password2": "securepass123",
  "first_name": "John",
  "last_name": "Doe"
}
```

#### Login
```
POST /api/auth/login/
{
  "username": "youruser",
  "password": "yourpassword"
}
```

#### Get Current User
```
GET /api/auth/me/
Authorization: Token YOUR_TOKEN_HERE
```

#### Logout
```
POST /api/auth/logout/
Authorization: Token YOUR_TOKEN_HERE
```

### Content Endpoints (Public)

#### Blog Posts
```
GET /api/posts/                          # List all posts
GET /api/posts/?search=django            # Search posts
GET /api/posts/?ordering=-created_at     # Sort by date
GET /api/posts/{id}/                     # Get specific post
```

#### Projects
```
GET /api/projects/
GET /api/projects/?is_featured=true
GET /api/projects/?search=machine-learning
GET /api/projects/{id}/
```

#### Services
```
GET /api/services/
GET /api/services/?booking_enabled=true
GET /api/services/?search=web%20development
GET /api/services/{id}/
```

#### Products
```
GET /api/products/
GET /api/products/?search=laptop
GET /api/products/?ordering=price
GET /api/products/{id}/
```

### Booking Endpoints (Authenticated)

#### Create Booking
```
POST /api/bookings/
Authorization: Token YOUR_TOKEN_HERE
{
  "service_name": "Web Development",
  "scheduled_for": "2024-07-01T10:00:00Z",
  "device_details": "MacBook Pro 16\"",
  "issue_description": "Need a custom website"
}
```

#### Get My Bookings
```
GET /api/bookings/my_bookings/
Authorization: Token YOUR_TOKEN_HERE
```

#### List All Bookings (Staff Only)
```
GET /api/bookings/
Authorization: Token YOUR_TOKEN_HERE
```

#### Update Booking
```
PATCH /api/bookings/{id}/
Authorization: Token YOUR_TOKEN_HERE
{
  "status": "approved"
}
```

## Admin Interface

Access the Django admin at `/admin/` with your superuser credentials.

- Manage Posts, Projects, Services, Products
- View and manage Bookings
- Manage Users and Roles
- Configure Site Settings

## Common Tasks

### Create Sample Data

```bash
python manage.py shell
```

```python
from blog.models import Category, Post, Tag
from portfolio.models import Project, ProjectCategory

# Create blog category
cat = Category.objects.create(name="Django", slug="django")

# Create blog post
Post.objects.create(
    title="Getting Started with Django",
    slug="getting-started-django",
    excerpt="Learn the basics",
    body="Full content here",
    category=cat,
    status="published"
)
```

### Export Data

```bash
python manage.py dumpdata > backup.json
```

### Load Data

```bash
python manage.py loaddata backup.json
```

## Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn config.wsgi
```

### Using Docker

```bash
docker build -t wizad .
docker run -p 8000:8000 wizad
```

### Environment Variables for Production

```env
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:pass@host:5432/wizad
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
```

## Testing

```bash
python manage.py test
```

## Troubleshooting

### Migrations

```bash
# Makemigrations for all apps
python manage.py makemigrations

# Show pending migrations
python manage.py showmigrations

# Migrate specific app
python manage.py migrate accounts
```

### Static Files

```bash
# Collect all static files
python manage.py collectstatic --clear --noinput

# Find a specific static file
python manage.py findstatic site.css
```

## Contributing

1. Create a new branch for your feature
2. Make your changes
3. Write tests
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.
