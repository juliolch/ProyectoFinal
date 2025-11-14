from django.urls import path
from . import views

urlpatterns = [
    path('chat/', views.ChatbotView.as_view(), name='chatbot'),
    path('conversations/', views.ConversationHistoryView.as_view(), name='conversation-history'),
    path('conversations/<int:pk>/', views.ConversationDetailView.as_view(), name='conversation-detail'),
]