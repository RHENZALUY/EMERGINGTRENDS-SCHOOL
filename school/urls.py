from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', include('highschool.urls')),
    
    path("__debug__/", include("django_browser_reload.urls")),
]