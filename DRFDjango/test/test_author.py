import requests
import json
import unittest


class TestAuthorViewSet(unittest.TestCase):
    BASE_URL = 'http://localhost:8000/api/authors/'
    LOGIN_URL = 'http://localhost:8000/api-token-auth/'
    token = None

    @classmethod
    def setUpClass(cls):
        # 获取认证token
        # auth_data = {'username': 'testuser', 'password': 'testpass123'}
        # response = requests.post(cls.LOGIN_URL, data=auth_data)
        # cls.token = response.json().get('token')
        cls.headers = {
            # 'Authorization': f'Token {cls.token}',
            'Content-Type': 'application/json'
        }
        pass

    def test_1_create_author(self):
        """测试创建作者"""
        data = {
            'name': 'Test Author',
            'bio': 'Test biography',
            'birth_date': '1980-01-01'
        }
        response = requests.post(
            self.BASE_URL,
            data=json.dumps(data),
            headers=self.headers
        )
        self.assertEqual(response.status_code, 201)
        self.author_id = response.json().get('id')

    def test_2_retrieve_author(self):
        """测试获取单个作者"""
        response = requests.get(
            f'{self.BASE_URL}{self.author_id}/',
            headers=self.headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json().get('name'), 'Test Author')

    def test_3_list_authors_pagination(self):
        """测试分页获取作者列表"""
        params = {'page': 1, 'size': 5}  # 假设使用StandardResultsSetPagination参数名
        response = requests.get(
            self.BASE_URL,
            params=params,
            headers=self.headers
        )
        self.assertEqual(response.status_code, 200)

        # 验证分页结构
        data = response.json()
        self.assertIn('count', data)
        self.assertIn('results', data)
        self.assertLessEqual(len(data['results']), 5)

    def test_4_update_author(self):
        """测试更新作者"""
        update_data = {
            'name': 'Updated Author',
            'bio': 'Updated biography'
        }
        response = requests.put(
            f'{self.BASE_URL}{self.author_id}/',
            data=json.dumps(update_data),
            headers=self.headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json().get('name'), 'Updated Author')

    def test_5_partial_update_author(self):
        """测试部分更新作者"""
        patch_data = {'bio': 'Partial update'}
        response = requests.patch(
            f'{self.BASE_URL}{self.author_id}/',
            data=json.dumps(patch_data),
            headers=self.headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json().get('bio'), 'Partial update')

    def test_6_delete_author(self):
        """测试删除作者"""
        response = requests.delete(
            f'{self.BASE_URL}{self.author_id}/',
            headers=self.headers
        )
        self.assertEqual(response.status_code, 204)

        # 验证已删除
        response = requests.get(
            f'{self.BASE_URL}{self.author_id}/',
            headers=self.headers
        )
        self.assertEqual(response.status_code, 404)


if __name__ == '__main__':
    unittest.main()
