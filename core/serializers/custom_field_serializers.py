from django.core.exceptions import ValidationError
from rest_framework import serializers
from django.contrib.contenttypes.models import ContentType

from core.models import EmployeeCustomField

class EmployeeCustomFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeCustomField
        fields = ["id", "field_name", "label", "field_type", "is_required", "validation_rule", "display_order", "is_active"]

class CreateEmployeeCustomFieldSerializer(serializers.Serializer):
    content_type = serializers.IntegerField(
        required=True,
        error_messages={
            "required": "Please select content type!",
            "invalid": "Enter a valid content type id!",
        }
    )
    field_name = serializers.CharField(
        required=True,
        error_messages={
            "required": "Please enter field name!",
            "blank": "Field name cannot be empty!",
        }
    )
    label = serializers.CharField(
        required=True,
        error_messages={
            "required": "Please enter label!",
            "blank": "Label cannot be empty!",
        }
    )
    field_type = serializers.CharField(
        required=True,
        error_messages={
            "required": "Please select field type!",
            "blank": "Field type cannot be empty!",
        }
    )
    is_required = serializers.BooleanField(required=False)
    validation_rule = serializers.CharField(required=False, allow_blank=True)
    display_order = serializers.IntegerField(required=False)

    def validate_field_name(self, value):
        if EmployeeCustomField.objects.filter(field_name=value).exists():
            raise serializers.ValidationError("A custom field with this name already exists!")
        return value
    
    def validate_label(self, value):
        if EmployeeCustomField.objects.filter(label=value).exists():
            raise serializers.ValidationError("A custom field with this label already exists!")
        return value
    
    def validate(self, data):
        content_type_id = data.get("content_type")
        if content_type_id:
            try:
                content_type = ContentType.objects.get(id=content_type_id)
                data["content_type"] = content_type
            except ContentType.DoesNotExist:
                raise serializers.ValidationError("Content type does not exist!")
        return data
    
    def create(self, validated_data):
        custom_field = EmployeeCustomField.objects.create(**validated_data)
        return custom_field
    
class UpdateEmployeeCustomFieldSerializer(serializers.Serializer):
    field_name = serializers.CharField(
        required=False,
        error_messages={
            "blank": "Field name cannot be empty!",
        }
    )
    label = serializers.CharField(
        required=False,
        error_messages={
            "blank": "Label cannot be empty!",
        }
    )
    field_type = serializers.CharField(
        required=False,
        error_messages={
            "blank": "Field type cannot be empty!",
        }
    )
    is_required = serializers.BooleanField(required=False)
    validation_rule = serializers.CharField(required=False, allow_blank=True)
    display_order = serializers.IntegerField(required=False)

    def validate_field_name(self, value):
        if EmployeeCustomField.objects.filter(field_name=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("A custom field with this name already exists!")
        return value
    
    def validate_label(self, value):
        if EmployeeCustomField.objects.filter(label=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("A custom field with this label already exists!")
        return value
    
    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance