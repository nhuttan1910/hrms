from django.core.exceptions import ValidationError
from rest_framework import serializers

from core.models import OrganizationUnit, OrganizationUnitType
from core.serializers.organization_unit_types_serializers import OrganizationUnitTypeSerializer

class ParentOrganizationUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrganizationUnit
        fields = ["id", "name", "code"]

class OrganizationUnitSerializer(serializers.ModelSerializer):
    organization_unit_type = OrganizationUnitTypeSerializer(read_only=True)
    parent = ParentOrganizationUnitSerializer(read_only=True)
    class Meta:
        model = OrganizationUnit
        fields = ["id", "name", "code", "organization_unit_type", "parent", "is_active"]

class CreateOrganizationUnitSerializer(serializers.Serializer):
    name = serializers.CharField(
        required=True,
        error_messages={
            "required": "Please enter your name!",
            "blank": "Name cannot be empty!",
        }
    )
    code = serializers.CharField(
        required=True,
        error_messages={
            "required": "Please enter your code!",
            "blank": "Code cannot be empty!",
        }
    )
    organization_unit_type_id = serializers.IntegerField(
        required=True,
        error_messages={
            "required": "Please enter organization unit type id!",
            "invalid": "Enter a valid organization unit type id!",
        }
    )
    parent_id = serializers.IntegerField(
        required=False,
        allow_null=True,
        error_messages={
            "invalid": "Enter a valid parent organization unit id!",
        }
    )
    is_active = serializers.BooleanField(default=True)

    class Meta:
        model = OrganizationUnit
        fields = [
            "name",
            "code",
            "organization_unit_type_id",
            "parent_id",
            "is_active"]
        
    def validate(self, data):
        organization_unit_type_id = data.get("organization_unit_type_id")
        parent_id = data.get("parent_id")

        if organization_unit_type_id:
            try:
                organization_unit_type = OrganizationUnitType.objects.get(id=organization_unit_type_id)
                data["organization_unit_type"] = organization_unit_type
            except OrganizationUnitType.DoesNotExist:
                raise serializers.ValidationError("Organization unit type does not exist!")
            
        if parent_id:
            try:
                parent = OrganizationUnit.objects.get(id=parent_id)
                data["parent"] = parent
            except OrganizationUnit.DoesNotExist:
                raise serializers.ValidationError("Parent organization unit does not exist!")

        return data
        
    def create(self, validated_data):
        organization_unit = OrganizationUnit.objects.create(**validated_data)
        return organization_unit
    
class UpdateOrganizationUnitSerializer(serializers.Serializer):
    name = serializers.CharField(
        required=False,
        error_messages={
            "blank": "Name cannot be empty!",
        }
    )
    code = serializers.CharField(
        required=False,
        error_messages={
            "blank": "Code cannot be empty!",
        }
    )
    organization_unit_type_id = serializers.IntegerField(
        required=False,
        error_messages={
            "invalid": "Enter a valid organization unit type id!",
        }
    )
    parent_id = serializers.IntegerField(
        required=False,
        allow_null=True,
        error_messages={
            "invalid": "Enter a valid parent organization unit id!",
        }
    )
    is_active = serializers.BooleanField(required=False)

    class Meta:
        model = OrganizationUnit
        fields = [
            "name",
            "code",
            "organization_unit_type_id",
            "parent_id",
            "is_active"]
        
    def validate(self, data):
        organization_unit_type_id = data.get("organization_unit_type_id")
        parent_id = data.get("parent_id")

        if organization_unit_type_id:
            try:
                organization_unit_type = OrganizationUnitType.objects.get(id=organization_unit_type_id)
                data["organization_unit_type"] = organization_unit_type
            except OrganizationUnitType.DoesNotExist:
                raise serializers.ValidationError("Organization unit type does not exist!")
            
        if parent_id:
            try:
                parent = OrganizationUnit.objects.get(id=parent_id)
                data["parent"] = parent
            except OrganizationUnit.DoesNotExist:
                raise serializers.ValidationError("Parent organization unit does not exist!")
            
        return data
    
    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance