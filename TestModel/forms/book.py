from django import forms

from TestModel.models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'price']

    # 你可以在这里添加额外的验证逻辑
    def clean_title(self):
        title = self.cleaned_data['title']
        if not title:
            raise forms.ValidationError("Title is required.")
        return title