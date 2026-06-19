from django.core.management.base import BaseCommand
from django.core.mail import send_mail, BadHeaderError
from django.conf import settings


class Command(BaseCommand):
    help = 'Send a test email using configured EMAIL_BACKEND/SMTP settings.'

    def add_arguments(self, parser):
        parser.add_argument('--to', help='Recipient email address (overrides CONTACT_RECIPIENT_EMAIL)')
        parser.add_argument('--subject', help='Subject for the test email', default='Wizard Tech Hub - Test Email')
        parser.add_argument('--message', help='Message body', default='This is a test email from Wizard Tech Hub.')

    def handle(self, *args, **options):
        recipient = options.get('to') or getattr(settings, 'CONTACT_RECIPIENT_EMAIL', None)
        subject = options.get('subject')
        message = options.get('message')

        if not recipient:
            self.stderr.write('No recipient configured. Set CONTACT_RECIPIENT_EMAIL or pass --to.')
            return

        from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', None) or options.get('from_email')

        self.stdout.write(f'Sending test email to: {recipient}')
        try:
            send_mail(subject, message, from_email, [recipient], fail_silently=False)
        except BadHeaderError:
            self.stderr.write('Invalid header found.')
        except Exception as exc:
            import traceback
            traceback.print_exc()
            self.stderr.write(f'Error sending email: {exc.__class__.__name__}: {exc}')
        else:
            self.stdout.write(self.style.SUCCESS('Test email sent (or queued) successfully.'))
