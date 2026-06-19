"""
Startup checklist and quick reference for Wizard Tech Hub
"""

## ✅ Initial Setup Checklist

1. **Environment Setup**
   - [ ] Copy `.env.example` to `.env`
   - [ ] Update SECRET_KEY in .env
   - [ ] Set DEBUG=False for production
   - [ ] Configure ALLOWED_HOSTS

2. **Dependencies**
   - [ ] Run `pip install -r requirements.txt`
   - [ ] Verify all packages installed successfully

3. **Database Setup**
   - [ ] Run `python manage.py migrate`
   - [ ] Create superuser: `python manage.py createsuperuser`

4. **Static Files**
   - [ ] Run `python manage.py collectstatic`

5. **Testing**
   - [ ] Visit http://localhost:8000 (home page)
   - [ ] Visit http://localhost:8000/admin (admin panel)
   - [ ] Visit http://localhost:8000/api (API root)

## 🚀 Quick Start Commands

```bash
# Development
python manage.py runserver

# Create migration
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Django shell
python manage.py shell

# Create superuser
python manage.py createsuperuser

# Run tests
python manage.py test

# Collect static files
python manage.py collectstatic
```

## 📚 API Quick Reference

### Postman Collection

1. **Register User**
   ```
   POST http://localhost:8000/api/auth/register/
   Content-Type: application/json
   
   {
     "username": "testuser",
     "email": "test@example.com",
     "password": "testpass123",
     "password2": "testpass123"
   }
   ```

2. **Login**
   ```
   POST http://localhost:8000/api/auth/login/
   Content-Type: application/json
   
   {
     "username": "testuser",
     "password": "testpass123"
   }
   ```

3. **Create Booking (Authenticated)**
   ```
   POST http://localhost:8000/api/bookings/
   Authorization: Token <TOKEN_FROM_LOGIN>
   Content-Type: application/json
   
   {
     "service_name": "Web Development",
     "scheduled_for": "2024-07-01T10:00:00Z",
     "device_details": "Details here",
     "issue_description": "Issue description"
   }
   ```

## 🔐 Security Checklist for Production

- [ ] Set DEBUG=False
- [ ] Generate new SECRET_KEY
- [ ] Set SECURE_SSL_REDIRECT=True
- [ ] Set SESSION_COOKIE_SECURE=True
- [ ] Set CSRF_COOKIE_SECURE=True
- [ ] Use environment variables for all secrets
- [ ] Set ALLOWED_HOSTS correctly
- [ ] Use PostgreSQL instead of SQLite
- [ ] Configure HTTPS/SSL
- [ ] Set up proper logging
- [ ] Enable CORS if needed
- [ ] Implement rate limiting
- [ ] Set up backups

## 📦 Deployment Options

### Using Gunicorn + Nginx
```bash
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker
```bash
docker build -t wizad .
docker run -p 8000:8000 wizad
```

### Using PaaS (Heroku, Railway, etc.)
- Configure DATABASE_URL
- Add Procfile
- Deploy with git push

## 🐛 Debugging Tips

1. **Check migrations**
   ```bash
   python manage.py showmigrations
   ```

2. **View SQL queries**
   Add to settings.py:
   ```python
   LOGGING = {
       'version': 1,
       'handlers': {
           'console': {
               'class': 'logging.StreamHandler',
           },
       },
       'loggers': {
           'django.db.backends': {
               'handlers': ['console'],
               'level': 'DEBUG',
           },
       },
   }
   ```

3. **Check installed apps**
   ```bash
   python manage.py shell
   from django.apps import apps
   print(apps.get_app_configs())
   ```

## 📝 Common Issues & Solutions

### Issue: Static files not loading
**Solution**: Run `python manage.py collectstatic`

### Issue: Migration conflicts
**Solution**: Delete conflicting migrations and `db.sqlite3`, then re-migrate

### Issue: 404 on API endpoints
**Solution**: Check urls.py routing and ensure 'rest_framework' is in INSTALLED_APPS

### Issue: Token not working
**Solution**: Ensure request header is `Authorization: Token YOUR_TOKEN`

## 🔗 Important URLs

- Admin: `/admin/`
- Home: `/`
- API Root: `/api/`
- Blog: `/blog/`
- Portfolio: `/portfolio/`
- Services: `/services/`
- Store: `/store/`
- Bookings: `/bookings/`

## 🎯 Next Steps

1. **Add More Content**
   - Create blog posts
   - Add portfolio projects
   - List services
   - Add products

2. **Customize**
   - Update templates
   - Add custom CSS
   - Configure email backend
   - Set up task queue (Celery)

3. **Integrate**
   - Add payment processor
   - Set up analytics
   - Configure email notifications
   - Add search functionality

4. **Deploy**
   - Choose hosting provider
   - Configure domain
   - Set up SSL/HTTPS
   - Configure email service
