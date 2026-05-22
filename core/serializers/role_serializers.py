from rest_framework import serializers

from core.models import Role

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ["id", "name", "code", "description", "is_active"]

class CreateRoleSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255, required=True)
    description = serializers.TextField(required=False)

    def validate_name(self, value):
        if Role.objects.filter(name=value).exists():
            raise serializers.ValidationError("A role with this name already exists!")
        return value

    def create(self, validated_data):
        return Role.objects.create(**validated_data)
    
class UpdateRoleSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255, required=False)
    code = serializers.CharField(max_length=100, required=False)
    description = serializers.TextField(required=False)

    def validate_name(self, value):
        if Role.objects.filter(name=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("A role with this name already exists!")
        return value
    
    def validate_code(self, value):
        if Role.objects.filter(code=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("A role with this code already exists!")
        return value
    
    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance