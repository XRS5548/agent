from django.conf import settings
from django.conf.urls.static import static 
from django.contrib import admin

from login import views

from django.urls import path
urlpatterns = [
    # your urls
    path("login/", views.login_view, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("logout/", views.logout_view, name="logout"),
    path('signup/', views.signup, name='signup'),
]  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
