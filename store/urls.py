


from django.urls import path
from .views import*
urlpatterns = [
   path("", registerPage, name='registerPage'),
   path("login/", loginPage, name='loginPage'),
   path("dashboard/", dashboardPage, name='dashboardPage'),

]
