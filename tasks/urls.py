from django.urls import path
from tasks.views import home, contacts,login
urlpatterns = [
    path('', home, name= 'home'),
    path('contacts/', contacts, name= 'contacts'),
    path('login/', login, name = 'login')
]
