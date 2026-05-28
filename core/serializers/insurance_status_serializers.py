from rest_framework import serializers
from core.models import InsuranceStatus

class InsuranceStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsuranceStatus
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]

class CreateInsuranceStatusSerializer(serializers.ModelSerializer):
    name = serializers.CharField(
        required=True,
        max_length=255,
        error_messages={
            "required": "Please enter your name!",
            "max_length": "Name cannot be more than 255 characters!",
        }
    )
    code = serializers.CharField(
        required=True,
        max_length=100,
        error_messages={
            "required": "Please enter your code!",
            "max_length": "Code cannot be more than 100 characters!",
        }
    )
    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )
    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = InsuranceStatus
        fields = [
            "name",
            "code",
            "description",
            "is_active"
        ]

    def validate(self, attrs):
        code = attrs.get("code")
        if InsuranceStatus.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs

class UpdateInsuranceStatusSerializer(serializers.ModelSerializer):
    name = serializers.CharField(
        required=False,
        max_length=255,
        error_messages={
            "max_length": "Name cannot be more than 255 characters!",
        }
    )
    code = serializers.CharField(
        required=False,
        max_length=100,
        error_messages={
            "max_length": "Code cannot be more than 100 characters!",
        }
    )
    description = serializers.CharField(
        required=False,
        allow_blank=True,
    )
    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = InsuranceStatus
        fields = [
            "name",
            "code",
            "description",
            "is_active"
        ]

    def validate(self, attrs):
        code = attrs.get("code")
        if code and InsuranceStatus.objects.filter(code=code).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs