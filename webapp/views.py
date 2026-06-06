from django.shortcuts import render, redirect, get_object_or_404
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


def entry_edit_view(request, pk):
    entry = get_object_or_404(GuestbookEntry, pk=pk)
    if request.method == 'POST':
        form = GuestbookEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('webapp:index')
    else:
        form = GuestbookEntryForm(instance=entry)
    return render(request, 'entry_edit.html', {'form': form, 'entry': entry})


def entry_delete_view(request, pk):
    entry = get_object_or_404(GuestbookEntry, pk=pk)
    error = None
    if request.method == 'POST':
        email_confirm = request.POST.get('email_confirm')
        if email_confirm == entry.author_email:
            entry.delete()
            return redirect('webapp:index')
        else:
            error = "Введен неверный email. Введите корректную почту для удаления"
    return render(request, 'entry_delete.html', {'entry': entry, 'error': error})