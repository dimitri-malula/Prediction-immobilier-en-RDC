from django import forms

ZONES = [
    ('', 'Inconnue'),
    ('Gombe', 'Gombe'),
    ('Limete', 'Limete'),
    ('Kalamu', 'Kalamu'),
    ('Ngaliema', 'Ngaliema'),
]

class PredictionForm(forms.Form):
    zone = forms.ChoiceField(choices=ZONES, required=False)
    surface_m2 = forms.FloatField(required=False, min_value=10, max_value=500,
                                  label="Surface (m²), vide si inconnue")
    nombre_pieces = forms.IntegerField(min_value=1, max_value=10, label="Nombre de pièces")
    anciennete_ans = forms.FloatField(min_value=0, max_value=100, label="Ancienneté (ans)")