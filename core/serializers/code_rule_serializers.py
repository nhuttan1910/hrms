from rest_framework import serializers

from core.models import CodeRule, ContentType

from core.serializers.content_type_serializers import ContentTypeSerializer

class CodeRuleSerializer(serializers.ModelSerializer):
    content_type = ContentTypeSerializer(read_only=True)

    class Meta:
        model = CodeRule
        fields = ["id", "content_type", "prefix", "suffix", "padding_length", "padding_char", "current_number", "start_number", "step", "current_period", "is_active"]

class CreateCodeRuleSerializer(serializers.Serializer):
    content_type = serializers.IntegerField(
        required=True,
        error_messages={
            "required": "Please select content type!",
            "invalid": "Enter a valid content type id!",
        }
    )
    prefix = serializers.CharField(required=False, allow_blank=True)
    padding_length = serializers.IntegerField(required=False)
    padding_char = serializers.CharField(max_length=1, required=False)
    current_number = serializers.IntegerField(required=False)
    start_number = serializers.IntegerField(required=False)
    step = serializers.IntegerField(required=False)

    def validate_prefix(self, value):
        if CodeRule.objects.filter(prefix=value).exists():
            raise serializers.ValidationError("A code with this prefix already exists!")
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
        return CodeRule.objects.create(**validated_data)
    
class UpdateCodeRuleSerializer(serializers.Serializer):
    prefix = serializers.CharField(required=False, allow_blank=True)
    padding_length = serializers.IntegerField(required=False)
    padding_char = serializers.CharField(max_length=1, required=False)
    current_number = serializers.IntegerField(required=False)
    start_number = serializers.IntegerField(required=False)
    step = serializers.IntegerField(required=False)

    def validate_prefix(self, value):
        if CodeRule.objects.filter(prefix=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("A code with this prefix already exists!")
        return value
    
    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance