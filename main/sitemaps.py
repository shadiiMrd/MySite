from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from project.models import Project  # اگه اسم مدل یا اپ فرق داره، اینجا عوضش کن


class StaticViewSitemap(Sitemap):
    protocol = "https"
    priority = 0.8
    changefreq = "monthly"

    def items(self):
        return [
            "main:main",
            "about:skill",
            "about:education",
            "about:my_story",
            "experience:list",
            "contact:info",
            "project:list",
        ]

    def location(self, item):
        return reverse(item)


class ProjectSitemap(Sitemap):
    protocol = "https"
    priority = 0.9
    changefreq = "monthly"

    def items(self):
        return Project.objects.all()

    def location(self, obj):
        return reverse("project:detail", args=[obj.id])