import os
from celery import Celery
from celery.schedules import crontab
from celery.signals import worker_ready

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
app = Celery('core')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'scrape-imdb-every-2-hours': {
        'task': 'movies.tasks.scrape_imdb_popular',
        'schedule': crontab(minute=0, hour='*/2'),
    },
}

@worker_ready.connect
def trigger_scrape_on_startup(sender, **kwargs):
    sender.app.send_task('movies.tasks.scrape_imdb_popular')
