from django import forms

class CSVUploadForm(forms.Form):
    csv_file = forms.FileField(label='Wybierz plik CSV')
    default_account = forms.CharField(max_length=100, initial='MojeKonto', required=False)
