from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Message
from .serializers import MessageSerializer

@api_view(['GET', 'POST'])
def message_api(request):

    # GET → show data
    if request.method == 'GET':
        data = Message.objects.all()
        serializer = MessageSerializer(data, many=True)
        return Response(serializer.data)

    # POST → save data
    if request.method == 'POST':
        serializer = MessageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)