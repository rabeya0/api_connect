from rest_framework import serializers
from .models import *
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=StudentModel
        fields="__all__"


class teacherSerializer(serializers.ModelSerializer):
    class Meta:
        model=Teachermodel
        fields="__all__"

class doctorSerializer(serializers.ModelSerializer):
    class Meta:
        model=Doctormodel
        fields="__all__"

class patientSerializer(serializers.ModelSerializer):
    class Meta:
        model=Patientmodel
        fields="__all__"

class employeeSerializer(serializers.ModelSerializer):
    class Meta:
        model=Employeemodel
        fields="__all__"