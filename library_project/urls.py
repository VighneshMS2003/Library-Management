"""
URL configuration for library_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from library import views
from django.conf import settings
from django.conf.urls.static import static
import os

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.browse_books, name='browse_books'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('buy/<int:book_id>/', views.buy_book, name='buy_book'),
    path('issue/<int:book_id>/', views.issue_book, name='issue_book'),
    path('return/<int:issue_id>/', views.return_book, name='return_book'),
    path('history/', views.view_history, name='history'),
    path('book/<int:book_id>/', views.book_detail_view, name='buy_book'),
    path('', views.book_detail_view, name='home'),
    path('books/<int:book_id>/payment/', views.payment_page, name='payment_page'),
    



    # Admin Panel and actions
    path('admin_panel/', views.admin_panel, name='admin_panel'),
    path('admin_panel/add_book/', views.add_book, name='add_book'),
    path('admin_panel/edit_book/<int:book_id>/', views.edit_book, name='edit_book'),
    path('admin_panel/delete_book/<int:book_id>/', views.delete_book, name='delete_book'),
    path('admin_panel/delete_user/<int:user_id>/', views.delete_user, name='delete_user'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=os.path.join(settings.BASE_DIR, 'static'))