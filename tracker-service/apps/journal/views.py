from rest_framework import generics
from .models import JournalEntry
from .serializers import JournalEntrySerializer


class JournalListCreateView(generics.ListCreateAPIView):
    serializer_class = JournalEntrySerializer

    def get_queryset(self):
        queryset = JournalEntry.objects.filter(user_id=self.request.user.id)
        app_id = self.request.query_params.get('application_id')
        if app_id:
            queryset = queryset.filter(application_id=app_id)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user_id=self.request.user.id)


class JournalDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = JournalEntrySerializer

    def get_queryset(self):
        return JournalEntry.objects.filter(user_id=self.request.user.id)
