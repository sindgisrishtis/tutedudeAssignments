from django.contrib import admin
from django.urls import path, include
from api.home import home

urlpatterns = [
    path('', home),  # <-- homepage
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]
