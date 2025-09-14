from insta.models import InstaUser, Post, Comment
from django import forms


class CreateUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    # password1 = forms.CharField(widget=forms.PasswordInput)
    # password2 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = InstaUser
        fields = ['username', 'first_name', 'last_name', 'email',
                  'dob', 'gender', 'blood_group', 'phone_number']

    def save(self):
        password = self.cleaned_data.get('password')
        user = super(CreateUserForm, self).save(commit=False)
        user.set_password(password)
        user.save()
        return user


class LoginForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = InstaUser
        fields = ['username', 'password']


class EditForm(forms.ModelForm):
    class Meta:
        model = InstaUser
        fields = ['username', 'first_name', 'last_name', 'email', 'dob',
                  'gender', 'blood_group', 'phone_number']


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content', 'caption', 'description']


class PostComment(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['comment']


class EditPost(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content', 'caption', 'description']


class EditComment(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['comment']
