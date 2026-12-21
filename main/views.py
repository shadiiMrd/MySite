from django.shortcuts import render
from project.models import Project
from about.models import Skill, SkillCategory
from django.db.models import Prefetch


def main(request):
    skill_categories = SkillCategory.objects.prefetch_related(
        Prefetch("skills", queryset=Skill.objects.filter(is_active=True))
    )
    projects = Project.objects.all()
    context = {
        "skill_categories": skill_categories,
        'projects': projects,
    }
    return render(request, "main/home.html", context)