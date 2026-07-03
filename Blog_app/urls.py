from django.urls import path
from . import views
app_name="Blog_app"
urlpatterns = [
    path('',views.HomeView,name="allblogs"),
    path('addblog',views.AddBlog,name="addblog"),
    path('editblog/slug',views.AddBlog,name="editblog"),
    path('editblog/<slug:slug>',views.AddBlog,name="editblog"),
    path('delete/<slug:slug>',views.DeleteBlog,name="deleteblog"),
    path('blog/<slug:slug>',views.BlogDetail,name="blogdetail"),
    path('blog/<slug:slug>/comment/',views.AddComment,name="addcomment"),
    path('dashboard',views.DashboardView,name="dashboard")
]
