# Wizard Tech Hub

Modern Django platform for portfolio, blogging, repair services, booking, store, dashboard, and API-driven features.

## Setup

1. Create and activate the virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Run migrations with `python manage.py migrate`.
4. Create a superuser with `python manage.py createsuperuser`.
5. Start the server with `python manage.py runserver`.

## Notes

- SQLite is used by default for development.
- PostgreSQL can be enabled through environment variables.
- Rich blog editing, bookings, store checkout, notifications, Celery tasks, OpenAI chat, and dashboards are scaffolded for iterative expansion.

## Email setup & testing

By default in development the project uses the console email backend. To send real emails via SMTP, update your `c:\wizad\.env` with your provider settings and switch the backend.

Example (Gmail with an App Password):

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
EMAIL_USE_TLS=True
EMAIL_USE_SSL=False
DEFAULT_FROM_EMAIL=Wizard Tech Hub <noreply@yourdomain.com>
CONTACT_RECIPIENT_EMAIL=wizardkariuki@gmail.com
```

Notes:
- If using Gmail, enable 2-Step Verification and create an App Password for SMTP.
- Do NOT commit real credentials to source control — keep them in your local `.env`.

Testing email delivery

- To test with the current console backend (no external sending), submit the contact form or run:

```bash
python manage.py send_test_email --to=wizardkariuki@gmail.com
```

- If you configure SMTP in `.env` and restart your server, run the same command to attempt SMTP delivery. Inspect any error messages printed in the terminal to troubleshoot.

Common troubleshooting tips:
- Authentication errors: check username/password and provider settings (app password for Gmail).
- TLS/SSL issues: try `EMAIL_USE_TLS=True` with port `587`, or `EMAIL_USE_SSL=True` with port `465` depending on provider.
- Firewall/network blocks: ensure outbound SMTP is allowed on your network.

If you paste any SMTP error output here, I can help diagnose it.
