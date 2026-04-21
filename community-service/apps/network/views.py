from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Q
from .models import Connection, OutreachLog
from .serializers import ConnectionSerializer, OutreachLogSerializer


class ConnectionListView(generics.ListCreateAPIView):
    serializer_class = ConnectionSerializer

    def get_queryset(self):
        user_id = self.request.user.id
        return Connection.objects.filter(
            Q(from_user_id=user_id) | Q(to_user_id=user_id)
        )

    def perform_create(self, serializer):
        serializer.save(from_user_id=self.request.user.id)


class ConnectionActionView(APIView):
    """Accept or decline a connection request."""

    def patch(self, request, pk):
        try:
            conn = Connection.objects.get(pk=pk, to_user_id=request.user.id)
        except Connection.DoesNotExist:
            return Response({'error': 'Not found'}, status=404)

        action = request.data.get('action')
        if action == 'accept':
            conn.status = 'accepted'
        elif action == 'decline':
            conn.status = 'declined'
        conn.save()
        return Response(ConnectionSerializer(conn).data)


class OutreachListView(generics.ListCreateAPIView):
    serializer_class = OutreachLogSerializer

    def get_queryset(self):
        return OutreachLog.objects.filter(user_id=self.request.user.id)

    def perform_create(self, serializer):
        serializer.save(user_id=self.request.user.id)


class OutreachDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = OutreachLogSerializer

    def get_queryset(self):
        return OutreachLog.objects.filter(user_id=self.request.user.id)


class NetworkVisualisationView(APIView):
    """Get connection graph data for visualisation."""

    def get(self, request):
        user_id = request.user.id
        connections = Connection.objects.filter(
            Q(from_user_id=user_id) | Q(to_user_id=user_id),
            status='accepted'
        )

        nodes = set()
        edges = []
        nodes.add(user_id)

        for conn in connections:
            other_id = conn.to_user_id if conn.from_user_id == user_id else conn.from_user_id
            nodes.add(other_id)
            edges.append({
                'source': conn.from_user_id,
                'target': conn.to_user_id,
                'strength': conn.strength_score,
            })

        return Response({
            'nodes': [{'id': n} for n in nodes],
            'edges': edges,
        })
