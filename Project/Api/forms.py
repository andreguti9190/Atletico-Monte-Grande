from django import forms
from .models import Usuario

class UsuarioLoginForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['Email','Clave']
        widgets = {
            "Email": forms.TextInput(attrs={
                "placeholder": "Ingrese su email"
            }),
            "Clave": forms.PasswordInput(attrs={
                "placeholder": "Ingrese su contraseña"
            })
        }
class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['Nombre','Email','Activo','RolUsuario']


