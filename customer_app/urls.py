from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_customer, name='add_customer'),
    path('upload_xml/', views.upload_xml, name='upload_xml'),
    path('update/<str:account_id>/', views.update_customer, name='update_customer'),
    path('delete/<str:account_id>/', views.delete_customer, name='delete_customer'),
]
