from django.shortcuts import render

from project.models import Project


def main(request):
    print('1')
    projects = Project.objects.all().order_by('sort')
    return render(request, 'main/home.html' ,
                  {'projects': projects})
