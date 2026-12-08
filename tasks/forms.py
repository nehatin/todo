from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    """
    Создание и редактирование задач.
    """

    class Meta:

        model = Task

        fields = (
            "title",
            "description",
            "priority",
            "duration_minutes",
            "is_done",
        )

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 6
                }
            ),

            "priority": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "duration_minutes": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1
                }
            ),

            "is_done": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            )
        }
