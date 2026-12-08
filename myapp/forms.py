
from django import forms
from myapp.models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class RegisterForm(UserCreationForm):
    class Meta:
        model = UserInfoModel
        fields = ["username", "full_name", "address"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].help_text = None
        self.fields["password1"].help_text = None
        self.fields["password2"].help_text = None

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})


class PatientRegisterForm(UserCreationForm):
    age = forms.IntegerField(
        min_value=1,
        max_value=120,
        label="Age",
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "e.g. 22",
        })
    )

    gender = forms.ChoiceField(
        label="Gender",
        choices=[
            ("", "Select Gender"),
            ("Male", "Male"),
            ("Female", "Female"),
            ("Other", "Other"),
        ],
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    class Meta:
        model = UserInfoModel
        fields = ["username"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.order_fields([
            "username",
            "age",
            "gender",
            "password1",
            "password2",
        ])

        self.fields["username"].help_text = None
        self.fields["username"].widget.attrs.update({
            "placeholder": "Enter username"
        })

        self.fields["password1"].help_text = None
        self.fields["password1"].widget.attrs.update({
            "placeholder": "Enter password"
        })

        self.fields["password2"].help_text = None
        self.fields["password2"].widget.attrs.update({
            "placeholder": "Confirm password"
        })

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})


class DoctorRegisterForm(UserCreationForm):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "e.g. abc@gmail.com",
        })
    )

    phone = forms.CharField(
        max_length=15,
        label="Phone",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "e.g. 12345",
        })
    )

    specialization = forms.CharField(
        max_length=100,
        label="Specialization",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "e.g. Cardiology",
        })
    )

    department = forms.ModelChoiceField(
        queryset=DepartmentModel.objects.none(),
        required=False,
        label="Department",
        empty_label="Select Department (Optional)",
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    class Meta:
        model = UserInfoModel
        fields = ["username"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.order_fields([
            "username",
            "email",
            "phone",
            "specialization",
            "department",
            "password1",
            "password2",
        ])

        self.fields["department"].queryset = DepartmentModel.objects.all()

        self.fields["username"].help_text = None
        self.fields["username"].widget.attrs.update({
            "placeholder": "Enter username"
        })

        self.fields["password1"].help_text = None
        self.fields["password1"].widget.attrs.update({
            "placeholder": "Enter password"
        })

        self.fields["password2"].help_text = None
        self.fields["password2"].widget.attrs.update({
            "placeholder": "Confirm password"
        })

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})


class loginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})


class Add_Department_Form(forms.ModelForm):
    class Meta:
        model = DepartmentModel
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})


class Add_Doctor_Form(forms.ModelForm):
    class Meta:
        model = DoctorModel
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})


class Add_Patient_Form(forms.ModelForm):
    class Meta:
        model = PatientModel
        exclude = ["discharge_date"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})
