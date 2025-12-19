from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='login'),
    path('home/', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('picture/<int:picture_id>/', views.picture_detail, name='picture_detail'),
    path('picture/<int:picture_id>/add-keyphrase/', views.add_keyphrase, name='add_keyphrase'),
    path('picture/<int:picture_id>/remove-keyphrase/<int:keyphrase_id>/', views.remove_keyphrase, name='remove_keyphrase'),
    path('logout/', views.logout, name='logout'),
]

