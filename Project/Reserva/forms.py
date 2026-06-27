from django import forms
from datetime import date, timedelta
from .models import Reserva,Cliente,Cancha
class ReservaForm(forms.ModelForm):
    fecha = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"})
    )

    class Meta:
        model = Reserva
        fields = "__all__"
    def clean(self):
        cleaned_data = super().clean()

        fecha = cleaned_data.get("fecha")
        hora = cleaned_data.get("horario")
        cancha = cleaned_data.get("cancha")

        if Reserva.objects.filter(
            fecha=fecha,
            horario=hora,
            cancha=cancha
        ).exists():
            raise forms.ValidationError(
                "Ya existe una reserva para esa cancha, fecha y hora."
            )

        return cleaned_data
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        hoy = date.today()
        maximo = hoy + timedelta(days=31)

        self.fields["cancha"].queryset = Cancha.objects.filter(Activa=True)

        self.fields["fecha"].widget.attrs.update({
            "min": hoy.isoformat(),
            "max": maximo.isoformat(),
        })

class BuscarReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ["cliente", "cancha", "fecha", "horario"]
        widgets = {
            "fecha": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for campo in self.fields.values():
            campo.required = False

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'