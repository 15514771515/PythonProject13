from django.db import models

# Create your models here.
class UserInfo(models.Model):
    name=models.CharField(max_length=20,default='未命名',null=False)
    user_id=models.CharField(max_length=20)
    password=models.CharField(max_length=20)