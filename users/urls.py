from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/',    views.login_view,    name='login'),
    path('logout/',   views.logout_view,   name='logout'),

    path('list/',              views.user_list,   name='user_list'),
    path('detail/<int:pk>/',   views.user_detail, name='user_detail'),
    path('create/',            views.user_create, name='user_create'),
    path('update/<int:pk>/',   views.user_update, name='user_update'),
    path('delete/<int:pk>/',   views.user_delete, name='user_delete'),
]