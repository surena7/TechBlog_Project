from django.test import TestCase
from django.urls import reverse
from .models import Post,Comment
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth.models import User





class Test_Status(TestCase):
    def setUp(self):
        
        

        
        self.user = User.objects.create(
            username="admin13",
            password="admin13"
        )
        
        self.client.login(username="admin13",password="admin13")
        
        self.fake_image = SimpleUploadedFile(
            name="fake_image.jpg",
            content=b"x00\x01\x02\x03",
            
            content_type="iamge/jpeg"
        )
        
        self.post = Post.objects.create(
            title="test",
            text="test",
            status="publish",
            about="css",
            image=self.fake_image,
            author=self.user,
        )
         
        
        self.comment = Comment.objects.create(
            post=self.post,
            author=self.user,
            text="test",
        )
        
    
    
    
    def test_home(self):
        response = self.client.get(reverse("home"))
        
        self.assertEqual(response.status_code, 200)
        
    def test_detail(self):
        response = self.client.get(reverse("detail",args=[self.post.id]))
        
        self.assertEqual(response.status_code, 200)
        
        
    def test_like(self):
        response = self.client.get(reverse("like_post",args=[self.post.id]))
        
        self.assertEqual(response.status_code, 200)
        
    # def test_delete_comment(self):
    #     response = self.client.delete(reverse("delete_comment",args=[self.comment.id]))
        
        
    #     self.assertEqual(response.status_code, 200)
        
    # def test_edit_comment(self):
    #     response = self.client.get(reverse("edit_comment",args=[self.comment.id]))
        
    #     self.assertEqual(response.status_code, 200)
    
    # def test_add(self):

    #     # 2. لاگین کاربر
    #     self.client.login(username='testuser', password='testpass123')
        
    #     # 3. ایجاد پست تستی
    #     self.post = Post.objects.create(                    
    #         title="test",
    #         text="test",
    #         iamge=self.fake_image,
    #         status="publish",
    #         about="java",
    #         author=self.user,
    #         )

    # # def test_add(self):
    # #     # 1. آماده‌سازی داده‌های فرم
    # #     form_data = {
    # #         'title': 'New Post',
    # #         'content': 'New Content',
    # #         # اگر فیلدهای دیگری دارید اضافه کنید
    # #     }
        
    # #     # 2. ارسال درخواست POST
    # #     response = self.client.post(reverse('add_post'), form_data)
        
    # #     # 3. بررسی ریدایرکت
    # #     self.assertRedirects(response, reverse('home'))
        
    # #     # 4. بررسی ایجاد پست جدید
    # #     self.assertEqual(Post.objects.count(), 2)  # پست موجود + پست جدید
    # #     new_post = Post.objects.latest('id')
    # #     self.assertEqual(new_post.title, 'New Post')
    # #     self.assertEqual(new_post.author, self.user)