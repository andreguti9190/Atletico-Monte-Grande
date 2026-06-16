from django import forms
from .models import Usuario

class UsuarioLoginForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['Email','Clave']
class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = '__all__'


