# from django import forms
# from django.contrib.auth.models import User
# from django.contrib.auth.forms import UserCreationForm
# from .models import PasswordEntry


# class RegisterForm(UserCreationForm):
#     email = forms.EmailField(required=True)

#     class Meta:
#         model = User
#         fields = ['username', 'email', 'password1', 'password2']


# class PasswordEntryForm(forms.ModelForm):
#     password = forms.CharField(
#         widget=forms.PasswordInput,
#         label="Website Password"
#     )

#     class Meta:
#         model = PasswordEntry
#         fields = ['website', 'username', 'notes']





from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import PasswordEntry


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email already exists."
            )
        return email


class PasswordEntryForm(forms.ModelForm):

    password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Enter website password',
                'autocomplete': 'new-password'
            }
        ),
        label='Website Password'
    )

    class Meta:
        model = PasswordEntry
        fields = ['website', 'username', 'notes']

    def clean_password(self):
        password = self.cleaned_data.get('password')

        # New entries must have a password.
        if not self.instance.pk and not password:
            raise forms.ValidationError(
                'A password is required.'
            )

        return password
