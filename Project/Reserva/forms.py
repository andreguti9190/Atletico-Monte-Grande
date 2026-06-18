from django import forms
from datetime import date, timedelta
from .models import Reserva,Cliente,Cancha

class ReservaForm(forms.ModelForm):

    fecha = forms.ChoiceField()

    class Meta:
        model = Reserva
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        hoy = date.today()
        fechas = []
        for i in range(0, 45):
            fecha = hoy + timedelta(days=i)
            fechas.append(
                    (fecha.isoformat(), fecha.strftime("%d/%m/%Y"))
                )
        self.fields['cancha'].queryset = Cancha.objects.filter(Activa=True)
        self.fields['fecha'].choices = fechas
class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'