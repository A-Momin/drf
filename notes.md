-   [DRF Documentaion](https://www.django-rest-framework.org/)

### This Project is inspired by the following project

-   [Build a Django REST API with the Django Rest Framework. Complete Tutorial](https://www.youtube.com/watch?v=c708Nf0cHrs&t=4585s)

-   [code](https://github.com/codingforentrepreneurs/Django-Rest-Framework-Tutorial)
-   Learn how to build REST APIs with Django &amp; the Django Rest Framework.

---

-   Admin_Username: `admin`
-   Admin_Password: `1111`

### Initialize the Project

-   `$ mkdir /Users/am/mydocs/Software_Development/Web_Development/django-courses/drf`
-   `$ cd /Users/am/mydocs/Software_Development/Web_Development/django-courses/drf`
-   `$ python -m venv .venv`
-   `$ source .venv/bin/activate`
-   `$ pip install -r requirements.txt`
-   `$ mkdir backend`
-   `$ cd backend`
-   `$ django-admin startproject core .`
-   `$ mkdir py_client`
-

---

-   <details><summary style="font-size:20px;color:Orange">Documentation of the Application</summary>

    -   [Django DRF Project | API Documentation with Swagger UI](https://www.youtube.com/watch?v=XBxssKYf5G0&list=PLOLrQ9Pn6cawinBJbH5d9IfloO9RRPMiq&index=26&t=38s)

    -   **Tools**:

        -   `$ pip install drf-spectacular`

    ```python
    # settings.py

    INSTALLED_APPS:[
        ...,
        drf_spectacular
    ]

    REST_FRAMEWORK = {
        "DEFAULT_SCHEMA_CLASS": 'drf_spectacular.openapi.AutoSchema'
    }

    SPECTACULAR_SETTINGS = {
        'TITLE': 'Django DRF'
    }
    ```

    -   `$ python manage.py spectacular --file schema.yml`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Experiment with HttpRequest object</summary>

    -   `$ python manage.py startapp api`
    -   `$ `

    -   Register the `api` app with `core` project.

        ```python
        # core/settings.py
        INSTALLED_APPS = [
            'django.contrib.admin',
            'django.contrib.auth',
            'django.contrib.contenttypes',
            'django.contrib.sessions',
            'django.contrib.messages',
            'django.contrib.staticfiles',
            'rest_framework',
            'api'
        ]
        ```

    -   Update root URLConf registering `api/` urls.

        ```python
        # core/urls.py
        from django.contrib import admin
        from django.urls import path, include

        urlpatterns = [
            path('admin/', admin.site.urls),
            path('api/', include('api.urls'))
        ]
        ```

    -   Create url-patterns of `api` app.

        ```python
        # api/urls.py
        from django.urls import path
        from . import views

        urlpatterns = [
            path('', views.api_home), # localhost:8000/api/
        ]
        ```

    -   Develope the `api_home` view

        ```python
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
        ```

    -   `$ touch ../py_client/basic.py`

        ```python
        # py_client/basic.py
        import requests

        endpoint = "http://localhost:8000/"

        # Normally 'HTTP Request' returns HTML and 'REST HTTP request' returns JSON object
        get_response = requests.get(
            endpoint,
            data={"form_data": "form_data_value", "price": 10},
            json={"title": "XYZ", "data1": "data1_val"},
            params={"my_param1": "my_param_value1", "my_param2": "my_param_value2"}
        )


        print(get_response.status_code)
        print(get_response.text) # print raw text response
        print(get_response.headers)

        # HTTP Request -> HTML
        ## HTML is not convertible into JSON object.
        # print(get_response.json()) # --> ERROR !!
        ```

    -   `$ python ../py_client/basic.py`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Injest Data with Django Rest Framework Views</summary>

    -   Start the `products` app

        -   `$ python manage.py startapp products`

    -   Register the `products` app with `core` project.

        ```python
        # core/settings.py
        INSTALLED_APPS = [
            ...
            'rest_framework',
            'api',
            'products'
        ]
        ```

    -   Create `Product` model for `products` app.

        ```python
        # products/models.py
        class Product(models.Model):
            title = models.CharField(max_length=120)
            content = models.TextField(blank=True, null=True)
            price = models.DecimalField(max_digits=15, decimal_places=2, default=99.99)

            @property
            def sale_price(self):
                return "%.2f" %(float(self.price) * 0.8)

            def get_discount(self):
                return "125"
        ```

    -   Implement `ProductSerializer` of the `products` app.

        ```python
        # products/serializers.py

        from rest_framework import serializers
        from rest_framework.reverse import reverse
        from .models import Product

        class ProductSerializer(serializers.ModelSerializer):
            my_discount = serializers.SerializerMethodField(read_only = True)
            class Meta:
                model = Product
                fields = [
                    'title',
                    'price',
                    'sale_price',
                    'my_discount'
                ]

            def get_my_discount(self, obj):
                if not hasattr(obj, "id") or not isinstance(obj, Product): return None
                return obj.get_discount()
        ```

        -   `NOTE`: Notice the method-name (`get_`attribute_name) formate relative to the atrribute (`my_discount`)

    -   Update `api_home` view of the `api` app.

        ```python
        # api/views.py
        from rest_framework.response import Response

        @api_view(['POST'])
        def api_home(request, *args, **kwargs):
            """
            DRF API View
            """
            serializer = ProductSerializer(data=request.data)
            if serializer.is_valid(raise_exception=True):

                ## 'serializer.save()' saves the item in DB.
                instance = serializer.save()
                print(serializer.data)
                return Response(serializer.data)

            return Response({"invalid": "not good data"}, status=400)
        ```

    -   Develope the python front end client

        ```python
        # py_client/basic.py
        endpoint = "http://localhost:8000/api/"
        get_response = requests.post(endpoint, json={"title": "underware", "price": 10})
        print(get_response.json())
        ```

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">DRF RetrieveAPIView, CreateAPIView, ListCreateAPIView, and ListAPIView</summary>

    -   Update the root URLConf to include `api/products/` url.

        ```python
        # core/urls.py
        from django.contrib import admin
        from django.urls import path, include

        urlpatterns = [
            path('admin/', admin.site.urls),
            path('api/', include('api.urls'))
            path('api/products/', include('products.urls'))
        ]
        ```

    -   Create URLConf file for the `products` app.

        ```python
        # products/urls.py
        from django.urls import path
        from . import views

        urlpatterns = [
            path('', views.product_list_create_view),
            path('<int:pk>/', views.product_detail_view)
        ]
        ```

    -   Develope the Classed Based Views of the `products` app.

        ```python
        # products/views.py
        from rest_framework import generics
        from .models import Product
        from .serializers import ProductSerializer

        class ProductListCreateAPIView(generics.ListCreateAPIView):

            """ Handles listing out all the products and creation of a product performing
            post method operation
            """
            queryset = Product.objects.all()
            serializer_class = ProductSerializer

            def perform_create(self, serializer):
                # serializer.save(user=self.request.user)
                title = serializer.validated_data.get('title')
                content = serializer.validated_data.get('content') or None
                if content is None:
                    content = title
                serializer.save(content=content)
                # send a Django signal

        product_list_create_view = ProductListCreateAPIView.as_view()

        class ProductDetailAPIView(generics.RetrieveAPIView):

            """ Handles the retrive (GET) operation """

            queryset = Product.objects.all()
            serializer_class = ProductSerializer
            # lookup_field = 'pk' ??

        product_detail_view = ProductDetailAPIView.as_view()


        class ProductListAPIView(generics.ListAPIView):
            '''
            Not gonna use this method because it's job is done by 'ProductListCreateAPIView'
            '''
            queryset = Product.objects.all()
            serializer_class = ProductSerializer

        product_list_view = ProductListAPIView.as_view()
        ```

    -   Create the Python Front-End clients.

        -   `py_client/detail.py`
        -   `py_client/create.py`
        -   `py_client/list.py`

    -   Test the API endpoints using the front-end clients

        -   `$ python py_client/detail.py`
        -   `$ python py_client/create.py`
        -   `$ python py_client/list.py`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Function based View equivalents of DRF RetrieveAPIView, CreateAPIView, ListCreateAPIView, and ListAPIView.</summary>

    -   Update the url-patterns for the function based equivalent of it's classed based views for `products` app.

        ```python
        # products/urls.py
        from django.urls import path
        from . import views

        urlpatterns = [
            path('', views.product_alt_view),
            path('<int:pk>/', views.product_alt_view)
        ]
        ```

    -   Develope the function based equivalent of it's classed based views for `products` app.

        ```python
        # products/views.py

        @api_view(['GET', 'POST'])
        def product_alt_view(request, pk=None, *args, **kwargs):
            method = request.method

            if method == "GET":
                if pk is not None:
                    # detail view
                    obj = get_object_or_404(Product, pk=pk)
                    data = ProductSerializer(obj, many=False).data
                    return Response(data)
                # list view
                queryset = Product.objects.all()
                data = ProductSerializer(queryset, many=True).data
                return Response(data)

            if method == "POST":
                # create an item
                serializer = ProductSerializer(data=request.data)
                if serializer.is_valid(raise_exception=True):
                    title = serializer.validated_data.get('title')
                    content = serializer.validated_data.get('content') or None
                    if content is None:
                        content = title
                    serializer.save(content=content)
                    return Response(serializer.data)
                return Response({"invalid": "not good data"}, status=400)
        ```

    -   Test the API endpoints using the front-end clients

        -   `$ python py_client/detail.py`
        -   `$ python py_client/create.py`
        -   `$ python py_client/list.py`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Implements UpdateAPIView and DestroyAPIView</summary>

    -   Create the url-patterns for updating and deleting product.

        ```python
        # products/urls.py
        from django.urls import path
        from . import views

        urlpatterns = [
            ...
            path('<int:pk>/update', views.product_update_view)
            path('<int:pk>/delete/', views.product_destroy_view)
        ]
        ```

    -   Develope the Classed Based Views for updating and deleting product.

        ```python
        # products/views.py
        ...

        class ProductUpdateAPIView(generics.UpdateAPIView):
            queryset = Product.objects.all()
            serializer_class = ProductSerializer
            lookup_field = 'pk'

            def perform_update(self, serializer):
                instance = serializer.save()
                if not instance.content:
                    instance.content = instance.title

        product_update_view = ProductUpdateAPIView.as_view()


        class ProductDestroyAPIView(generics.DestroyAPIView):
            queryset = Product.objects.all()
            serializer_class = ProductSerializer
            lookup_field = 'pk'

            def perform_destroy(self, instance):
                # instance
                super().perform_destroy(instance)

        product_destroy_view = ProductDestroyAPIView.as_view()
        ```

    -   Test the API endpoints using the front-end clients

        -   `$ python py_client/update.py`
        -   `$ python py_client/delete.py`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Mixins and a Generic API View</summary>

    -   Develope a alternative Mixin-Classed-Based Views for listing, creating and retrieving

        ```python
        # products/views.py
        ...

        class ProductMixinView(
            mixins.CreateModelMixin,
            mixins.ListModelMixin,
            mixins.RetrieveModelMixin,
            generics.GenericAPIView
            ):
            queryset = Product.objects.all()
            serializer_class = ProductSerializer
            lookup_field = 'pk'

            def get(self, request, *args, **kwargs): #HTTP -> get
                pk = kwargs.get("pk")
                if pk is not None:
                    return self.retrieve(request, *args, **kwargs)
                return self.list(request, *args, **kwargs)

            def post(self, request, *args, **kwargs):
                return self.create(request, *args, **kwargs)

            # def perform_create(self, serializer):
            #     # serializer.save(user=self.request.user)
            #     title = serializer.validated_data.get('title')
            #     content = serializer.validated_data.get('content') or None
            #     if content is None:
            #         content = "this is a single view doing cool stuff"
            #     serializer.save(content=content)


        product_mixin_view = ProductMixinView.as_view()
        ```

    -   Update the product app's URLConf for listing, creating and retrieving

        ```python
        # products/urls.py
        from django.urls import path
        from . import views

        urlpatterns = [
            path('', views.product_mixin_view),
            ...
            path('<int:pk>/', views.product_mixin_view)
        ]
        ```

    -   Test the API endpoints using the front-end clients

        -   `$ python py_client/detail.py`
        -   `$ python py_client/create.py`
        -   `$ python py_client/list.py`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">User & Group Permissions with DjangoModelPermissions</summary>

    -   `$ python manage.py startapp api`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Custom Permissions</summary>

    -   `$ python manage.py startapp api`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Token Authentication</summary>

    -   `$ python manage.py startapp api`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Default DRF Settings & Using Mixins for Permissions</summary>

    -   `$ python manage.py startapp api`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">ViewSets & Routers</summary>

    -   `$ python manage.py startapp api`

    ```python
    # products/viewsets.py
    from rest_framework import mixins, viewsets

    from .models import Product
    from .serializers import ProductSerializer

    class ProductViewSet(viewsets.ModelViewSet):
        '''
        get -> list -> Queryset
        get -> retrieve -> Product Instance Detail View
        post -> create -> New Instance
        put -> Update
        patch -> Partial UPdate
        delete -> destroy
        '''
        queryset = Product.objects.all()
        serializer_class = ProductSerializer
        lookup_field = 'pk' # default


    class ProductGenericViewSet(
            mixins.ListModelMixin,
            mixins.RetrieveModelMixin,
            viewsets.GenericViewSet):
        '''
        get -> list -> Queryset
        get -> retrieve -> Product Instance Detail View
        '''
        queryset = Product.objects.all()
        serializer_class = ProductSerializer
        lookup_field = 'pk' # default

    # product_list_view = ProductGenericViewSet.as_view({'get': 'list'})
    # product_detail_view = ProductGenericViewSet.as_view({'get': 'retrieve'})

    # products/serializers.py
    class ProductSerializer(serializers.ModelSerializer):
        my_discount = serializers.SerializerMethodField(read_only = True)
        class Meta:
            model = Product
            fields = [
                'pk',
                ...
            ]


    # core/routers.py
    from rest_framework.routers import DefaultRouter
    from products.viewsets import ProductGenericViewSet, ProductViewSet

    router = DefaultRouter()
    router.register('products', ProductViewSet, basename='products')
    urlpatterns = router.urls
    print(urlpatterns)

    # core/urls.py
    urlpatterns = [
        ...,
        path('api/v2/', include('core.routers'))

    ]
    ```

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">URLs, Reverse, & Serializers</summary>

    -   `$ python manage.py startapp api`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Title</summary>

    -   `$ python manage.py startapp api`

    </details>

---

-   <details><summary style="font-size:20px;color:Orange">Title</summary>

    -   `$ python manage.py startapp api`

    </details>

---
