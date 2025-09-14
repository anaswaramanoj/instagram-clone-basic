from __future__ import absolute_import, unicode_literals

import os

from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'instagram.settings')

app = Celery('instagram')

app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()

# app.conf.beat_schedule = {
#     'every-15-seconds': {
#         'task': '',
#         'schedule': ,
#         'args': ,
#     }
# }
app.conf.beat_schedule = {
    'post_stats_every_10_secs': {
        'task': 'insta.tasks.post_stats',
        'schedule': 10
    }
}
#     'add-every-30-seconds': {
#         'task': 'tasks.say_hello',
#         'schedule': 1.0
#     },
# }
# app.conf.timezone = 'UTC'
