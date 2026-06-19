import os
import django
import traceback

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
from django.core.mail import send_mail
from django.conf import settings

subject = '[Contact] Test'
message = 'From: Test <test@example.com>\n\nHello'
# simulate form email different from DEFAULT_FROM_EMAIL
form_email = 'test-sender@example.com'
from_email = getattr(settings, 'EMAIL_HOST_USER', None) or getattr(settings, 'DEFAULT_FROM_EMAIL', form_email)
recipient = [getattr(settings, 'CONTACT_RECIPIENT_EMAIL', from_email)]
print('Using EMAIL_BACKEND=', settings.EMAIL_BACKEND)
print('EMAIL_HOST=', settings.EMAIL_HOST, 'EMAIL_PORT=', settings.EMAIL_PORT)
print('From:', from_email, 'Recipient:', recipient)
try:
    send_mail(subject, message, from_email, recipient, fail_silently=False, reply_to=[form_email])
    print('send_mail OK')
except Exception:
    traceback.print_exc()
