from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    title = forms.CharField(
        max_length=180,
        error_messages={"required": "Enter a task title."},
        widget=forms.TextInput(
            attrs={"placeholder": "What needs to be done?", "autofocus": True}
        ),
    )
    priority = forms.IntegerField(
        min_value=1,
        max_value=3,
        initial=2,
        error_messages={
            "min_value": "Priority must be 1, 2, or 3.",
            "max_value": "Priority must be 1, 2, or 3.",
        },
    )

    class Meta:
        model = Task
        fields = ["title", "description", "priority"]
        widgets = {
            "description": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Optional details"}
            ),
        }

    def clean_title(self) -> str:
        title = self.cleaned_data["title"].strip()
        if not title:
            raise forms.ValidationError("Enter a task title.")
        return title
