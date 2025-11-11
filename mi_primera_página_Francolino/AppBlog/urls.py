from django.urls import path
from  .  import views

urlpatterns = [
    path('', views.index, name= 'index'),
    path('post/<int:pk>/', views.post_detail, name= 'post_detail'),
    path('crear/post/', views.crear_post, name='crear post'),
    path('crear/autor/', views.crear_autor, name='crear autor'),
    path('crear/Categoria', views.crear_categoria, name='crear categoria'),
]