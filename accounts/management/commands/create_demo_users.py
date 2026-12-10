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

        voter = get_demo_user(
            voter_username, voter_legacy_username, voter_email
        )
        voter.is_active = True
        voter.is_staff = False
        voter.is_superuser = False
        voter.set_password(voter_password)
        voter.save()

        VoterProfile.objects.update_or_create(
            user=voter,
            defaults={
                "full_name": "Demo Voter",
                "is_verified": True,
            },
        )

        admin = get_demo_user(
            admin_username, admin_legacy_username, admin_email
        )
        admin.is_active = True
        admin.is_staff = True
        # This shared public demo account can manage elections in VoteSecure,
        # but it is deliberately not a Django superuser.
        admin.is_superuser = False
        admin.set_password(admin_password)
        admin.save()

        self.stdout.write(
            self.style.SUCCESS("Demo voter and admin accounts are ready.")
        )
