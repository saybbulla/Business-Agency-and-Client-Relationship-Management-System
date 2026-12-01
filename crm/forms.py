from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import *
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ('username','email','first_name','last_name','company','phone')
class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ('name','email','message')
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ('service','details')
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['service'].queryset = Service.objects.filter(active=True)
class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ('title','file')
    def clean_file(self):
        f = self.cleaned_data['file']
        if f.size > 10*1024*1024: raise forms.ValidationError('Maximum file size is 10 MB.')
        return f
class TaskStatusForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('status',)
