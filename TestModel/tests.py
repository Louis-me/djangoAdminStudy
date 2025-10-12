import json

import requests

# Base URL of your Django server
BASE_URL = 'http://localhost:8000/api/'
AUTH_URL = BASE_URL + "token/"

HEADER = {
    "Content-Type": "application/json"
}
def get_jwt_token():
    """获取JWT Token"""
    # 测试用户凭证
    USER_CREDENTIALS = {
        "username": "admin",  # 替换为你的测试用户名
        "password": "admin"  # 替换为测试密码
    }
    response = requests.post(AUTH_URL, json=USER_CREDENTIALS)
    if response.status_code == 200:
        print(response.json())
        HEADER["Authorization"] = "Bearer "+  response.json()["access"]
        return response.json()["access"]
    raise Exception(f"获取Token失败: {response.text}")

def get_books():
    url = f"{BASE_URL}books/"
    response = requests.get(url)
    if response.status_code == 200:
        print("Books retrieved successfully:")
        for book in response.json():
            print(f"ID: {book['id']}, Title: {book['title']}, Price: {book['price']}, Pub Date: {book['pub_date']}")
    else:
        print(f"Failed to retrieve books. Status code: {response.status_code}")

def add_book(title, price, pub_date, publish_id, author_ids):
    url = f"{BASE_URL}books/"
    data = {
        "title": title,
        "price": price,
        "pub_date": pub_date,
        "publish_id": publish_id,
        "author_ids": author_ids
    }
    response = requests.post(url, json=data)
    if response.status_code == 201:
        print("Book added successfully:")
        print(response.json())
    else:
        print(f"Failed to add book. Status code: {response.status_code}, Response: {response.text}")

def update_book(book_id, title, price, pub_date, publish_id, author_ids):
    url = f"{BASE_URL}books/{book_id}/"
    data = {
        "title": title,
        "price": price,
        "pub_date": pub_date,
        "publish_id": publish_id,
        "author_ids": author_ids
    }
    response = requests.put(url, json=data)
    if response.status_code == 200:
        print("Book updated successfully:")
        print(response.json())
    else:
        print(f"Failed to update book. Status code: {response.status_code}, Response: {response.text}")

def delete_book(book_id):
    url = f"{BASE_URL}books/{book_id}/"
    response = requests.delete(url)
    if response.status_code == 204:
        print("Book deleted successfully.")
    else:
        print(f"Failed to delete book. Status code: {response.status_code}, Response: {response.text}")

def get_publishes():
    get_jwt_token()
    params = {'page': 1, 'page_size': 2, "search": "北京2121"}
    url = f"{BASE_URL}publishes"
    response = requests.get(url, params=params, headers=HEADER)
    if response.status_code == 200:
        print("Publishers retrieved successfully:")
        for publish in response.json()["results"]:
            print(publish)
    else:
        print(f"Failed to retrieve publishers. Status code: {response.status_code}")

def add_publish(name, city, email):
    url = f"{BASE_URL}publishes/"
    data = {
        "name": name,
        "city": city,
        "email": email
    }
    response = requests.post(url, json=data)
    if response.status_code == 201:
        print("Publisher added successfully:")
        print(response.json())
    else:
        print(f"Failed to add publisher. Status code: {response.status_code}, Response: {response.text}")

def update_publish(publish_id, name, city, email):
    get_jwt_token()
    url = f"{BASE_URL}publishes/{publish_id}/"
    data = {
        "name": name,
        "city": city,
        "email": email
    }
    response = requests.put(url, json=data, headers=HEADER)
    if response.status_code == 200:
        print("Publisher updated successfully:")
        print(response.json())
    else:
        print(f"Failed to update publisher. Status code: {response.status_code}, Response: {response.text}")

def delete_publish(publish_id):
    url = f"{BASE_URL}publishes/{publish_id}/"
    response = requests.delete(url)
    if response.status_code == 204:
        print("Publisher deleted successfully.")
    else:
        print(f"Failed to delete publisher. Status code: {response.status_code}, Response: {response.text}")


def test_author_detail():

    AUTHOR_DETAILS_URL = f"{BASE_URL}authordetails/"
    # 1. 创建作者详情
    detail_data = {
        "gender": 0,
        "tel": "14800138000",
        "addr": "北京市朝阳区1",
        "birthday": "1990-05-15"
    }
    create_response = requests.post(
        AUTHOR_DETAILS_URL,
        headers=HEADER,
        json=detail_data
    )


    assert create_response.status_code == 201
    detail_id = create_response.json()["id"]
    print(f"创建作者详情成功，ID: {detail_id}")

    # # 2. 获取作者详情
    # get_response = requests.get(
    #     f"{AUTHOR_DETAILS_URL}{detail_id}/",
    #     headers=HEADER
    # )
    # assert get_response.status_code == 200
    # print("获取作者详情:")
    # print(json.dumps(get_response.json(), indent=2, ensure_ascii=False))
    #
    # # 3. 更新作者详情
    # update_data = {
    #     "addr": "北京市海淀区",
    #     "tel": "13900139000"
    # }
    # update_response = requests.patch(
    #     f"{AUTHOR_DETAILS_URL}{detail_id}/",
    #     headers=HEADER,
    #     json=update_data
    # )
    # assert update_response.status_code == 200
    # print("更新后的作者详情:")
    # print(json.dumps(update_response.json(), indent=2, ensure_ascii=False))
    #
    # return detail_id

def get_authors():
    params = {'page': 1, 'page_size': 2}
    url = f"{BASE_URL}authors"
    response = requests.get(url,params=params)
    if response.status_code == 200:
        print("Authors retrieved successfully:")
        print(response.json())
        for author in response.json():
            detail_id = author['au_detail']
            print(f"ID: {author['id']}, Name: {author['name']}, Age: {author['age']}, Detail ID: {detail_id}")
            # Optionally, fetch the detailed information of the author detail
            detail_response = requests.get(f"{BASE_URL}authordetails/{detail_id}/")
            if detail_response.status_code == 200:
                detail_data = detail_response.json()
                print(f"Gender: {detail_data['gender']}, Tel: {detail_data['tel']}, Addr: {detail_data['addr']}, Birthday: {detail_data['birthday']}")
            else:
                print(f"Failed to retrieve author detail. Status code: {detail_response.status_code}")
    else:
        print(f"Failed to retrieve authors. Status code: {response.status_code}")

def add_author(name, age,au_detail_id):
    # get_jwt_token()
    url = f"{BASE_URL}authors/"
    data = {
        "name": name,
        "age": age,
        "au_detail_id": au_detail_id
    }
    response = requests.post(url, json=data, headers=HEADER)
    if response.status_code == 201:
        print("Author added successfully:")
        print(response.json())
    else:
        print(f"Failed to add author. Status code: {response.status_code}, Response: {response.text}")

def update_author(author_id, name,age,au_detail_id):
    url = f"{BASE_URL}authors/{author_id}/"
    data = {
        "name": name,
        "age": age,
        "au_detail_id": au_detail_id
    }
    response = requests.put(url, json=data)
    if response.status_code == 200:
        print("Author updated successfully:")
        print(response.json())
    else:
        print(f"Failed to update author. Status code: {response.status_code}, Response: {response.text}")

def delete_author(author_id):
    url = f"{BASE_URL}authors/{author_id}/"
    response = requests.delete(url)
    if response.status_code == 204:
        print("Author deleted successfully.")
    else:
        print(f"Failed to delete author. Status code: {response.status_code}, Response: {response.text}")

if __name__ == "__main__":
    # get_jwt_token()
    # Get all publishes
    get_publishes()
    #
    # # Add a new publisher
    # add_publish(
    #     name="天津出版社222",
    #     city="天津222",
    #     email="123@qq.com"
    # )

    # # Update an existing publisher (assuming the publisher with ID 1 exists)
    # update_publish(
    #     publish_id=2,
    #     name="北京出版社212",
    #     city="北京2121",
    #     email="beijing@qq.com"
    # )
    #
    # # Delete a publisher (assuming the publisher with ID 1 exists)
    # delete_publish(publish_id=10)

    # Get all authors
    # get_authors()
    # test_author_detail()
    # Add a new author
    # add_author(
    #     name="张三2",
    #     age=30,
    #     au_detail_id=2
    # )

    # Update an existing author (assuming the author with ID 1 exists)
    # update_author(
    #     author_id=1,
    #     name="李四",
    #     age=33,
    #     au_detail_id=2
    # )

    # Delete an author (assuming the author with ID 1 exists)
    # delete_author(author_id=1)


# # Get all books
    # get_books()

    # Add a new book
    add_book(
        title="New Book54",
        price=29.99,
        pub_date="2023-10-01",
        publish_id=1,  # Ensure this ID exists in your database
        author_ids=[2,3]   # Ensure these IDs exist in your database
    )

    # Update an existing book (assuming the book with ID 1 exists)
    # update_book(
    #     book_id=1,
    #     title="Updated Book1111",
    #     price=39.99,
    #     pub_date="2023-10-02",
    #     publish_id=1,
    #     author_ids=[2]
    # )

    # Delete a book (assuming the book with ID 1 exists)
    # delete_book(book_id=1)




