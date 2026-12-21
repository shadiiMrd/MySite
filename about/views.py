from django.db.models import Prefetch
from django.shortcuts import render
from .models import Skill, SkillCategory

def myStory(request):
    return render(request, 'about/my_story.html')


def skills(request):
    categories = SkillCategory.objects.prefetch_related(
        Prefetch("skills", queryset=Skill.objects.filter(is_active=True))
    )
    return render(request, "about/skill.html", {"skill_categories": categories})

def education(request):
    return render(request, 'about/education.html')

