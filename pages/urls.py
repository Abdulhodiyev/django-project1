from pages.views import about_myself, about_my_hobby, about_my_teacher
from django.urls import path

app_name = 'pages'

urlpatterns = [
    path('', about_myself, name='about_myself'),
    path('about-my-hobby', about_my_hobby, name='about_my_hobby'),
    path('about-my-teacher', about_my_teacher, name='about_my_teacher')
]