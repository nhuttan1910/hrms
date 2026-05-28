from rest_framework import serializers
from core.models import OrganizationUnitType


class OrganizationUnitTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrganizationUnitType
        fields = [
            "id",
            "code",
            "name",
            "description",
            "is_active"]


class CreateOrganizationUnitTypeSerializer(serializers.ModelSerializer):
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
        model = OrganizationUnitType
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if OrganizationUnitType.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs


class UpdateOrganizationUnitTypeSerializer(serializers.ModelSerializer):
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
        model = OrganizationUnitType
        fields = [
            "code",
            "name",
            "description",
            "is_active"]

    def validate(self, attrs):
        code = attrs.get("code")
        if code and OrganizationUnitType.objects.filter(code=code).exists():
            raise serializers.ValidationError("Code already exists!")
        return attrs