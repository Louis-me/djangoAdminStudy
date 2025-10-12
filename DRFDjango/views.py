from rest_framework import viewsets, pagination
from rest_framework.response import Response

from .models import Book, Publish, Author, AuthorDetail
from .serializers import BookSerializer, PublishSerializer, AuthorSerializer, AuthorDetailSerializer
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


class StandardPagination(pagination.PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by('-id')
    serializer_class = BookSerializer
    pagination_class = StandardPagination

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=201, headers=headers)

    def perform_create(self, serializer):
        book = serializer.save()
        author_ids = self.request.data.get('author_ids', [])
        book.authors.set(author_ids)


class PublishViewSet(viewsets.ModelViewSet):
    queryset = Publish.objects.all().order_by('-id')
    serializer_class = PublishSerializer
    pagination_class = StandardPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    # 修正后的搜索字段配置
    search_fields = ['name', 'city']  # 可以搜索名称和城市

    # 修正后的过滤字段配置
    filterset_fields = {
        'name': ['exact', 'icontains'],  # 精确匹配或包含
        'city': ['exact'],
    }

    def get_queryset(self):
        queryset = super().get_queryset()
        # 可以在这里添加自定义的查询逻辑
        return queryset


class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all().order_by('-id')
    serializer_class = AuthorSerializer
    pagination_class = StandardPagination


class AuthorDetailViewSet(viewsets.ModelViewSet):
    queryset = AuthorDetail.objects.all().order_by('-id')
    serializer_class = AuthorDetailSerializer
    pagination_class = StandardPagination
