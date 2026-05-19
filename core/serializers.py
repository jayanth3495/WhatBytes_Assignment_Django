from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Patient, Doctor, Mapping
from .exceptions import DuplicateMappingError


class RegisterSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255, required=True)
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, min_length=6, required=True)

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Email already registered')
        return value

    def create(self, validated_data):
        name = validated_data.get('name')
        email = validated_data.get('email')
        password = validated_data.get('password')
        
        name_parts = name.split(' ', 1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ''
        
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        return user

    def to_representation(self, instance):
        return {
            'id': instance.id,
            'name': f'{instance.first_name} {instance.last_name}'.strip(),
            'email': instance.email,
            'username': instance.username,
        }


class PatientSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source='created_by.username')

    class Meta:
        model = Patient
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'created_by')

    def validate_age(self, value):
        if value < 0 or value > 150:
            raise serializers.ValidationError('Age must be between 0 and 150')
        return value

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('Patient name cannot be empty')
        return value


class DoctorSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source='created_by.username')

    class Meta:
        model = Doctor
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'created_by')

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('Doctor name cannot be empty')
        return value


class MappingSerializer(serializers.ModelSerializer):
    assigned_by = serializers.ReadOnlyField(source='assigned_by.username')
    patient = serializers.PrimaryKeyRelatedField(queryset=Patient.objects.all())
    doctor = serializers.PrimaryKeyRelatedField(queryset=Doctor.objects.all())

    class Meta:
        model = Mapping
        fields = '__all__'
        read_only_fields = ('id', 'assigned_at', 'assigned_by')

    def validate(self, data):
        patient = data.get('patient')
        doctor = data.get('doctor')
        
        if Mapping.objects.filter(patient=patient, doctor=doctor).exists():
            raise DuplicateMappingError('This patient-doctor mapping already exists')
        
        return data
