from rest_framework import serializers

from core.models import DocumentType

class DocumentTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentType
        fields = ["id", "name", "code", "description", "is_active"]

class CreateDocumentTypeSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255, required=True)
    description = serializers.CharField(required=False)

    def validate_name(self, value):
        if DocumentType.objects.filter(name=value).exists():
            raise serializers.ValidationError("A DocumentType with this name already exists!")
        return value

    def create(self, validated_data):
        return DocumentType.objects.create(**validated_data)
    
class UpdateDocumentTypeSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255, required=False)
    code = serializers.CharField(max_length=100, required=False)
    description = serializers.CharField(required=False)

    def validate_name(self, value):
        if DocumentType.objects.filter(name=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("A DocumentType with this name already exists!")
        return value
    
    def validate_code(self, value):
        if DocumentType.objects.filter(code=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("A DocumentType with this code already exists!")
        return value
    
    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance