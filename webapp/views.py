from django.shortcuts import render
from webapp.models import GuestbookEntry
from webapp.forms import SearchForm

def index_view(request):
    entries = GuestbookEntry.objects.filter(status='active').order_by('-created_at')

    form = SearchForm(request.GET)
    if form.is_valid():
        search_query = form.cleaned_data.get('search')
        if search_query:
            entries = entries.filter(author_name__icontains=search_query)
    return render(request, 'index.html', {'entries': entries, 'form': form})