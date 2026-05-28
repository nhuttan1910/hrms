# pyrefly: ignore [missing-import]
from rest_framework import serializers
from core.models import AssignmentType


class AssignmentTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssignmentType
        fields =[
            "id",
            "code",
            "name",
            "description",
            "is_active"
        ]


class CreateAssignmentTypeSerializer(serializers.ModelSerializer):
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
        model = AssignmentType
        fields = [
            "name",
            "description",
            "is_active"
        ]


class UpdateAssignmentTypeSerializer(serializers.ModelSerializer):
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
        model = AssignmentType
        fields = [
            "name",
            "description",
            "is_active"
        ]
