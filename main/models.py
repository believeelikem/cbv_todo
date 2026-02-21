
from ctypes.wintypes import PINT

from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

def get_slug(klass, obj, field = "title"):
    field_value = getattr(obj, field)
    base_slug  = slugify(field_value)
    new_slug = base_slug
    
    counter = 1
    print("got here ")
    
    while klass.objects.filter(slug = new_slug).exists():
        new_slug = f"{base_slug}-{counter}"
        print("new slug now is = ", new_slug)
        counter += 1
    else:
        return new_slug
    
class Post(models.Model):
    slug = models.SlugField(
        max_length=50,
        blank=True,
        unique= True
    )
    title  =  models.CharField(max_length=50, null = True, blank= True)
    description = models.TextField(max_length=100, null  = True, blank=True)
    is_completed = models.BooleanField(default=True)
    created_by = models.ForeignKey(
        to= User, 
        on_delete=models.CASCADE,

    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(auto_now=True)
    
    
    def save(self, *args, **kwargs):
        if not self.slug:
            print("new slug is ", get_slug(type(self), 
                self, 
                field="title"))
            self.slug = get_slug(
                type(self), 
                self, 
                field="title"
            )
        return super().save(*args, **kwargs)
    
    
    def __str__(self):
        return f"task {self.title}"