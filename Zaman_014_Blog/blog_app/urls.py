from django.urls import path
from . import views

urlpatterns = [

path('',views.post_list,name="post_list"),

path('login/',views.login_view,name="login"),

path('register/',views.register_view,name="register"),

path('logout/',views.logout_view,name="logout"),

path('category/create/',views.create_category,name="create_category"),

path('post/<int:id>/',views.post_detail,name="post_detail"),

path('author/dashboard/',views.author_dashboard,name="author_dashboard"),

path('post/create/',views.create_post,name="create_post"),

path('post/update/<int:id>/',views.update_post,name="update_post"),

path('post/delete/<int:id>/',views.delete_post,name="delete_post"),

]