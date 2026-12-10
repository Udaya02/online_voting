from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from elections.models import Candidate, Election


class Command(BaseCommand):
    help = "Create the single public VoteSecure demo voting session."

    def handle(self, *args, **options):
        User = get_user_model()
        admin_username = "admin1"

        try:
            admin = User.objects.get(username=admin_username, is_staff=True)
        except User.DoesNotExist as exc:
            raise CommandError(
                "The admin1 demo account must exist before creating the demo election."
            ) from exc

        now = timezone.now()
        title = "VoteSecure Demo Voting Session"

        election, created = Election.objects.get_or_create(
            title=title,
            created_by=admin,
            defaults={
                "description": (
                    "Sample voting session for demonstrating VoteSecure. "
                    "Choose one demo candidate. Each voter account may vote once."
                ),
                "start_date": now - timedelta(minutes=5),
                "end_date": now + timedelta(days=14),
                "status": "active",
                "is_public": True,
            },
        )

        candidates = [
            {
                "name": "Candidate A",
                "party": "Demo Group A",
                "bio": "Sample candidate for testing the VoteSecure voting flow.",
                "position_order": 1,
            },
            {
                "name": "Candidate B",
                "party": "Demo Group B",
                "bio": "Sample candidate for testing the VoteSecure voting flow.",
                "position_order": 2,
            },
            {
                "name": "Candidate C",
                "party": "Demo Group C",
                "bio": "Sample candidate for testing the VoteSecure voting flow.",
                "position_order": 3,
            },
        ]

        for candidate_data in candidates:
            Candidate.objects.get_or_create(
                election=election,
                name=candidate_data["name"],
                defaults={
                    "party": candidate_data["party"],
                    "bio": candidate_data["bio"],
                    "position_order": candidate_data["position_order"],
                },
            )

        action = "created" if created else "already existed"
        self.stdout.write(
            self.style.SUCCESS(
                f'Demo voting session "{election.title}" {action}; '
                f"{election.candidates.count()} candidates are configured."
            )
        )
