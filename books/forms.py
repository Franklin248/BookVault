from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "description", "image"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter book title"}),
            "author": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter author's name"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 5, "placeholder": "Write a short description"}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control", "accept": "image/*"}),
        }
        labels = {
            "title": "Title",
            "author": "Author",
            "description": "Description",
            "image": "Upload Image",
        }
