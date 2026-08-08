from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import TeacherProfile

class TeacherSignupForm(UserCreationForm):
    email = forms.EmailField()
    firstname = forms.CharField(max_length=100)
    lastname = forms.CharField(max_length=100)
    
    class Meta:
        model = User
        fields = (
            'username',
            'firstname',
            'lastname',
            'email',
            'password1',
            'password2',
        )
    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs["class"] = "form-control"

        self.fields["username"].help_text = None
        self.fields["password1"].help_text = None
        self.fields["password2"].help_text = None

    def clean_email(self):

        email = self.cleaned_data["email"]

        if User.objects.filter(email=email).exists():

            raise forms.ValidationError(
                "Email already exists."
            )

        return email
    
class TeacherLoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
    
            super().__init__(*args, **kwargs)
    
            for field in self.fields.values():
    
                field.widget.attrs["class"] = "form-control"
                
                
                
class TeacherProfileForm(forms.ModelForm):

    class Meta:

        model = TeacherProfile

        fields = [

            "image",

            "phone",

            "dob",

            "address",

            "city",

            "state",

            "country",

        ]

        widgets = {

            "dob": forms.DateInput(

                attrs={

                    "type":"date",

                    "class":"form-control"

                }

            )

        }

    def __init__(self,*args,**kwargs):

        super().__init__(*args,**kwargs)

        for field in self.fields.values():

            field.widget.attrs.setdefault(

                "class",

                "form-control"

            )


class TeacherUserForm(forms.ModelForm):

    class Meta:

        model = User

        fields = [

            "first_name",

            "last_name",

            "email"

        ]

    def __init__(self,*args,**kwargs):

        super().__init__(*args,**kwargs)

        for field in self.fields.values():

            field.widget.attrs["class"]="form-control"

    def clean_email(self):

        email=self.cleaned_data["email"]

        qs=User.objects.exclude(
            pk=self.instance.pk
        ).filter(
            email=email
        )

        if qs.exists():

            raise forms.ValidationError(
                "Email already exists."
            )

        return email
    