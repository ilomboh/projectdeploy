from rest_framework import generics
from .serializers import EventSerializer
from .models import Event
from rest_framework.permissions import AllowAny

class eventList(generics.ListAPIView):
    permission_classes = (AllowAny,)
    queryset = Event.objects.all()
    serializer_class = EventSerializer


class eventListCreate(generics.ListCreateAPIView):
    permission_classes = (AllowAny,)
    queryset = Event.objects.all()
    serializer_class = EventSerializer

# retrieve, update, or destroy a skill
class eventRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (AllowAny,)
    queryset = Event.objects.all()
    serializer_class = EventSerializer
