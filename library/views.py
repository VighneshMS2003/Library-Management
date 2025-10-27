from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Book, IssuedBook, Purchase


from django.db.models import Q

def browse_books(request):
    query = request.GET.get('q')  # Get the search term from the query string

    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | Q(author__icontains=query),
            quantity__gt=0
        )
    else:
        books = Book.objects.filter(quantity__gt=0)

    return render(request, 'browse_books.html', {'books': books})




  

# Login View
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, "All fields are required.")
            return redirect('login')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff or user.is_superuser:
                return redirect('admin_panel')
            else:
                return redirect('browse_books')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, 'login.html')

# Register View
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if not username or not password1 or not password2:
            messages.error(request, "All fields are required.")
        elif password1 != password2:
            messages.error(request, "Passwords do not match.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
        else:
            User.objects.create_user(username=username, password=password1)
            messages.success(request, "Registration successful.")
            return redirect('login')

    return render(request, 'register.html')

# Logout View
def logout_view(request):
    logout(request)
    return redirect('login')

# Purchase Book
@login_required
def buy_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    Purchase.objects.create(user=request.user, book=book)
    return redirect('browse_books')

# Issue Book
@login_required
def issue_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    IssuedBook.objects.create(user=request.user, book=book)
    return redirect('browse_books')

# Return Book
@login_required
def return_book(request, issue_id):
    issue = get_object_or_404(IssuedBook, pk=issue_id)
    issue.return_date = timezone.now()
    issue.save()
    return redirect('history')

# View History
@login_required
def view_history(request):
    issues = IssuedBook.objects.filter(user=request.user)
    purchases = Purchase.objects.filter(user=request.user)
    return render(request, 'history.html', {'issues': issues, 'purchases': purchases})

# Admin Panel View
@login_required
@staff_member_required
def admin_panel(request):
    books = Book.objects.all()
    users = User.objects.all()
    return render(request, 'admin_panel.html', {'books': books, 'users': users})

# Delete Book
@login_required
@staff_member_required
def delete_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    book.delete()
    return redirect('admin_panel')

# Delete User (except superuser)
@login_required
@staff_member_required
def delete_user(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if not user.is_superuser:
        user.delete()
    return redirect('admin_panel')

# Add Book (POST only)
@login_required
@staff_member_required
@require_POST
def add_book(request):
    title = request.POST.get('title')
    author = request.POST.get('author')
    price = request.POST.get('price')
    quantity = request.POST.get('quantity')
    description = request.POST.get('description')
    image = request.FILES.get('image')  # <-- Handle file upload

    if title and author and price and quantity:
        Book.objects.create(
            title=title,
            author=author,
            price=price,
            quantity=quantity,
            description=description,
            image=image
        )
        messages.success(request, "Book added successfully!")
    else:
        messages.error(request, "All fields are required.")

    return redirect('admin_panel')


# Edit Book
@login_required
@staff_member_required
def edit_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')

        if title and author and price and quantity:
            book.title = title
            book.author = author
            book.price = price
            book.quantity = quantity

            # Handle new image upload
            if 'image' in request.FILES:
                book.image = request.FILES['image']

            book.save()
            messages.success(request, "Book updated successfully!")
            return redirect('admin_panel')
        else:
            messages.error(request, "All fields are required.")

    return render(request, 'edit_book.html', {'book': book})

def book_detail_view(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    print(book)
    return render(request, 'book_detail.html', {'book': book})

@login_required
def payment_page(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')

        if payment_method:
            # Optionally save payment info or process payment here
            # For now, simulate a successful purchase
            Purchase.objects.create(user=request.user, book=book)
            messages.success(request, "Payment successful! Book purchased.")
            return redirect('browse_books')
        else:
            messages.error(request, "Please select a payment method.")

    return render(request, 'payment_page.html', {'book': book})

