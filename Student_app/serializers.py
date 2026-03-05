from rest_framework import serializers
from Student_app.models import StudentDB, Contacts


class Student_serializer(serializers.ModelSerializer):

    class Meta:
        model = StudentDB
        fields = (
            'Student_id',
            'Name',
            'Age',
            'Course',
            'Email',
            'Phone'
        )


class Contact_serializer(serializers.ModelSerializer):

    class Meta:
        model = Contacts
        fields = '__all__'
