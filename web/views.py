from django.shortcuts import render,redirect
from .models import Post,Comment
from django.shortcuts import get_object_or_404
from django.http import Http404
from .forms import PostForm,CommentForm
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.core.paginator import Paginator

def post_list(request):     
    about_filter=request.GET.get('about','all')
    if about_filter=='all':
        posts=Post.objects.filter(status='pub')
    else:
        posts=Post.objects.filter(status='pub',about=about_filter)
    
    paginator=Paginator(posts,3)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        posts_data=[]
        for post in page_obj:
            posts_data.append({
                'id':post.id,
                'title':post.title,
                'author':post.author.username,
                'about':post.about,
                'image_url':post.image.url,
                
                
            })
        return JsonResponse({'posts':posts_data,'has_next':page_obj.has_next()})
    topics=['all','HTML','CSS','PYTHON','DJANGO','C++','C#','JAVA']
    return render(request,'blog/index.html',{'posts':page_obj,'about_filter':about_filter,'topics':topics})






def post_detail(request,post_id):
    try:
         post=Post.objects.get(id=post_id)
         comments=Comment.objects.filter(post=post)
         form=None 
         post.views+=1
         post.save()
    except Post.DoesNotExist:
        return render(request,'blog/404.html',status=404)
    if  request.method=='POST':
        if request.user.is_authenticated:
            form=CommentForm(request.POST)
            if form.is_valid():
                comment=form.save(commit=False)
                comment.post=post
                comment.author=request.user
                comment.save()
                return redirect('detail',post_id=post.id)
        else:
           return redirect('login')
    else:
        form=CommentForm()
    
    return render(request,'blog/post-detail.html',{'post':post,'comments':comments,'form':form})

@login_required
def add_post(request):
    if request.method== 'POST':
        form=PostForm(request.POST,request.FILES)
        if form.is_valid():
            post=form.save(commit=False)
            post.author=request.user
            post.save()
            return redirect('home')
    else:
        form=PostForm()
    return render(request,'blog/add.html',{'form':form})



@login_required
def edit_post(request,post_id):
    post=get_object_or_404(Post,id=post_id)
    if post.author!=request.user:
        raise PermissionDenied
    
    if request.method=='POST':
        form=PostForm(request.POST,request.FILES,instance=post)
        if form.is_valid():
            form.save()
            return redirect('detail',post_id=post.id)
    else:
        form=PostForm(instance=post)
    return render(request,'blog/add.html',{'form':form,'post':post})




@login_required
def delete_post(request,post_id):
    post=get_object_or_404(Post,id=post_id)
    if post.author!=request.user:
        raise PermissionDenied
    
    if request.method=='POST':
      post.delete()
      return redirect('home')
 
    return render(request,'blog/delete_post.html',{'post':post})





   
    
    
@csrf_exempt
def edit_comment(request,comment_id):
    if not request.user.is_authenticated:
        return JsonResponse({'error':'شما وارد سیستم نشدید'},status=403)
   
    try:
        comment=Comment.objects.get(id=comment_id,author=request.user)
    except Comment.DoesNotExist:
        return JsonResponse({'error':'کامنت یافت نشد'},status=404)
   
    if request.method=='POST':
        form=CommentForm(request.POST,instance=comment)
        if form.is_valid():
            form.save()
            return JsonResponse({'message':'کامنت با موفقیت ویرایش شد','new_text':comment.text})
       
        return JsonResponse({'error':'داده های وارد شده معتبر نیستند'},status=400)
   
    return JsonResponse({'error':'درخواست نامعتبر'},status=400)

@csrf_exempt
def delete_comment(request,comment_id):
    if not request.user.is_authenticated:
        return JsonResponse({'error':'شما وارد سیستم نشدید'},status=403)
   
    try:
        comment=Comment.objects.get(id=comment_id,author=request.user)
        comment.delete()
        return JsonResponse({'message':'کامنت با موفقیت حذف شد'})
    except Comment.DoesNotExist:
        return JsonResponse({'error':'کامنت یافت نشد'},status=404)
   

@login_required
def like_post(request,post_id):
    post=get_object_or_404(Post,id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
        liked=False
    else:
        post.likes.add(request.user)
        liked=True
    
    return JsonResponse({'liked':liked,'total_likes':post.total_likes()})