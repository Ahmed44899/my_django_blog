from django.urls import path
from . import views

urlpatterns = [
    path('index',views.index, name = 'index'),
    path('dashboard',views.Dashboard, name = 'dashboard'),
    path('animation',views.Animation, name = 'animation'),
    path('website',views.Website, name = 'website'),
    path('cruds',views.Cruds, name = 'cruds'),
    path('myprojects',views.MyProjects, name = 'myprojects'),
    path('login',views.login, name = 'login'),
]
#kda b2olo lw l path fady, sha8al l 
#function de eli fl views