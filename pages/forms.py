from django import forms
from .models import Login

class LoginForm(forms.ModelForm):#bst5dm l tre2a de 3shan mktbsh tany l fields fl forms.py
    class Meta:
        model = Login    #l model eli ba5od mno l fields eli l user hysgl feha ISA
        fields = '__all__'  #b2olo hat kol l fields bt3t Login class fl models.py

#class LoginForm (forms.Form):
   # username = forms.CharField(max_length=50,label='Name',initial='Enter Username',help_text='write username<br/>',required=True)
   # password = forms.CharField(max_length=50, widget= forms.PasswordInput )#disabled= True