import os

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from accounts.models import VoterProfile


def get_demo_user(username, legacy_username, email):
    """Reuse an existing demo account when possible, renaming it in place."""
    user = User.objects.filter(username=username).first()

    if user is None and legacy_username and legacy_username != username:
        user = User.objects.filter(username=legacy_username).first()

    if user is None:
        user = User(username=username)

    user.username = username
    user.email = email
    return user


def save_demo_voter(username, email, password, full_name):
    """Create or refresh one verified, non-staff demo voter."""
    if not username or not email or not password:
        raise RuntimeError(
            "Demo voter username, email, and password must all be configured"
        )

    voter = get_demo_user(username, "", email)
    voter.is_active = True
    voter.is_staff = False
    voter.is_superuser = False
    voter.set_password(password)
    voter.save()

    VoterProfile.objects.update_or_create(
        user=voter,
        defaults={
            "full_name": full_name,
            "is_verified": True,
        },
    )


class Command(BaseCommand):
    help = "Create or update the public VoteSecure demo accounts."

    def handle(self, *args, **options):
        voter_username = os.getenv("DEMO_VOTER_USERNAME", "voter1")
        voter_email = os.getenv("DEMO_VOTER_EMAIL", "voter1@example.com")
        voter_password = os.getenv("DEMO_VOTER_PASSWORD")
        voter_legacy_username = os.getenv(
            "DEMO_VOTER_LEGACY_USERNAME", "recruiter_voter"
        )

        admin_username = os.getenv("DEMO_ADMIN_USERNAME", "admin1")
        admin_email = os.getenv("DEMO_ADMIN_EMAIL", "admin1@example.com")
        admin_password = os.getenv("DEMO_ADMIN_PASSWORD")
        admin_legacy_username = os.getenv(
            "DEMO_ADMIN_LEGACY_USERNAME", "recruiter_admin"
        )

        if not voter_password or not admin_password:
            raise RuntimeError(
                "DEMO_VOTER_PASSWORD and DEMO_ADMIN_PASSWORD must be configured"
            )

        save_demo_voter(
            voter_username, voter_email, voter_password, "Demo Voter 1"
        )

        admin = get_demo_user(
            admin_username, admin_legacy_username, admin_email
        )
        admin.is_active = True
        admin.is_staff = True
        # Shared demo admin can manage VoteSecure elections, not Django itself.
        admin.is_superuser = False
        admin.set_password(admin_password)
        admin.save()

        for number in (2, 3):
            username = os.getenv(f"DEMO_VOTER{number}_USERNAME")
            email = os.getenv(f"DEMO_VOTER{number}_EMAIL")
            password = os.getenv(f"DEMO_VOTER{number}_PASSWORD")
            if username or email or password:
                save_demo_voter(
                    username,
                    email,
                    password,
                    f"Demo Voter {number}",
                )

        self.stdout.write(
            self.style.SUCCESS("Demo admin and voter accounts are ready.")
        )
