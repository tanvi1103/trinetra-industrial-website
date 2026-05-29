from django.db import models

class Contact(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Career(models.Model):

    name = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)

    skill = models.CharField(max_length=100)

    resume = models.FileField(upload_to='resumes/')

    def __str__(self):
        return self.name