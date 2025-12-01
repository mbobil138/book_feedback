from django import forms

from . models import Review
'''
class ReviewForm(forms.Form):
    user_name = forms.CharField(label="your name", max_length=100, error_messages={
        'required': 'your name must not be empty',
        'max_length': 'please enter shorter name'
    })
    review_text = forms.CharField(label = 'Your feedback', widget=forms.Textarea, max_length=200)
    rating = forms.IntegerField(label= 'your rating', min_value=1, max_value=5)
'''

class ReviewForm(forms.ModelForm):
    class Meta: # З допомогою Мета вказуєм модель з якою будем працювати
        model = Review
        fields = '__all__' #Вказує що всі колонки моделі повинні бути присутні у формі
        #exclude = ['owner_comment']
        labels = {
            'user_name': 'your name',
            'review_text': 'Your feedback',
            'rating': 'your rating'
        }
        error_messages = {
            'user_name': {
                'required': 'your name must not be empty',
                'max_length': 'please enter shorter name'
            }
        }