from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('base.urls')),  # Homepage et autres vues de base
    path('accounts/', include('registration.urls', namespace='registration')),  # <-- ajoute ceci
]
