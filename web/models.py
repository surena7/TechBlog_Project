from django.db import models

class Post(models.Model):
    STATUS=(
        ('pub','publish'),
        ('drf','draft')
    )
    ABOUT=(
        ('HTML','html'),
        ('CSS','css'),
        ('PYTHON','python'),
        ('DJANGO','django'),
        ('C#','c#'),
        ('JAVA','java'),
        ('C++','c++')      
    )
    title=models.CharField(max_length=100)
    text=models.TextField()
    created=models.DateTimeField(auto_now_add=True)
    update_time=models.DateTimeField(auto_now=True)
    status=models.CharField(max_length=10,choices=STATUS)
    about=models.CharField(max_length=10,choices=ABOUT)
    views=models.PositiveIntegerField(default=0)
    image=models.ImageField(upload_to='blog/')
    author=models.ForeignKey('auth.User',on_delete=models.CASCADE)
    likes=models.ManyToManyField('auth.User',related_name='liked_posts',blank=True)
    def __str__(self):
        return self.title
    def total_likes(self):
        return self.likes.count()
    
    


class Comment(models.Model):
    post=models.ForeignKey('Post',on_delete=models.CASCADE)
    author=models.ForeignKey('auth.User',on_delete=models.CASCADE)
    text=models.TextField()
    created=models.DateTimeField(auto_now_add=True)
    update_time=models.DateTimeField(auto_now=True)
    def __str__(self):
        return f' comment by {self.author} on {self.post}'

