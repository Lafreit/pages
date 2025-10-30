from django.urls import path
from .views import HomePageView, AboutPageView # import the views

urlpatterns = [
    path('about/', AboutPageView.as_view(), name='about'),  # about page URL
    path('', HomePageView.as_view(), name='home'),  # home page URL
]
