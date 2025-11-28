from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def hello_world(request):
    """
    Simple API endpoint to test CORS and backend functionality
    """
    return Response({
        'message': 'Hello from Django!',
        'status': 'success',
        'cors_enabled': True
    })

@api_view(['GET', 'POST'])
def api_test(request):
    """
    Test endpoint for GET and POST requests
    """
    if request.method == 'GET':
        return Response({
            'method': 'GET',
            'message': 'GET request successful',
            'data': 'Sample data from backend'
        })
    elif request.method == 'POST':
        data = request.data
        return Response({
            'method': 'POST',
            'message': 'POST request successful',
            'received_data': data
        }, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def get_items(request):
    """
    Get list of sample items
    """
    items = [
        {'id': 1, 'name': 'Item 1', 'description': 'First sample item'},
        {'id': 2, 'name': 'Item 2', 'description': 'Second sample item'},
        {'id': 3, 'name': 'Item 3', 'description': 'Third sample item'},
    ]
    return Response({
        'items': items,
        'count': len(items)
    })
