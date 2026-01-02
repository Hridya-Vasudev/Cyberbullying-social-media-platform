from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
#from . views import is_offensive_comment


class User(AbstractUser):
    profile_pic = models.ImageField(upload_to='profile_pic/')
    bio = models.TextField(max_length=160, blank=True, null=True)
    cover = models.ImageField(upload_to='covers/', blank=True)

    def __str__(self):
        return self.username

    def serialize(self):
        return {
            'id': self.id,
            "username": self.username,
            "profile_pic": self.profile_pic.url,
            "first_name": self.first_name,
            "last_name": self.last_name
        }

class Post(models.Model):
    creater = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    date_created = models.DateTimeField(default=timezone.now)
    content_text = models.TextField(max_length=140, blank=True)
    content_image = models.ImageField(upload_to='posts/', blank=True)
    likers = models.ManyToManyField(User,blank=True , related_name='likes')
    savers = models.ManyToManyField(User,blank=True , related_name='saved')
    comment_count = models.IntegerField(default=0)

    def __str__(self):
        return f"Post ID: {self.id} (creater: {self.creater})"

    def img_url(self):
        return self.content_image.url

    def append(self, name, value):
        self.name = value

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    commenter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='commenters')
    comment_content = models.TextField(max_length=90)
    comment_time = models.DateTimeField(default=timezone.now)
    is_offensive = models.BooleanField(default=False)

    # def save(self, *args, **kwargs):
    #     self.is_offensive = is_offensive_comment(self.comment_content)
    #     super(Comment, self).save(*args, **kwargs)

    def __str__(self):
        return f"Post: {self.post} | Commenter: {self.commenter}"

    def serialize(self):
        commenter_data = {
            "id": self.commenter.id,
            "username": self.commenter.username,
            "first_name": self.commenter.first_name,
            "last_name": self.commenter.last_name
        }

        if self.commenter.profile_pic:
            commenter_data["profile_pic"] = self.commenter.profile_pic.url
        else:
            commenter_data["profile_pic"] = None
        #self.is_offensive = is_offensive_comment(self.comment_content)
        return {
            "id": self.id,
            "commenter": commenter_data,
            "body": self.comment_content,
            "timestamp": self.comment_time.strftime("%b %d %Y, %I:%M %p"),
            "is_offensive": self.is_offensive
        }
    
class Follower(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
    followers = models.ManyToManyField(User, blank=True, related_name='following')

    def __str__(self):
        return f"User: {self.user}"
        