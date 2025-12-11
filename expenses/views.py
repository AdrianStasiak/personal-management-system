from django.shortcuts import render, get_object_or_404, redirect
from .models import Account, Transaction, Category
from .forms import CSVUploadForm
from .utils import parse_city_credit_account_csv #dodamy poźńiej!



def import_csv_view(request):
    accounts = Account.objects.all()  # pobieramy wszystkie konta
    return render(request, 'expenses/import_csv.html', {'accounts': accounts})

def import_csv_account(request, account_id):
    account = get_object_or_404(Account, id=account_id)

    if request.method == "POST":
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            csv_file = request.FILES['csv_file']

            # Później dodamy parse_mbank_csv
            parsed_data = parse_city_credit_account_csv(csv_file)

            request.session['parsed_data'] = parsed_data
            request.session['account_id'] = account.id

            return redirect("import_csv_preview")

    else:
        form = CSVUploadForm()

    return render(request, "import_csv_account.html", {
        "account": account,
        "form": form,
    })

def import_csv_upload(request, account_id):
    account = get_object_or_404(Account, id=account_id)

    if request.method == "POST":
        print("POST request otrzymany!")  # <- test, czy POST w ogóle działa
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.cleaned_data['csv_file']
            print(f"Plik wgrany: {uploaded_file.name}")
    else:
        form = CSVUploadForm()

    return render(request, "import/upload_csv.html", {"account": account, "form": form})

