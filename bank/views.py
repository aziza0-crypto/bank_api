from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Check
from .serializers import CheckSerializer


@api_view(['GET', 'POST'])
def book_list(request):
    if request.method == 'GET':
        checks = Check.objects.all()
        serializer = CheckSerializer(checks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = CheckSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET', 'PUT', 'DELETE'])
def book_detail(request, pk):
    try:
        check = Check.objects.get(pk=pk)
    except Check.DoesNotExist:
        return Response(
            {'error': 'Запись не найдена'},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = CheckSerializer(check)
        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    elif request.method == 'PUT':
        serializer = CheckSerializer(
            check,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'DELETE':
        check.delete()
        return Response(
            status=status.HTTP_204_NO_CONTENT
        )