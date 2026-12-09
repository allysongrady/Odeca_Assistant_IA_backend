from apscheduler.schedulers.background import BackgroundScheduler
from django.core.management import call_command


def start():
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        lambda: call_command("cleanup_conversations", days=30),
        "interval",
        hours=24,
        id="cleanup_conversations_job",
        replace_existing=True,
    )
    scheduler.start()