
# Create your tests here.

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import PasswordEntry
from .encryption import encrypt_password, decrypt_password
from .generator import generate_password


class PasswordManagerTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='TestPassword123!'
        )

        self.other_user = User.objects.create_user(
            username='otheruser',
            password='OtherPassword123!'
        )

        self.entry = PasswordEntry.objects.create(
            user=self.user,
            website='Example Website',
            username='example_user',
            encrypted_password=encrypt_password(
                'MySecretPassword123!'
            )
        )

    def test_password_encryption(self):
        original = 'MySecretPassword123!'

        encrypted = encrypt_password(original)

        self.assertNotEqual(original, encrypted)

        self.assertEqual(
            decrypt_password(encrypted),
            original
        )

    def test_password_generator(self):
        password = generate_password()

        self.assertGreaterEqual(len(password), 12)
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))

    def test_dashboard_requires_login(self):
        response = self.client.get(
            reverse('dashboard')
        )

        self.assertEqual(response.status_code, 302)

    def test_user_can_access_dashboard(self):
        self.client.login(
            username='testuser',
            password='TestPassword123!'
        )

        response = self.client.get(
            reverse('dashboard')
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Example Website')

    def test_user_cannot_access_another_users_password(self):
        self.client.login(
            username='otheruser',
            password='OtherPassword123!'
        )

        response = self.client.get(
            reverse('view_password', args=[self.entry.id])
        )

        self.assertEqual(response.status_code, 404)

    def test_password_is_stored_encrypted(self):
        self.assertNotEqual(
            self.entry.encrypted_password,
            'MySecretPassword123!'
        )

    def test_user_can_delete_own_password(self):
        self.client.login(
            username='testuser',
            password='TestPassword123!'
        )

        response = self.client.post(
            reverse('delete_password', args=[self.entry.id])
        )

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            PasswordEntry.objects.filter(
                id=self.entry.id
            ).exists()
        )
