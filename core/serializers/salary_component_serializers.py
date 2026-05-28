from rest_framework import serializers
from core.models import SalaryComponent

class SalaryComponentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryComponent
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"
        ]

class CreateSalaryComponentSerializer(serializers.ModelSerializer):
    code = serializers.CharField(
        required=True,
        max_length=100,
        error_messages={
            "required": "Please enter your code!",
            "max_length": "Code cannot be more than 100 characters!",
        }
    )
    name = serializers.CharField(
        required=True,
        max_length=255,
        error_messages={
            "required": "Please enter your name!",
            "max_length": "Name cannot be more than 255 characters!",
        }
    )
    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )
    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = SalaryComponent
        fields = [
            "code",
            "name",
            "description",
            "is_active"
        ]

    def validate(self, attrs):
        code = attrs.get("code")
        if SalaryComponent.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs

class UpdateSalaryComponentSerializer(serializers.ModelSerializer):
    code = serializers.CharField(
        required=False,
        max_length=100,
        error_messages={
            "max_length": "Code cannot be more than 100 characters!",
        }
    )
    name = serializers.CharField(
        required=False,
        max_length=255,
        error_messages={
            "max_length": "Name cannot be more than 255 characters!",
        }
    )
    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )
    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = SalaryComponent
        fields = [
            "code",
            "name",
            "description",
            "is_active"
        ]

    def validate(self, attrs):
        code = attrs.get("code")
        if code and SalaryComponent.objects.filter(code=code).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs
