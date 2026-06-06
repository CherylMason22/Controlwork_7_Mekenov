from django import forms

class SearchForm(forms.Form):
    search = forms.CharField(
        max_length=100,
        required=False,
        label="Имя автора",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Поиск по имени автора'
        })
    )