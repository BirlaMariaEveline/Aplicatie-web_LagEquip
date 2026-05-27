from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class StudentRegisterForm(UserCreationForm):
    first_name = forms.CharField(label="Prenume", max_length=100)
    last_name = forms.CharField(label="Nume", max_length=100)
    email = forms.EmailField(label="Email instituțional")
    grupa = forms.CharField(label="Grupa", max_length=20)

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'grupa',
            'password1',
            'password2'
        ]

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Această adresă de email este deja folosită.")

        if not email.endswith('@stud.etti.upb.ro'):
            raise forms.ValidationError("Trebuie folosit un email instituțional.")

        return email