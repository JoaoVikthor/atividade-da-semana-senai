from django import forms
from .models import Servidor


class ServidorModelForm(forms.ModelForm):
    class Meta:
        model = Servidor
        fields = ['nome', 'ip', 'ativo']

        labels = {
            'nome': 'Nome do Ativo',
            'ip': 'Endereço IP',
            'ativo': 'Ativo',
        }

        help_texts = {
            'ativo': 'Desmarque esta opção caso o servidor esteja em manutenção programada.'
        }

        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-input-padrao',
                'placeholder': 'Exemplo: srv-banco-dados-01'
            }),
            'ip': forms.TextInput(attrs={
                'class': 'form-input-padrao',
                'placeholder': 'Exemplo: 192.168.1.50'
            }),
        }