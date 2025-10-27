from django import forms
from users.models import Course, Subject
from admins.models import SubjectFee

# -------------------------------
# Course Form
# -------------------------------
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name', 'duration']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control'}),
        }

# -------------------------------
# Subject Form
# -------------------------------
class SubjectForm(forms.ModelForm):
    course = forms.ModelChoiceField(
        queryset=Course.objects.all().order_by('name'),
        empty_label="Select Course",
        label="Course",
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Subject
        fields = ['name', 'course']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }

# -------------------------------
# SubjectFee Form
# -------------------------------
class SubjectFeeForm(forms.ModelForm):
    class Meta:
        model = SubjectFee
        fields = ['subject', 'year', 'semester', 'amount']
        widgets = {
            'subject': forms.Select(attrs={'class': 'form-control'}),
            'year': forms.Select(attrs={'class': 'form-control'}),
            'semester': forms.Select(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['subject'].queryset = Subject.objects.all().order_by('course__name', 'name')
        self.fields['subject'].label_from_instance = lambda obj: f"{obj.name} ({obj.course.name})"
