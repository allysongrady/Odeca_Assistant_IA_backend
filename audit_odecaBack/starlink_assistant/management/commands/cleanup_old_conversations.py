from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from starlink_assistant.models import AssistantConversation


class Command(BaseCommand):
    help = "Supprime les conversations de l'assistant datant de plus de 30 jours."

    def add_arguments(self, parser):
        parser.add_argument(
            "--days",
            type=int,
            default=30,
            help="Nombre de jours de conservation (par défaut : 30)",
        )

    def handle(self, *args, **options):
        days = options["days"]
        cutoff_date = timezone.now() - timedelta(days=days)

        date_field = (
            "updated_at"
            if hasattr(AssistantConversation, "updated_at")
            else "created_at"
        )
        filter_kwargs = {f"{date_field}__lt": cutoff_date}

        old_conversations = AssistantConversation.objects.filter(**filter_kwargs)
        count = old_conversations.count()

        if count == 0:
            self.stdout.write(self.style.SUCCESS("Aucune conversation expirée à supprimer."))
            return

        deleted_count, _ = old_conversations.delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"{count} conversation(s) de plus de {days} jours supprimée(s) ({deleted_count} objets au total)."
            )
        )