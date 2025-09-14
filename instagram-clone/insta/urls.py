from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register_page, name='register'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('content/', views.content_page, name='content'),
    path('edit-profile/', views.edit_user, name='EditUser'),
    path('edit-profile-generic/', views.EditGeneric.as_view(),
         name='EditGeneric'),
    path('create-post/', views.create_post, name='CreatePost'),
    path('view-post/', views.view_post, name='ViewPost'),
    path('post-detail/<int:pk>/', views.PostDetailView.as_view(),
         name='PostDetailView'),
    path('comment/<int:post_id>/', views.comment, name='comment'),
    path('comments/<int:post_id>/', views.view_comments, name='view_comments'),
    path('likes/<int:post_id>/', views.like_increment, name='like_increment'),
    path('edit-post/<int:post_id>/', views.edit_post, name='edit_post'),
    path('delete-post/<int:post_id>/', views.delete_post, name='delete_post'),
]
