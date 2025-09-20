import logging

from django.contrib import auth
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.template import loader
# Create your views here.
from TestModel import models
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from datetime import  datetime
from TestModel.models import Book
logger = logging.getLogger(__name__)


def login(request):
    return render(request, "login.html")


def login_action(request):
    if request.method == 'POST':
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")
        #接受2个参数，用户名 密码，在用户名密码正确的情况下返回一个user对象。如果不正确，返回None
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)  # 登录
            request.session['user'] = username  # 将session信息记录到浏览器
            response = HttpResponseRedirect('/event_manage/')
            return response
        else:
            return render(request, "login.html", {'error': '用户名或者密码错误'})

@login_required
def logout_func(request):
    auth.logout(request)
    return HttpResponse("退出登录成功,<a href='/login'>重新登录</a>")

@login_required
def event_manage(request):
    return render(request, 'event_manage.html')

@login_required
def event_add(request):
    return render(request, 'add.html')


@login_required
def book_add(request):
    if request.method == 'POST':
        title = request.POST.get("title", "")
        price = request.POST.get("price", "")
        d_price = float(price)
        pub_date = datetime.now().strftime("%Y-%m-%d")
        book = models.Book(title=title, price=d_price, pub_date=pub_date)
        book.save()
        return redirect('/book/')

@login_required
def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return render(request, 'detail.html', {
        'book': book
    })
@login_required
def book_delete(request,book_id):
    if request.method == 'POST':
        book = get_object_or_404(Book, pk=book_id)
        book.delete()
        return redirect('book_list')


@login_required
def book_edit(request, book_id):
    if request.method == 'POST':
        title = request.POST.get("title", "")
        price = request.POST.get("price", "")
        d_price = float(price)
        pub_date = datetime.now().strftime("%Y-%m-%d")
        book = Book.objects.get(pk=book_id)
        book.price = d_price
        book.pub_date = pub_date
        book.title = title
        book.save()
        # 跳转到列表页面
        return redirect('book_list')
    else:
        # 处理GET请求，显示编辑表单
        book = get_object_or_404(Book, pk=book_id)
        return render(request, 'edit.html', {'book': book})

@login_required
def book_list(request):
    title = request.GET.get("title", "")

    if title:
        books = Book.objects.filter(
            title__contains=title
        ).order_by("-pub_date")
    else:
        books = Book.objects.order_by("-pub_date")

    # Set up pagination
    paginator = Paginator(books, 5)  # Show 5 books per page.
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    logger.debug(f"Page number: {page_number}, Page obj: {page_obj}")
    return render(request, 'index.html', {
        'latest_book_list': page_obj,
        'search_term': title
    })
    # return render(request, 'index.html', {
    #     'latest_book_list': books,
    #     'search_term': title
    # })


    #  给书籍的出版社属性publish传出版社对象
    # book = models.Book.object
    # book.save()
    # return HttpResponse(book)
# def book_edit(request,id):
#     #  给书籍的出版社属性publish传出版社对象
#     book = models.Book(title="菜鸟教程", price=200, pub_date="2010-10-10")
#     book.save()
#
#
# def book_del(request,id):
#     #  给书籍的出版社属性publish传出版社对象
#     book = models.Book(title="菜鸟教程", price=200, pub_date="2010-10-10")
#     book.save()