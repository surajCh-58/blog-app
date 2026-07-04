from django.db import models
from django.contrib.auth.models import User
from autoslug import AutoSlugField
from tinymce.models import HTMLField
class Category(models.Model):
    name=models.CharField(max_length=55)
    slug=AutoSlugField(populate_from="name",unique=True,null=True,default=None)

    def __str__(self):
        return self.name
    
class Blog(models.Model):
    authors=models.ForeignKey(User,on_delete=models.CASCADE,related_name='blogs')
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='blogs')
    blog_img=models.ImageField(upload_to="blog_image",blank=True,null=True)
    title = models.CharField(max_length=255)
    content = HTMLField()
    date = models.DateField(auto_now_add=True)
    slug = AutoSlugField(populate_from="title",unique=True,null=True,default=None)

    def __str__(self):
        return self.title
 

class Seo(models.Model):
    blog = models.OneToOneField(
        Blog,
        on_delete=models.CASCADE,
        related_name='seo'
    )
    meta_title = models.CharField(max_length=60)
    meta_description = models.CharField(max_length=160)
    keywords = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.meta_title
         
class Comment(models.Model):
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        related_name='replies',
        null=True,
        blank=True
    )
    blog=models.ForeignKey(Blog,on_delete=models.CASCADE,related_name='comments')
    name=models.CharField(max_length=55)
    title=models.CharField(max_length=255)
    content=models.TextField()
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name