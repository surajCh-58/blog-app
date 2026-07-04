from django.shortcuts import *
from . models import *
from . forms import *
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction 
# Create your views here.
def HomeView(request):
    posts=Blog.objects.all()
    return render(request,"home.html",{'post':posts})
@transaction.atomic
@login_required
def AddBlog(request,slug=None):
    blog_instance=get_object_or_404(Blog,slug=slug) if slug else None
    seo_instance=get_object_or_404(Seo,blog=blog_instance) if blog_instance else None
    if request.method=="POST":
        form_b=BlogForm(request.POST,instance=blog_instance)
        form_s=SeoForm(request.POST,instance=seo_instance)
        if form_b.is_valid() and form_s.is_valid():
            blog=form_b.save(commit=False)
            blog.authors=request.user
            blog.save()
            seo=form_s.save(commit=False)
            seo.blog=blog
            seo.save()
            messages.success(request,"Blog has been craeted sucessfully")
            return redirect("Blog_app:allblogs")
    else:
        form_b=BlogForm(instance=blog_instance)
        form_s=SeoForm(instance=seo_instance)
    context={
        'f_b':form_b,
        'f_s':form_s
    }
    return render(request,"AddBlog.html",context)

def DeleteBlog(request,slug):
    blog=get_object_or_404(Blog,slug=slug)
    blog.delete()
    return redirect("Blog_app:dashboard")

def BlogDetail(request,slug):
    blog=get_object_or_404(Blog,slug=slug)
    comments=blog.comments.filter(is_approved=True) #related_name=comments
    context={
        'blog':blog,
        'comment':comments,
        'comment_form':CommentForm()
    }
    return render(request,"blogdetail.html",context)

def AddComment(request,slug):
    blog=get_object_or_404(Blog,slug=slug)
    if request.method=="POST":
        form=CommentForm(request.POST)
        if form.is_valid():
            comment=form.save(commit=False)
            comment.blog=blog
            comment.save()
            print("comment saved")
    return redirect("Blog_app:blogdetail",slug=blog.slug)


@login_required
def DashboardView(request):
    blogs=Blog.objects.all()
    return render(request,"dashboard.html",{'blogs':blogs})