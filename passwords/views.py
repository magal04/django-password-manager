


from django.contrib.auth.models import User
from django.core import signing
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm

from .forms import RegisterForm, PasswordEntryForm
from .models import PasswordEntry
from .encryption import encrypt_password, decrypt_password
from .generator import generate_password

from django.utils.html import escape

from django.db.models import Q




def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            # Create a signed verification token.
            token = signing.dumps(
                {"user_id": user.pk},
                salt="vaultsafe.email.verification"
            )
            
            # Create the verification URL.
            verification_path = reverse(
                "verify_email",
                kwargs={"token": token}
            )

            verification_url = request.build_absolute_uri(
                verification_path

            ).replace("\n", "").replace("\r", "")

            # Prepare the email.
            email_message = (
                f"Hello {user.username},\n\n"
                "Thank you for registering with VaultSafe.\n"
                "Please verify your email address using this link:\n\n"
                f"{verification_url}\n\n"
                "This link expires after 24 hours."
            )

            # Send the verification email.
            send_mail(
                subject="Verify your VaultSafe account",
                message=email_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=False,
            )

            return render(
                request,
                "pending_verification.html",
                {"email": user.email}
            )

    else:
        form = RegisterForm()

    return render(
        request,
        "register.html",
        {"form": form}
    )


def verify_email(request, token):
    try:
        # Validate the signature and expiration time.
        data = signing.loads(
            token,
            salt="vaultsafe.email.verification",
            max_age=settings.EMAIL_VERIFICATION_TIMEOUT
        )

        user_id = data["user_id"]

        user = User.objects.get(pk=user_id)

        if user.is_active:
            return render(
                request,
                "verify_email.html",
                {"status": "already_verified"}
            )

        # Activate the account after successful verification.
        user.is_active = True
        user.save(update_fields=["is_active"])

        return render(
            request,
            "verify_email.html",
            {"status": "success"}
        )

    except (
        signing.BadSignature,
        signing.SignatureExpired,
        KeyError,
        TypeError,
        ValueError,
        User.DoesNotExist
    ):
        return render(
            request,
            "verify_email.html",
            {"status": "invalid"}
        )





def verify_email(request, token):
    try:
        # Check the token signature and expiration.
        data = signing.loads(
            token,
            salt="vaultsafe.email.verification",
            max_age=settings.EMAIL_VERIFICATION_TIMEOUT
        )

        # Retrieve the user ID from the token.
        user_id = data["user_id"]

        # Find the corresponding user.
        user = User.objects.get(pk=user_id)

    except signing.SignatureExpired:
        return render(
            request,
            "verify_email.html",
            {"status": "expired"}
        )

    except signing.BadSignature:
        return render(
            request,
            "verify_email.html",
            {"status": "invalid"}
        )

    except (KeyError, TypeError, ValueError, User.DoesNotExist):
        return render(
            request,
            "verify_email.html",
            {"status": "invalid"}
        )

    if user.is_active:
        return render(
            request,
            "verify_email.html",
            {"status": "already_verified"}
        )

    if request.method == "POST":
        user.is_active = True
        user.save(update_fields=["is_active"])

        return render(
            request,
            "verify_email.html",
            {"status": "success"}
        )

    return render(
        request,
        "verify_email.html",
        {
            "status": "confirm",
            "token": token
        }
    )



def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            login(request, form.get_user())

            messages.success(
                request,
                "Login Successful!"
            )

            return redirect("dashboard")

    else:
        form = AuthenticationForm()

    return render(
        request,
        "login.html",
        {"form": form}
    )



@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')


@login_required
def dashboard(request):
    query = request.GET.get('q', '').strip()

    passwords = PasswordEntry.objects.filter(
        user=request.user
    )

    if query:
        passwords = passwords.filter(
            Q(website__icontains=query) |
            Q(username__icontains=query)
        )

    return render(request, 'dashboard.html', {
        'passwords': passwords,
        'query': query
    })


@login_required
def add_password(request):
    if request.method == 'POST':
        form = PasswordEntryForm(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)

            entry.user = request.user
            entry.encrypted_password = encrypt_password(
                form.cleaned_data['password']
            )

            entry.save()

            messages.success(
                request,
                'Password saved successfully!'
            )

            return redirect('dashboard')
    else:
        form = PasswordEntryForm()

    return render(request, 'add_password.html', {
        'form': form
    })


@login_required
def edit_password(request, pk):
    entry = get_object_or_404(
        PasswordEntry,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = PasswordEntryForm(
            request.POST,
            instance=entry
        )

        if form.is_valid():
            updated_entry = form.save(commit=False)

            new_password = form.cleaned_data['password']

            if new_password:
                updated_entry.encrypted_password = (
                    encrypt_password(new_password)
                )

            updated_entry.save()

            messages.success(
                request,
                'Password updated successfully!'
            )

            return redirect('dashboard')
    else:
        form = PasswordEntryForm(instance=entry)

    return render(request, 'edit_password.html', {
        'form': form,
        'entry': entry
    })


@login_required 
def view_password(request, pk):
    entry = get_object_or_404(
        PasswordEntry,
        pk=pk,
        user=request.user
    )

    password = decrypt_password(
        entry.encrypted_password
    )

    return render(request, 'view_password.html', {
        'entry': entry,
        'password': password
    })


@login_required
def delete_password(request, pk):
    entry = get_object_or_404(
        PasswordEntry,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        entry.delete()

        messages.success(
            request,
            'Password deleted successfully!'
        )

        return redirect('dashboard')

    return render(request, 'delete_password.html', {
        'entry': entry
    })


@login_required
def password_generator(request):
    password = None

    if request.method == 'POST':
        password = generate_password()

    return render(request, 'generator.html', {
        'password': password
    })