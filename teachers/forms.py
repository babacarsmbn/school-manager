from django import forms

from .models import Teacher


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ["first_name", "last_name", "email", "subject"]

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if email and not email.endswith("@isepat.edu.sn"):
            raise forms.ValidationError("Le domaine autorisé est @isepat.edu.sn.")
        return email
