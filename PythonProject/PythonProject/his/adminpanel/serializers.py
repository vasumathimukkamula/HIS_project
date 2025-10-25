from rest_framework import serializers
from .models import Caseworker

class CaseworkerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Caseworker
        fields = ['username', 'name', 'email', 'phone', 'gender', 'password']

    def create(self, validated_data):
        user = Caseworker(
            username=validated_data['username'],
            name=validated_data['name'],
            email=validated_data['email'],
            phone=validated_data['phone'],
            gender=validated_data['gender'],
            is_active=True,
            is_staff=True,
        )
        user.set_password(validated_data['password'])
        user.save()
        return user
