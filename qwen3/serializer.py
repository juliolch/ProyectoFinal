from rest_framework import serializers
from .models import Qwen3Conversation

class Qwen3ConversationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Qwen3Conversation
        fields = '__all__'
        read_only_fields = ('created_at',)
    
    def create(self, validated_data):
        # Esto es lo que realmente guarda en la base de datos
        return Qwen3Conversation.objects.create(**validated_data)

class ChatRequestSerializer(serializers.Serializer):
    prompt = serializers.CharField(required=True)
    model = serializers.CharField(default='qwen3:0.6b')
    context = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        allow_null=True
    )
    stream = serializers.BooleanField(default=False)
