from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from datetime import date

class RegistroForm(forms.ModelForm):
    # Añadimos la contraseña con su widget para que se oculte al escribir
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Tu contraseña'}))
    
    # Creamos el campo fecha de nacimiento con el SelectDateWidget
    # Ponemos un rango de años desde 1950 hasta el año actual
    fecha_nacimiento = forms.DateField(
        widget=forms.SelectDateWidget(years=range(1950, date.today().year + 1)),
        label="Fecha de Nacimiento"
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password'] # No incluimos fecha_nacimiento aquí porque no existe en User

    # Validación limpia (clean_<nombre_del_campo>)
    def clean_fecha_nacimiento(self):
        fecha_nac = self.cleaned_data.get('fecha_nacimiento')
        if fecha_nac:
            today = date.today()
            # Calculamos la edad exacta
            edad = today.year - fecha_nac.year - ((today.month, today.day) < (fecha_nac.month, fecha_nac.day))
            
            if edad < 18:
                raise ValidationError("El contenido de Mangabot es exclusivo para adultos. Debes ser mayor de 18 años.")
        return fecha_nac