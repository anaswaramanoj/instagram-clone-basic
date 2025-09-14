from django.http import HttpResponse
from django.shortcuts import render, redirect
from insta.forms import CreateUserForm, LoginForm
from insta.forms import EditForm, PostForm, PostComment, EditPost, EditComment
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views import View
from insta.models import Post, Comment, Like
import datetime
from django.views.generic.detail import DetailView
from insta.tasks import send_email


def index(request):
    return HttpResponse("Hello, world.")


def register_page(request):
    form = CreateUserForm()

    if request.method == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    context = {'form': form}
    return render(request, 'insta/register.html', context)


def login_page(request):
    form = LoginForm()
    print(request.headers)
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('content')
        else:
            messages.info(request, 'Username OR password is incorrect')

    context = {'form': form}
    return render(request, 'insta/login.html', context)


def logout_user(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def content_page(request):
    context = {'user': request.user}
    return render(request, 'insta/content.html', context)


@login_required
def edit_user(request):
    form = EditForm(instance=request.user)
    if request.method == 'POST':
        edit_form = EditForm(request.POST, instance=request.user)
        if edit_form.is_valid():
            edit_form.save()
            return redirect('content')
    context = {'form': form}
    return render(request, 'insta/edit-profile.html', context)


class EditGeneric(View):
    def get(self, request):
        form = EditForm(instance=request.user)
        context = {'form': form}
        return render(request, 'insta/edit-profile.html', context)

    def post(self, request):
        edit_form = EditForm(request.POST, instance=request.user)
        edit_form.save()
        return redirect('content')


@login_required(login_url='login')
def create_post(request):
    form = PostForm()
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.created_by = request.user
            post.save()
            post.postid = post.id
            post.save()
            send_email.delay()
            return redirect('ViewPost')
    context = {'form': form}
    return render(request, 'insta/create-post.html', context)


@login_required(login_url='login')
def view_post(request):
    posts = Post.objects.all()
    context = {'posts': posts}
    return render(request, 'insta/view-post.html', context)


class PostDetailView(DetailView):
    template_name = 'insta/post-detail.html'
    model = Post
    # slug_field = 'postid'
    # slug_url_kwarg = 'postid'


@login_required(login_url='login')
def view_comments(request, post_id):
    posts = Post.objects.all()
    comments = Comment.objects.filter(post=post_id)
    context = {'posts': posts, 'comments': comments}
    return render(request, 'insta/comments.html', context)


@login_required(login_url='login')
def comment(request, post_id):
    if request.method == "POST":
        form = PostComment(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.commented_by = request.user
            comment.post = Post.objects.get(id=post_id)
            time = datetime.datetime.now()
            comment.commented_at = time
            comment.save()
            return redirect('ViewPost')
    else:
        form = PostComment()
    return render(request, 'insta/view-post.html', {'form': form})


@login_required(login_url='login')
def like_increment(request, post_id):
    post = Post.objects.get(id=post_id)
    liked_by = request.user
    existing_like = Like.objects.filter(liked_by=liked_by, post=post)
    if existing_like.exists():
        existing_like.delete()
    else:
        Like.objects.create(post=post, liked_by=liked_by)

    return redirect('ViewPost')


@login_required(login_url='login')
def edit_post(request, post_id):
    posts = Post.objects.get(id=post_id)
    post = EditPost(instance=posts)
    if request.method == 'POST':
        edit = EditPost(request.POST, request.FILES, instance=posts)
        if edit.is_valid():
            edit.save()
            return redirect('ViewPost')
    context = {'post': post}
    return render(request, 'insta/edit-post.html', context)


@login_required(login_url='login')
def delete_post(request, post_id):
    delete_post = Post.objects.get(id=post_id)
    delete_post.delete()
    return redirect('ViewPost')


@login_required(login_url='login')
def edit_comment(request, post_id):
    posts = Post.objects.get(id=post_id)
    post = EditComment(instance=posts)
    if request.method == 'POST':
        edit = EditComment(request.POST, request.FILES, instance=posts)
        if edit.is_valid():
            edit.save()
            return redirect('view_comments')
    context = {'post': post}
    return render(request, 'insta/edit-comment.html', context)
