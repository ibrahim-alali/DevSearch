from django.forms import ModelForm
from django import forms
from .models import Project, Review

class projectform(ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'featured_image' , 'demo_link', 'source_link', 'tags']
        widgets = {
            'tags': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super(projectform, self).__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})

        #self.fields['title'].widget.attrs.update(
         #   {'class': 'input', 'placeholder': 'add title'})


class ReviewForm(ModelForm):
    class Meta:
        model = Review
        fields = ['value', 'body']
        labels = {
            'value': 'Place your vote',
            'body': 'Add a comment with your vote',
        }
        widgets = {
            'value': forms.RadioSelect(),
        }

    def __init__(self, *args, **kwargs):
        super(ReviewForm, self).__init__(*args, **kwargs)

        self.fields['value'].widget.attrs.update({'class': 'singleproject__vote-radio'})
        self.fields['body'].widget.attrs.update({'class': 'singleproject__textarea'})