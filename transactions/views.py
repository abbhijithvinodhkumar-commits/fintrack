from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from .forms import transactionform
from .models import transaction
from django.db.models import Sum
import requests
from django.contrib.auth import login,logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
@login_required
def home(request):
    form=transactionform()
    if request.method == 'POST':
        
        form = transactionform(request.POST)
        if form.is_valid():
            if form.is_valid():
                item = form.save(commit=False)
                item.user = request.user
                item.save()
           
        else:
            print(form.errors)
        
    transactions = transaction.objects.filter(user=request.user)
    balance = (
         (transaction.objects.filter(user=request.user, transaction='IN').aggregate(Sum('amount'))['amount__sum'] or 0)
        -
        (transaction.objects.filter(user=request.user, transaction='EX').aggregate(Sum('amount'))['amount__sum'] or 0)
    )  
    return render(request,'index.html',{'form':form,'transactions':transactions,'balance':balance})
@login_required
def expenses(request):
    expenses = transaction.objects.filter(user=request.user, transaction='EX')
    return render(request,'expenses.html',{'expenses':expenses})
@login_required
def income(request):
    income=transaction.objects.filter(user=request.user,transaction='IN')
    return render(request,'income.html',{'income':income})
@login_required
def delete(request,id):
    item=transaction.objects.get(user=request.user,id=id)
    item.delete()
    return redirect('home')
@login_required
def exchange(request):
        currency = request.GET.get("currency", "USD")  
        url = f"https://api.frankfurter.dev/v2/rate/INR/{currency}"
        response=requests.get(url,timeout=10)
        data=response.json()
        return JsonResponse(data)

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})
@require_POST
def user_logout(request):
    logout(request)
    return redirect("login")