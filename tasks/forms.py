"""
Формы приложения задач.
"""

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
                    "class": "form-control",
                    "placeholder": "Название задачи"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 6,
                    "placeholder": "Описание задачи"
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
                    "min": 1,
                    "placeholder": "Время выполнения в минутах"
                }
            ),

            "is_done": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),
        }

    def clean_title(self):
        """
        Проверяем название.
        """

        title = self.cleaned_data["title"].strip()

        if len(title) < 3:

            raise forms.ValidationError(
                "Название должно содержать минимум 3 символа."
            )

        return title

    def clean_duration_minutes(self):
        """
        Проверка времени выполнения.
        """

        duration = self.cleaned_data[
            "duration_minutes"
        ]

        if duration < 1:

            raise forms.ValidationError(
                "Минимальное время выполнения — 1 минута."
            )

        if duration > 525600:
            raise forms.ValidationError(
                "Слишком большое время выполнения."
            )

        return duration

    def clean_description(self):
        """
        Нормализация описания.
        """

        description = self.cleaned_data.get(
            "description",
            ""
        )

        return description.strip()
