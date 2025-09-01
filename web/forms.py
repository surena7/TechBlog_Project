from django import forms
from .models import Post,Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'text', 'status', 'about', 'image']
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows':2}), 
        }
        
class CommentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=['text']