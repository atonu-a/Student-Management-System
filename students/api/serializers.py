from rest_framework import serializers
from students.models import Student, ExamResult


class ResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamResult
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    # results = serializers.StringRelatedField(many=True)
    results = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name="results")
    class Meta:
        model = Student
        fields = '__all__'
        
