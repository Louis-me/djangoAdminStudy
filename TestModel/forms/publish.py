from django import forms

from TestModel.models import Publish


class PublishForm(forms.ModelForm):
    class Meta:
        model = Publish
        fields = ['name', 'email', 'city']

    # 你可以在这里添加额外的验证逻辑
    def clean_name(self):
        name = self.cleaned_data['name']
        if not name:
            raise forms.ValidationError("name is required.")
        return name
