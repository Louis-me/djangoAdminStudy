from django import forms
from ..models import Author, AuthorDetail

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'age']

class AuthorDetailForm(forms.ModelForm):
    class Meta:
        model = AuthorDetail
        fields = ['gender', 'tel', 'addr', 'birthday']
