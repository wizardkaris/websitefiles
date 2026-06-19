import os
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root))

import django
from django.test import Client

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

client = Client(HTTP_HOST='localhost')
response = client.get('/contact/')
print('GET /contact/ status', response.status_code)
print('CSRF token present:', 'csrfmiddlewaretoken' in response.content.decode())

response = client.post(
    '/contact/',
    {
        'name': 'Test User',
        'email': 'test-sender@example.com',
        'subject': 'Test submission',
        'message': 'This is a test message from the automated script.',
    }
)
print('POST /contact/ status', response.status_code)
print('Redirects:', response.url if response.status_code in (301, 302) else 'no')
print('Content snippet:', response.content.decode()[:500])
