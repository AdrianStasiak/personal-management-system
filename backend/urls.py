from django.contrib import admin
from django.urls import path, include
from expenses import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('expenses.urls')),  # główne URL-e aplikacji
    path('import-csv/', views.import_csv_view, name='import_csv'),  # lista kont
    path('import-csv/<int:account_id>/upload/', views.import_csv_upload, name='import_csv_upload'),
    # upload CSV
]
