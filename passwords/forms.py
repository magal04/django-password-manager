
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import PasswordEntry


class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="Email address",
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter your email",
            "autocomplete": "email"
        })
    )

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        # Do not allow the same email to register multiple accounts.
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )

        return email

    def save(self, commit=True):
        user = super().save(commit=False)

        # New accounts must verify their email before logging in.
        user.email = self.cleaned_data["email"]
        user.is_active = False

        if commit:
            user.save()

        return user


class PasswordEntryForm(forms.ModelForm):
    password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter website password",
            "autocomplete": "new-password"
        }),
        label="Website Password"
    )

    class Meta:
        model = PasswordEntry
        fields = ["website", "username", "notes"]

    def clean_password(self):
        password = self.cleaned_data.get("password")

        if not self.instance.pk and not password:
            raise forms.ValidationError(
                "A password is required."
            )

        return password
