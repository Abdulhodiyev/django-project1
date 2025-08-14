from django.shortcuts import render

def about_myself(request):
    return render(request, 'about_myself.html')

def about_my_hobby(request):
    return render(request, 'about_my_hobby.html')

def about_my_teacher(request):
    return render(request, 'about_my_teacher.html')
