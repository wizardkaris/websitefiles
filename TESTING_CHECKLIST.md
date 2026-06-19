# Wizard Tech Hub - Testing & Validation Checklist

## ✅ Pre-Launch Testing

### Phase 1: Setup & Dependencies
- [ ] Virtual environment activated
- [ ] `pip install -r requirements.txt` completed successfully
- [ ] `.env` file created and configured
- [ ] No import errors when running `python manage.py check`
- [ ] All installed apps listed without errors

### Phase 2: Database & Models
- [ ] `python manage.py makemigrations` runs without errors
- [ ] `python manage.py migrate` completes successfully
- [ ] No migration conflicts
- [ ] Database file created (db.sqlite3 or PostgreSQL connection works)
- [ ] `python manage.py shell` loads without errors

### Phase 3: Admin Interface
- [ ] Superuser created: `python manage.py createsuperuser`
- [ ] Can login to `/admin/`
- [ ] All apps visible in admin (accounts, blog, portfolio, services, store, bookings)
- [ ] Can create/edit objects in each app
- [ ] Filtering and search work in admin lists
- [ ] Slug fields auto-populate

### Phase 4: Development Server
- [ ] `python manage.py runserver` starts without errors
- [ ] Home page loads at `http://localhost:8000`
- [ ] Static files load (CSS, JS)
- [ ] Templates render correctly
- [ ] No 500 errors in console

### Phase 5: API Endpoints - Public Content

#### Blog API
```bash
# List posts
curl http://localhost:8000/api/posts/
✓ Returns 200 with list of posts

# Search posts
curl "http://localhost:8000/api/posts/?search=test"
✓ Returns filtered results

# Sort posts
curl "http://localhost:8000/api/posts/?ordering=-created_at"
✓ Returns sorted results

# Get single post
curl http://localhost:8000/api/posts/1/
✓ Returns 200 with post details
```

#### Projects API
```bash
curl http://localhost:8000/api/projects/
✓ Returns 200

curl "http://localhost:8000/api/projects/?is_featured=true"
✓ Returns filtered results
```

#### Services API
```bash
curl http://localhost:8000/api/services/
✓ Returns 200

curl "http://localhost:8000/api/services/?booking_enabled=true"
✓ Returns filtered results
```

#### Products API
```bash
curl http://localhost:8000/api/products/
✓ Returns 200

curl "http://localhost:8000/api/products/?search=product"
✓ Returns filtered results
```

### Phase 6: API Endpoints - Authentication

#### Register Endpoint
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123",
    "password2": "testpass123",
    "first_name": "Test",
    "last_name": "User"
  }'
✓ Returns 201 Created
✓ Includes token in response
✓ User created in database
```

#### Login Endpoint
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass123"}'
✓ Returns 200 OK
✓ Returns token
✓ Token is valid
```

#### Current User Endpoint
```bash
curl http://localhost:8000/api/auth/me/ \
  -H "Authorization: Token YOUR_TOKEN"
✓ Returns 200
✓ Shows current user info
```

#### Logout Endpoint
```bash
curl -X POST http://localhost:8000/api/auth/logout/ \
  -H "Authorization: Token YOUR_TOKEN"
✓ Returns 200
✓ Token deleted from database
```

### Phase 7: API Endpoints - Bookings (Authenticated)

#### Create Booking
```bash
curl -X POST http://localhost:8000/api/bookings/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "service_name": "Web Development",
    "scheduled_for": "2024-07-01T10:00:00Z",
    "device_details": "MacBook Pro",
    "issue_description": "Need custom website"
  }'
✓ Returns 201 Created
✓ Customer set to authenticated user
✓ Status set to "pending"
```

#### List My Bookings
```bash
curl http://localhost:8000/api/bookings/ \
  -H "Authorization: Token YOUR_TOKEN"
✓ Returns 200
✓ Only shows current user's bookings
```

#### Get Booking Detail
```bash
curl http://localhost:8000/api/bookings/1/ \
  -H "Authorization: Token YOUR_TOKEN"
✓ Returns 200
✓ Shows booking details
```

#### Update Booking
```bash
curl -X PATCH http://localhost:8000/api/bookings/1/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"status": "approved"}'
✓ Returns 200
✓ Status updated in database
```

#### Delete Booking
```bash
curl -X DELETE http://localhost:8000/api/bookings/1/ \
  -H "Authorization: Token YOUR_TOKEN"
✓ Returns 204 No Content
✓ Booking removed from database
```

### Phase 8: API Root & Documentation
```bash
curl http://localhost:8000/api/
✓ Returns 200
✓ Shows all endpoint links
✓ Can navigate API from here
```

### Phase 9: Admin Functionality

#### Django Admin Checks
- [ ] Post Admin
  - [ ] Can create posts
  - [ ] Slug auto-generates
  - [ ] Can filter by status
  - [ ] Can search by title
  - [ ] Can filter by category

- [ ] Booking Admin
  - [ ] Shows customer, service, date, status
  - [ ] Can filter by status
  - [ ] Can filter by date
  - [ ] Can search by customer
  - [ ] Date hierarchy works

- [ ] Service Admin
  - [ ] Shows name, price, booking status
  - [ ] Can filter by booking_enabled
  - [ ] Can search by name

- [ ] Product Admin
  - [ ] Shows name, price, stock, active status
  - [ ] Can filter by is_active
  - [ ] Can search by name

### Phase 10: Error Handling

#### Test 401 Unauthorized
```bash
curl -X POST http://localhost:8000/api/bookings/ \
  -H "Content-Type: application/json" \
  -d '{"service_name": "Test"}'
✓ Returns 401 Unauthorized
✓ Returns error message
```

#### Test 404 Not Found
```bash
curl http://localhost:8000/api/posts/99999/
✓ Returns 404 Not Found
```

#### Test 400 Bad Request
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username": "test"}'
✓ Returns 400 Bad Request
✓ Shows required field errors
```

### Phase 11: Performance Checks

- [ ] List endpoints paginate correctly
- [ ] Search works without long delay
- [ ] Database queries optimized (check .query on querysets)
- [ ] No N+1 queries
- [ ] Static files serve quickly

### Phase 12: Browser Testing

- [ ] Visit `http://localhost:8000` - Home page loads
- [ ] Visit `http://localhost:8000/admin` - Login page loads
- [ ] Admin login works
- [ ] Browse admin interface
- [ ] Create test data via admin
- [ ] View public pages

### Phase 13: Security Checks

- [ ] CSRF protection enabled
- [ ] No secret keys in code
- [ ] Passwords hashed correctly
- [ ] SQL injection not possible
- [ ] XSS protection in place
- [ ] Token auth working

### Phase 14: Docker Testing (Optional)

```bash
docker-compose up -d
✓ All services start

docker-compose exec web python manage.py migrate
✓ Migrations work in container

curl http://localhost:8000/api/
✓ API accessible from container

docker-compose down
✓ Clean shutdown
```

---

## 📋 Post-Deployment Checklist

Once deployed to production:

- [ ] Set DEBUG=False
- [ ] Update SECRET_KEY
- [ ] Set ALLOWED_HOSTS correctly
- [ ] Configure HTTPS/SSL
- [ ] Set secure cookie flags
- [ ] Configure proper email backend
- [ ] Set up database backups
- [ ] Monitor error logs
- [ ] Test all endpoints on production
- [ ] Set up monitoring/alerts

---

## 🐛 Troubleshooting Test Failures

| Issue | Solution |
|-------|----------|
| Import errors | Check PYTHONPATH and virtual environment |
| Migration errors | Delete db.sqlite3 and re-migrate |
| 404 on admin | Ensure `urls.py` includes admin URL |
| API returns 401 | Check Authorization header format |
| Static files missing | Run `python manage.py collectstatic` |
| Database locked | Kill existing connections or restart |
| Port already in use | Change port: `runserver 8001` |

---

## ✅ Final Sign-Off

Once all tests pass, your system is ready!

**Test Count:** 13 phases
**Critical Tests:** 50+
**Estimated Time:** 30-45 minutes

Mark complete when all phases pass! 🎉
