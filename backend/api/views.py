from django.http import JsonResponse, HttpResponse

from django.forms.models import model_to_dict
from rest_framework.decorators import api_view
from rest_framework.response import Response
import json
from .utils import save_output_in_file, json_dump

# from products.models import Product
# from products.serializers import ProductSerializer

@api_view(['GET', 'POST'])
def api_home(request, *args, **kwargs):
    """
    DRF API View
    """
    print(request.GET)
    print(request.POST)
    req_data = {}
    req_data["request.GET"] = dict(request.GET)
    req_data["request.headers"] = dict(request.headers)
    req_data["request.data"] = dict(request.data)
    req_data["request.method"] = request.method
    req_data["request.path"] = request.path
    req_data["request.query_params"] = request.query_params

    json_dump("../tmp/django_request.json", req_data)
    print(request.query_params)

    return JsonResponse({"response_from_view": "helloooo", **req_data})



# @api_view(['POST'])
# def api_home(request, *args, **kwargs):
#     """
#     DRF API View
#     """
#     serializer = ProductSerializer(data=request.data)
#     if serializer.is_valid(raise_exception=True):
#         # instance = serializer.save()
#         # instance = form.save()
#         print(serializer.data)
#         return Response(serializer.data)
#     return Response({"invalid": "not good data"}, status=400)