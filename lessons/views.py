from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Lesson
from .serializers import LessonSerializer
from rest_framework import authentication


class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [authentication.BasicAuthentication]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
