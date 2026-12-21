from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.contrib.sitemaps.views import sitemap
from main.sitemaps import StaticViewSitemap, ProjectSitemap

sitemaps = {
    "static": StaticViewSitemap,
    "projects": ProjectSitemap,
}
urlpatterns = ([
                   path(
                       "googleca4df131099b8f73.html",
                       TemplateView.as_view(template_name="googleca4df131099b8f73.html"),
                   ),
                   path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
                   path('admin/', admin.site.urls),
                   path('', include('main.urls'), name='main'),
                   path('about/', include('about.urls'), name='about'),
                   path('project/', include('project.urls'), name='project'),
                   path('contact/', include('contact.urls'), name='contact'),
                   path('experience/', include('experience.urls'), name='experience'),

               ] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) +
               static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT))
