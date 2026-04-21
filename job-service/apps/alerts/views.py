from rest_framework import generics
from .models import JobAlert
from .serializers import JobAlertSerializer


class JobAlertListCreateView(generics.ListCreateAPIView):
    serializer_class = JobAlertSerializer

    def get_queryset(self):
        return JobAlert.objects.filter(user_id=self.request.user.id)

    def perform_create(self, serializer):
        serializer.save(user_id=self.request.user.id)


class JobAlertDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = JobAlertSerializer

    def get_queryset(self):
        return JobAlert.objects.filter(user_id=self.request.user.id)
