import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Qwen3Conversation
from .serializer import Qwen3ConversationSerializer,ChatRequestSerializer
from rest_framework.permissions import IsAuthenticated

class ChatbotView(APIView):
    """
    Vista para manejar las peticiones del chatbot con qwen3
    """
    
    def post(self, request):
        # Validar los datos de entrada
        serializer = ChatRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {'error': 'Datos inválidos', 'details': serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Extraer datos validados
        prompt = serializer.validated_data['prompt']
        model = serializer.validated_data['model']
        context = serializer.validated_data.get('context')
        stream = serializer.validated_data.get('stream', False)
        
        # Preparar payload para qwen3
        qwen3_payload = {
            "model": model,
            "prompt": prompt,
            "stream": stream
        }
        
        # Agregar contexto si está disponible
        if context:
            qwen3_payload["context"] = context
        
        try:
            # Hacer petición a qwen3
            response = requests.post(
                'http://localhost:11434/api/generate',
                json=qwen3_payload,
                timeout=60  # 60 segundos de timeout
            )
            response.raise_for_status()
            qwen3_data = response.json()
            
        except requests.exceptions.ConnectionError:
            return Response(
                {'error': 'No se puede conectar con qwen3. Asegúrate de que esté ejecutándose en localhost:11434'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        except requests.exceptions.Timeout:
            return Response(
                {'error': 'Timeout al conectar con qwen3'},
                status=status.HTTP_504_GATEWAY_TIMEOUT
            )
        except requests.exceptions.RequestException as e:
            return Response(
                {'error': f'Error en la comunicación con qwen3: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
        # Guardar la conversación en la base de datos
        conversation = Qwen3Conversation(
            user=request.user if request.user.is_authenticated else None,
            prompt=prompt,
            response=qwen3_data.get('response', ''),
            model_used=model,
            context=qwen3_data.get('context'),
            total_duration=qwen3_data.get('total_duration'),
            prompt_eval_count=qwen3_data.get('prompt_eval_count'),
            eval_count=qwen3_data.get('eval_count'),
            prompt_eval_duration=qwen3_data.get('prompt_eval_duration'),
            eval_duration=qwen3_data.get('eval_duration'),
            load_duration=qwen3_data.get('load_duration'),
            done=qwen3_data.get('done', True),
            done_reason=qwen3_data.get('done_reason')
        )
        conversation.save()
        
        # Preparar respuesta para el cliente
        response_data = {
            'response': qwen3_data.get('response', ''),
            'context': qwen3_data.get('context'),
            'conversation_id': conversation.id,
            'metrics': {
                'total_duration_seconds': qwen3_data.get('total_duration', 0) / 1_000_000_000,
                'prompt_eval_count': qwen3_data.get('prompt_eval_count'),
                'eval_count': qwen3_data.get('eval_count'),
                'done_reason': qwen3_data.get('done_reason')
            }
        }
        
        return Response(response_data, status=status.HTTP_200_OK)

class ConversationHistoryView(APIView):
    """
    Vista para obtener el historial de conversaciones
    """
    
    def get(self, request):
        if request.user.is_authenticated:
            conversations = Qwen3Conversation.objects.filter(user=request.user)
        else:
            # Si no hay usuario, puedes manejarlo de otra forma o devolver error
            conversations = Qwen3Conversation.objects.all()[:50]  # Últimas 50 conversaciones
        
        serializer = Qwen3ConversationSerializer(conversations, many=True)
        return Response(serializer.data)

class ConversationDetailView(APIView):
    """
    Vista para obtener los detalles de una conversación específica
    """
    
    def get(self, request, conversation_id):
        try:
            if request.user.is_authenticated:
                conversation = Qwen3Conversation.objects.get(id=conversation_id, user=request.user)
            else:
                conversation = Qwen3Conversation.objects.get(id=conversation_id)
            
            serializer = Qwen3ConversationSerializer(conversation)
            return Response(serializer.data)
            
        except Qwen3Conversation.DoesNotExist:
            return Response(
                {'error': 'Conversación no encontrada'},
                status=status.HTTP_404_NOT_FOUND
            )