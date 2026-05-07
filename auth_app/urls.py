from os import name

from django.urls import path

from auth_app.views import AuthPageView, HomePageView

# from .views import auth_page_view


urlpatterns = [
    # path('', auth_page_view, name = 'auth'),
    path('', AuthPageView.as_view(), name='auth'),
    path('about/', HomePageView.as_view(), name='about'),

]