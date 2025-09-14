from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class InstaUser(AbstractUser):
    GENDER_CHOICES = (('M', 'Male'), ('F', 'Female'), ('O', 'Other'), )

    dob = models.DateField(null=True, blank=True, )
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES,
                              default='M')
    profile_img = models.ImageField(upload_to='profile_images', null=True,
                                    blank=True)
    blood_group = models.CharField(max_length=3, null=True, blank=True)
    phone_number = models.CharField(max_length=10, null=True, blank=True)

    @property
    def age(self):
        return (timezone.now().date()-self.dob).days//365

    @property
    def is_birthday(self):
        today = timezone.now().date()
        if today.day == self.dob.day and today.month == self.dob.month:
            return "yes"
        return "no"


class Post(models.Model):
    postid = models.SlugField(null=True, blank=True)
    content = models.FileField(upload_to='post_files', null=True, blank=True)
    caption = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created_by = models.ForeignKey(InstaUser, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def like_count(self):
        return self.likes.count()

    def __str__(self):
        return(self.caption)


class Comment(models.Model):
    commented_by = models.ForeignKey(InstaUser, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    comment = models.CharField(max_length=100)
    commented_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return(self.comment)


class Like(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE,
                             related_name='likes')
    liked_by = models.ForeignKey(InstaUser, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('post', 'liked_by',)
