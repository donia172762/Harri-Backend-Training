from rest_framework import serializers
from .models import Students
from datetime import date
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Students
        fields = '__all__'
        read_only_fields = ['created', 'updated']
    age = serializers.SerializerMethodField()
    def get_age(self,obj):
        today = date.today()
        age = today.year - obj.birth_date.year
        if (today.month, today.day) < (obj.birth_date.month, obj.birth_date.day):
            age = age - 1
        return age

class StudentAgeSerializer(StudentSerializer):
    class Meta :
        model = Students
        fields = ['name' , 'age']