from celery import Celery
from django.core.mail import send_mail
from django.conf import settings
from celery.schedules import crontab
from insta.models import Post
from datetime import timedelta


app = Celery('tasks', broker='pyamqp://guest@localhost//')


@app.task
def send_email():
    subject = 'Post created'
    message = 'Hi, your post has been created successfully.'
    email_from = settings.EMAIL_HOST_USER
    recipient_list = user.email
    send_mail(subject, message, email_from, [recipient_list],
              fail_silently=False)


@app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(10.0, post_stats.s())


@app.task
def post_stats():
    max_likes = Post.objects.order_by('-likes')[:5]
    print(max_likes)


# @celery.task()
# def say_hello():
#     print('Hello, World!')
