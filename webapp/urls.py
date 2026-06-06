from django.urls import path
from webapp.views import index_view, entry_create_view

app_name = 'webapp'

urlpatterns = [
    path('', index_view, name='index'),
    path('add/', entry_create_view, name='entry_add'), 
]