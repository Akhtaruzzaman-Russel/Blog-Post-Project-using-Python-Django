from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import *
from .decorators import *

from django.db.models import Sum


def register_view(request):

    form = RegisterForm()

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")

    return render(request,"register.html",{"form":form})


def login_view(request):

    form = LoginForm()

    if request.method == "POST":

        form = LoginForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request,username=username,password=password)

            if user:

                login(request,user)

                if user.role == "Author":
                    return redirect("author_dashboard")
                else:
                    return redirect("post_list")

    return render(request,"login.html",{"form":form})


def logout_view(request):

    logout(request)

    return redirect("login")


@login_required
@author_required
def create_category(request):

    if request.method == "POST":
        name = request.POST.get("name")
        CategoryModel.objects.create(name=name)
        return redirect("author_dashboard")

    return render(request,"create_category.html")


def post_list(request):

    posts = PostModel.objects.all()

    return render(request,"post_list.html",{"posts":posts})


def post_detail(request,id):

    post = PostModel.objects.get(id=id)

    comments = CommentModel.objects.filter(post=post)

    form = CommentForm()

    if request.method == "POST":

        if request.user.is_authenticated:

            form = CommentForm(request.POST)

            if form.is_valid():

                comment = form.save(commit=False)

                comment.author = request.user
                comment.post = post

                comment.save()

                return redirect("post_detail",id=id)

    context = {

        "post":post,
        "comments":comments,
        "form":form

    }

    return render(request,"post_detail.html",context)


@login_required
@author_required
def author_dashboard(request):

    posts = PostModel.objects.filter(author=request.user)

    total_posts = posts.count()

    total_views = posts.aggregate(Sum('views'))['views__sum'] or 0

    total_likes = posts.aggregate(Sum('likes'))['likes__sum'] or 0

    total_comments = CommentModel.objects.filter(
        post__author=request.user
    ).count()

    context = {

        'posts': posts,

        'total_posts': total_posts,

        'total_views': total_views,

        'total_likes': total_likes,

        'total_comments': total_comments

    }

    return render(request,'author_dashboard.html',context)


@login_required
@author_required
def create_post(request):

    form = PostForm()

    if request.method == "POST":

        form = PostForm(request.POST)

        if form.is_valid():

            post = form.save(commit=False)

            post.author = request.user

            post.save()

            return redirect("author_dashboard")

    return render(request,"create_post.html",{"form":form})


@login_required
@author_required
def update_post(request,id):

    post = PostModel.objects.get(id=id)

    form = PostForm(instance=post)

    if request.method == "POST":

        form = PostForm(request.POST,instance=post)

        if form.is_valid():

            form.save()

            return redirect("author_dashboard")

    return render(request,"update_post.html",{"form":form})


@login_required
@author_required
def delete_post(request,id):

    post = PostModel.objects.get(id=id)

    post.delete()

    return redirect("author_dashboard")