from django import forms

class EvaluarForm(forms.Form):
    funcionalidad = forms.IntegerField(label="Funcionalidad (%)", min_value=0, max_value=100)
    confiabilidad = forms.IntegerField(label="Confiabilidad (%)", min_value=0, max_value=100)
    mantenibilidad = forms.IntegerField(label="Mantenibilidad (%)", min_value=0, max_value=100)
    usabilidad = forms.IntegerField(label="Usabilidad (%)", min_value=0, max_value=100)
    eficiencia = forms.IntegerField(label="Eficiencia (%)", min_value=0, max_value=100)
    cobertura = forms.IntegerField(label="Cobertura de pruebas (%)", min_value=0, max_value=100)
