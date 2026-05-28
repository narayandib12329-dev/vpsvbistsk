from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('academics/', views.academics, name='academics'),
    path('facilities/', views.facilities, name='facilities'),
    path('syllabus/', views.syllabus, name='syllabus'),
    path('downloads/', views.downloads, name='downloads'),
    path('gallery/', views.gallery, name='gallery'),
    path('gallery/<int:pk>/', views.gallery_album, name='gallery_album'),
    path('admission/', views.admission, name='admission'),
    path('notices/', views.notices, name='notices'),
    path('contact/', views.contact, name='contact'),
    path('mandatory-disclosure/', views.mandatory_disclosure, name='mandatory_disclosure'),
    path('staff/<int:category_id>/', views.staff_list, name='staff_list'),
    path('career/', views.career, name='career'),
]
