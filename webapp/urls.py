from django.urls import path
from webapp.views import index_view, entry_create_view, entry_edit_view, entry_delete_view

app_name = 'webapp'

urlpatterns = [
    path('', index_view, name='index'),
    path('add/', entry_create_view, name='entry_add'),
    path('<int:pk>/edit/', entry_edit_view, name='entry_edit'),
    path('<int:pk>/delete/', entry_delete_view, name='entry_delete'),
]