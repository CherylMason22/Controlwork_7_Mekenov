from django.shortcuts import render, redirect
from webapp.models import GuestbookEntry
from webapp.forms import SearchForm, GuestbookEntryForm

def index_view(request):
    entries = GuestbookEntry.objects.filter(status='active').order_by('-created_at')

    form = SearchForm(request.GET)
    if form.is_valid():
        search_query = form.cleaned_data.get('search')
        if search_query:
            entries = entries.filter(author_name__icontains=search_query)
    return render(request, 'index.html', {'entries': entries, 'form': form})


def entry_create_view(request):
    if request.method == 'POST':
        form = GuestbookEntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('webapp:index')
    else:
        form = GuestbookEntryForm()
    return render(request, 'entry_create.html', {'form': form})