from django.urls import path
from .  import views

urlpatterns=[
    path('home',views.home,name='home'),
    path('expenses',views.expenses),
    path('income',views.income),
    path('delete/<int:id>/', views.delete, name='delete_transaction'),
    path('exchange_rate/', views.exchange, name='exchange_rate'),
    path('login/', views.user_login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.user_logout, name='logout'),
]
