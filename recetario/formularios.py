from django import forms
from datetime import date

class FormularioDeContacto(forms.Form):
    #Cada atributo se traduce como un campo/input en el form , aqui pudo usarse  la clase meta .
    nombre = forms.CharField(label="Escribe tu nombre", max_length=100, widget=forms.TextInput(attrs={"class": "form-control"}))
    email = forms.EmailField(label="Escribe tu correo electrónico", widget=forms.EmailInput(attrs={"class": "form-control"}))
    asunto = forms.CharField(label="Escribe el asunto", required=False, max_length=15, widget=forms.TextInput(attrs={"class": "form-control"}))
    mensaje = forms.CharField(label="Escribe tu mensaje", widget=forms.Textarea(attrs={"class": "form-control"})) #No existe un TextField, sino que explícitamente hay que indicar que ese campo será textarea
    subscripcion = forms.BooleanField(label="Deseo recibir notificaciones", required=False)

def validar_fecha_futura(valor):
    if valor <= date.today():
        raise forms.ValidationError("La fecha del evento debe ser futura.")
    
class FormularioDeEventos(forms.Form):
    nombre = forms.CharField(
        label="Escribe el nombre del evento",
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )

    fecha = forms.DateField(
        label="Escribe la fecha de tu evento",
        validators=[validar_fecha_futura],
        widget=forms.DateInput(attrs={"class": "form-control", "type": "date"})
    )

    ubicacion = forms.CharField(
        label="Escribe la ubicación",
        required=False,
        max_length=150,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )

    