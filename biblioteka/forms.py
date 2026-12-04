from django import forms

from .models import Book, Author


class BookForm(forms.ModelForm):

    class Meta:
        model = Book

        fields = [
            "title",
            "author",
            "year",
            "category",
            "available",
            "description",
        ]
        labels = {
            "title": "Tytuł",
            "author": "Autor",
            "year": "Rok wydania",
            "category": "Kategoria",
            "available": "Dostępna",
            "description": "Opis",
            }
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    }
                ),
            "year": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    }
                ),
            
            "category": forms.TextInput(
                attrs={
                    "class": "form-control",
                    }
                ),
            
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                    }
                ),
            }

class AuthorForm(forms.ModelForm):

    class Meta:
        model = Author

        fields = [
            "first_name",
            "last_name",
        ]

        labels = {
            "first_name": "Imię",
            "last_name": "Nazwisko",
        }