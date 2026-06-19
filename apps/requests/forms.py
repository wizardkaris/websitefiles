from django import forms

from services.models import Service


class ServiceRequestForm(forms.Form):
    service = forms.ModelChoiceField(
        queryset=Service.objects.all(),
        empty_label=None,
        required=True,
        help_text="Select the type of request.",
    )
    customer_name = forms.CharField(
        max_length=120,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
    )
    customer_email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your email address'}),
    )
    device_details = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Device / setup details (optional)'}),
    )
    issue_description = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Describe what you need'}),
    )
    attachment = forms.ImageField(required=False)

