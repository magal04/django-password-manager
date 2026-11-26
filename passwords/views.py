

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.db.models import Q

from .forms import RegisterForm, PasswordEntryForm
from .models import PasswordEntry
from .encryption import encrypt_password, decrypt_password
from .generator import generate_password

from django.views.decorators.cache import never_cache


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {
        'form': form
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {
        'form': form
    })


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


@login_required
@never_cache
def view_password(request, pk):
    # Keep your existing view code here.
    ...










# # Create your views here.
# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth import login, logout
# from django.contrib.auth.decorators import login_required
# from django.contrib.auth.forms import AuthenticationForm
# from django.contrib import messages

# from .forms import RegisterForm, PasswordEntryForm
# from .models import PasswordEntry
# from .encryption import encrypt_password, decrypt_password


# from .generator import generate_password



# def register_view(request):
#     if request.method == 'POST':
#         form = RegisterForm(request.POST)

#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('dashboard')
#     else:
#         form = RegisterForm()

#     return render(request, 'register.html', {'form': form})


# def login_view(request):
#     if request.method == 'POST':
#         form = AuthenticationForm(request, data=request.POST)

#         if form.is_valid():
#             login(request, form.get_user())
#             return redirect('dashboard')
#     else:
#         form = AuthenticationForm()

#     return render(request, 'login.html', {'form': form})


# def logout_view(request):
#     logout(request)
#     return redirect('login')


# # @login_required
# # def dashboard(request):
# #     passwords = PasswordEntry.objects.filter(user=request.user)

# #     return render(request, 'dashboard.html', {
# #         'passwords': passwords
# #     })

# @login_required
# def dashboard(request):
#     query = request.GET.get('q', '')

#     passwords = PasswordEntry.objects.filter(
#         user=request.user
#     )

#     if query:
#         passwords = passwords.filter(
#             website__icontains=query
#         )

#     return render(request, 'dashboard.html', {
#         'passwords': passwords,
#         'query': query
#     })


# @login_required
# def add_password(request):
#     if request.method == 'POST':
#         form = PasswordEntryForm(request.POST)

#         if form.is_valid():
#             entry = form.save(commit=False)
#             entry.user = request.user
#             entry.encrypted_password = encrypt_password(
#                 form.cleaned_data['password']
#             )
#             entry.save()

#             messages.success(request, 'Password saved successfully!')
#             return redirect('dashboard')
#     else:
#         form = PasswordEntryForm()

#     return render(request, 'add_password.html', {'form': form})


# @login_required
# def view_password(request, pk):
#     entry = get_object_or_404(
#         PasswordEntry,
#         pk=pk,
#         user=request.user
#     )

#     password = decrypt_password(entry.encrypted_password)

#     return render(request, 'view_password.html', {
#         'entry': entry,
#         'password': password
#     })


# @login_required
# def delete_password(request, pk):
#     entry = get_object_or_404(
#         PasswordEntry,
#         pk=pk,
#         user=request.user
#     )

#     if request.method == 'POST':
#         entry.delete()
#         messages.success(request, 'Password deleted.')
#         return redirect('dashboard')

#     return render(request, 'delete_password.html', {
#         'entry': entry
#     })

# #ADDDDDDDDDD
# @login_required
# def edit_password(request, pk):
#     entry = get_object_or_404(
#         PasswordEntry,
#         pk=pk,
#         user=request.user
#     )

#     if request.method == 'POST':
#         form = PasswordEntryForm(request.POST, instance=entry)

#         if form.is_valid():
#             updated_entry = form.save(commit=False)

#             new_password = form.cleaned_data['password']

#             if new_password:
#                 updated_entry.encrypted_password = encrypt_password(
#                     new_password
#                 )

#             updated_entry.save()

#             messages.success(request, 'Password updated!')
#             return redirect('dashboard')

#     else:
#         form = PasswordEntryForm(instance=entry)

#     return render(request, 'edit_password.html', {
#         'form': form,
#         'entry': entry
#     })



# @login_required
# def password_generator(request):
#     password = None

#     if request.method == 'POST':
#         password = generate_password()

#     return render(request, 'generator.html', {
#         'password': password
#     })





