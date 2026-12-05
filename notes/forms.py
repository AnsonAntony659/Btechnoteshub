
from django import forms
from .models import Note


class NoteUploadForm(forms.ModelForm):

    class Meta:
        model = Note

        fields = [
            'title',
            'subject',
            'file',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter note title'
            }),

            'subject': forms.Select(attrs={
                'class': 'form-control'
            }),

            'file': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf'
            }),
        }

    def clean_file(self):
        file = self.cleaned_data.get('file')

        if file:
            if not file.name.lower().endswith('.pdf'):
                raise forms.ValidationError(
                    'Only PDF files are allowed.'
                )

        return file
