from django.urls import path
from .views import *

urlpatterns = [
    path('',post_list,name='home'),
    path('<int:post_id>/',post_detail,name='detail'),
    path('add/',add_post,name='add'),
    path("<int:post_id>/edit/",edit_post,name='edit'),
    path("<int:post_id>/delete/",delete_post,name='delete'),
    path('edit-comment/<int:comment_id>/',edit_comment,name='edit_comment'),
    path('delete-comment/<int:comment_id>/',delete_comment,name='delete_comment'),
    path('like/<int:post_id>/',like_post,name='like_post'),
]