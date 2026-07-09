from django import forms


class DatasetUploadForm(forms.Form):
    dataset = forms.FileField(
        label="Dataset .txt file",
        help_text="Upload a text file using the format shown below.",
        widget=forms.ClearableFileInput(attrs={"accept": ".txt"}),
    )
