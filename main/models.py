from ast import mod
from email.mime import base
from encodings.punycode import T
from turtle import update

from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

def get_slug(klass, obj, field = "title"):
    field_value = getattr(obj, field)
    base_slug  = slugify(field_value)
    new_slug = base_slug
    
    counter = 1
    
    while klass.objects.filter(title = new_slug).exists():
        new_slug = f"{base_slug}-{counter}"
        counter += 1
    else:
        return new_slug
    

class Post(models.Model):
    slug = models.SlugField(
        max_length=50,
        null= True,
        unique= True
    )
    title  =  models.CharField(max_length=50, null = True, blank= True)
    description = models.TextField(max_length=100, null  = True)
    is_completed = models.BooleanField(default=True)
    created_by = models.ForeignKey(
        to= User, 
        on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(auto_now=True)
    
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = get_slug(
                type(self), 
                self, 
                field="title"
            )
        return super().save(*args, **kwargs)
    
    
    def __str__(self):
        return f"task {self.name}"