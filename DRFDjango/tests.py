from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Book, Publish, Author, AuthorDetail


class BaseTestCase(APITestCase):
    def setUp(self):
        # 创建测试数据
        self.publish = Publish.objects.create(
            name="测试出版社",
            city="北京",
            email="test@example.com"
        )

        self.author_detail = AuthorDetail.objects.create(
            gender=1,
            tel="12345678901",
            addr="测试地址",
            birthday="1990-01-01"
        )

        self.author = Author.objects.create(
            name="测试作者",
            age=30,
            au_detail=self.author_detail
        )

        self.book = Book.objects.create(
            title="测试书籍",
            price=99.99,
            pub_date="2023-01-01",
            publish=self.publish
        )
        self.book.authors.add(self.author)

    def reverse(self, name, args=None, kwargs=None):
        # 自定义reverse方法，自动添加api前缀
        url = reverse(f'api:{name}', args=args, kwargs=kwargs)
        return url


class PublishTests(BaseTestCase):
    def test_create_publish(self):
        url = self.reverse('publish-list')
        print(url)
        data = {
            "name": "新出版社",
            "city": "上海",
            "email": "new@example.com"
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Publish.objects.count(), 2)
        self.assertEqual(Publish.objects.get(id=2).name, '新出版社')

#     def test_get_publishes(self):
#         url = self.reverse('publish-list')
#         response = self.client.get(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(len(response.data['results']), 1)
#         self.assertEqual(response.data['results'][0]['name'], '测试出版社')
#
#     def test_get_single_publish(self):
#         url = self.reverse('publish-detail', args=[self.publish.id])
#         response = self.client.get(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(response.data['name'], '测试出版社')
#
#     def test_update_publish(self):
#         url = self.reverse('publish-detail', args=[self.publish.id])
#         data = {
#             "name": "更新出版社",
#             "city": "广州",
#             "email": "updated@example.com"
#         }
#         response = self.client.put(url, data, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(Publish.objects.get(id=self.publish.id).name, '更新出版社')
#
#     def test_delete_publish(self):
#         url = self.reverse('publish-detail', args=[self.publish.id])
#         response = self.client.delete(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
#         self.assertEqual(Publish.objects.count(), 0)
#
#
# class AuthorTests(BaseTestCase):
#     def test_create_author(self):
#         detail_url = self.reverse('authordetail-list')
#         detail_data = {
#             "gender": 0,
#             "tel": "12345678902",
#             "addr": "新地址",
#             "birthday": "1995-01-01"
#         }
#         detail_response = self.client.post(detail_url, detail_data, format='json')
#         detail_id = detail_response.data['id']
#
#         url = self.reverse('author-list')
#         data = {
#             "name": "新作者",
#             "age": 25,
#             "au_detail": detail_id
#         }
#         response = self.client.post(url, data, format='json')
#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         self.assertEqual(Author.objects.count(), 2)
#         self.assertEqual(Author.objects.get(id=2).name, '新作者')
#
#     def test_get_authors(self):
#         url = self.reverse('author-list')
#         response = self.client.get(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(len(response.data['results']), 1)
#         self.assertEqual(response.data['results'][0]['name'], '测试作者')
#
#     def test_get_single_author(self):
#         url = self.reverse('author-detail', args=[self.author.id])
#         response = self.client.get(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(response.data['name'], '测试作者')
#
#     def test_update_author(self):
#         url = self.reverse('author-detail', args=[self.author.id])
#         data = {
#             "name": "更新作者",
#             "age": 35,
#             "au_detail": self.author_detail.id
#         }
#         response = self.client.put(url, data, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(Author.objects.get(id=self.author.id).name, '更新作者')
#
#     def test_delete_author(self):
#         url = self.reverse('author-detail', args=[self.author.id])
#         response = self.client.delete(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
#         self.assertEqual(Author.objects.count(), 0)
#
#
# class BookTests(BaseTestCase):
#     def test_create_book(self):
#         url = self.reverse('book-list')
#         data = {
#             "title": "新书籍",
#             "price": "88.88",
#             "pub_date": "2023-02-01",
#             "publish_id": self.publish.id,
#             "author_ids": [self.author.id]
#         }
#         response = self.client.post(url, data, format='json')
#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         self.assertEqual(Book.objects.count(), 2)
#         self.assertEqual(Book.objects.get(id=2).title, '新书籍')
#         self.assertEqual(Book.objects.get(id=2).authors.count(), 1)
#
#     def test_get_books(self):
#         url = self.reverse('book-list')
#         response = self.client.get(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(len(response.data['results']), 1)
#         self.assertEqual(response.data['results'][0]['title'], '测试书籍')
#
#     def test_get_single_book(self):
#         url = self.reverse('book-detail', args=[self.book.id])
#         response = self.client.get(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(response.data['title'], '测试书籍')
#         self.assertEqual(response.data['authors'][0]['name'], '测试作者')
#
#     def test_update_book(self):
#         url = self.reverse('book-detail', args=[self.book.id])
#         data = {
#             "title": "更新书籍",
#             "price": "109.99",
#             "pub_date": "2023-03-01",
#             "publish_id": self.publish.id,
#             "author_ids": [self.author.id]
#         }
#         response = self.client.put(url, data, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(Book.objects.get(id=self.book.id).title, '更新书籍')
#
#     def test_delete_book(self):
#         url = self.reverse('book-detail', args=[self.book.id])
#         response = self.client.delete(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
#         self.assertEqual(Book.objects.count(), 0)
#
#
# class PaginationTests(BaseTestCase):
#     def setUp(self):
#         super().setUp()
#         # 创建更多测试数据用于分页测试
#         for i in range(15):
#             Book.objects.create(
#                 title=f"测试书籍{i}",
#                 price=50 + i,
#                 pub_date="2023-01-01",
#                 publish=self.publish
#             )
#
#     def test_book_pagination(self):
#         url = self.reverse('book-list')
#         response = self.client.get(url, format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(len(response.data['results']), 10)  # 默认每页10条
#
#         # 测试第二页
#         response = self.client.get(url + '?page=2', format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(len(response.data['results']), 6)  # 总共16条数据，第二页6条
#
#         # 测试自定义每页数量
#         response = self.client.get(url + '?page_size=5', format='json')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(len(response.data['results']), 5)