from django.urls import path
from .views import import_csv_view
from . import views

urlpatterns = [
    path('import/', import_csv_view, name='import_csv'),
    path("import/<int:account_id>/", views.import_csv_account, name="import_csv_account"),
]
