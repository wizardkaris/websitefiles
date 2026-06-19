import logging

from django.conf import settings
from django.core.mail import EmailMessage
from django.shortcuts import redirect
from django.views.generic import TemplateView
from django.views.generic.edit import FormView

from .forms import ServiceRequestForm


class ServiceRequestSuccessView(TemplateView):
    template_name = 'requests/service_request_success.html'


class ServiceRequestView(FormView):
    template_name = 'requests/service_request.html'
    form_class = ServiceRequestForm

    def form_valid(self, form):
        # Create a minimal email notification (and optionally persist via API/model in future expansion).
        # Since we add API + model too, we persist there first via create logic in API.
        # For web, we persist directly here as well.
        from .models import ServiceRequest

        service_request = ServiceRequest.objects.create(
            created_by=getattr(self.request, 'user', None) if getattr(self.request, 'user', None) and self.request.user.is_authenticated else None,
            service=form.cleaned_data['service'],
            customer_name=form.cleaned_data['customer_name'],
            customer_email=form.cleaned_data['customer_email'],
            device_details=form.cleaned_data.get('device_details', '') or '',
            issue_description=form.cleaned_data['issue_description'],
            attachment=form.cleaned_data.get('attachment'),
        )

        subject = f"[Service Request] {service_request.service.name}"
        message = (
            f"From: {service_request.customer_name} <{service_request.customer_email}>\n\n"
            f"Service: {service_request.service.name}\n\n"
            f"Device details: {service_request.device_details or '-'}\n\n"
            f"Issue description:\n{service_request.issue_description}\n\n"
            f"Status: {service_request.status}\n"
        )

        recipient = getattr(settings, 'CONTACT_RECIPIENT_EMAIL', getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@localhost'))
        from_email = getattr(settings, 'EMAIL_HOST_USER', None) or getattr(settings, 'DEFAULT_FROM_EMAIL', form.cleaned_data['customer_email'])

        try:
            email = EmailMessage(
                subject=subject,
                body=message,
                from_email=from_email,
                to=[recipient],
                reply_to=[form.cleaned_data['customer_email']],
            )
            # Attach file if present
            if form.cleaned_data.get('attachment'):
                email.attach(
                    filename=form.cleaned_data['attachment'].name.split('/')[-1],
                    content=form.cleaned_data['attachment'].read(),
                    mimetype='application/octet-stream',
                )
            email.send(fail_silently=False)
        except Exception:
            logging.exception('Error sending service request email')
            form.add_error(None, 'There was a problem sending your request. Please try again later.')
            return self.form_invalid(form)

        return redirect('requests:service_request_success')

