from django import forms
from . models import *

class CommentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=['name','title','content']

        widgets={
            'name':forms.TextInput(attrs={'placeholder':'Enter Your Name'}),
            'title':forms.TextInput(attrs={'placeholder':'Enter title'}),
            'content':forms.Textarea()
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        common_class=""
        for field in self.fields.values():
            field.widget.attrs.update({'class':common_class})

class SeoForm(forms.ModelForm):
    class Meta:
        model=Seo
        fields=['meta_title','meta_description','keywords']
        
        widgets={
            'meta_title':forms.TextInput(attrs={'placeholder':'Enter meta_title'}),
            'meta_description':forms.TextInput(attrs={'placeholder':'Enter meta_descrption'}),
            'keywords':forms.TextInput(attrs={'placeholder':'Enter meta_keywords'})
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        common_class=""
        for field in self.fields.values():
            field.widget.attrs.update({'class':common_class})

class BlogForm(forms.ModelForm):
    class Meta:
        model=Blog
        fields=['title','blog_img','content','category']
        
        labels={
            'title':'Enter Title',
        }
        widgets={
            'title':forms.TextInput(attrs={'placeholder':'Enter title'}),
            'content':forms.Textarea(),
            'category':forms.Select()
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        common_class=""
        for field in self.fields.values():
            field.widget.attrs.update({'class':common_class})