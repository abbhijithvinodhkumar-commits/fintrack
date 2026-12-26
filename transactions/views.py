from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from .forms import transactionform
from .models import transaction
from django.db.models import Sum
import requests

def home(request):
    form=transactionform()
    if request.method == 'POST':
        
        form = transactionform(request.POST)
        if form.is_valid():
            form.save()
           
        else:
            print(form.errors)
        
    transactions=transaction.objects.all()
    balance = (transaction.objects.filter(transaction='IN').aggregate(Sum('amount'))['amount__sum'] or 0) - (transaction.objects.filter(transaction='EX').aggregate(Sum('amount'))['amount__sum'] or 0)            
    
    return render(request,'index.html',{'form':form,'transactions':transactions,'balance':balance})
def expenses(request):
    expenses=transaction.objects.filter(transaction='EX')
    return render(request,'expenses.html',{'expenses':expenses})
def income(request):
    income=transaction.objects.filter(transaction='IN')
    return render(request,'income.html',{'income':income})
def delete(request,id):
    item=transaction.objects.get(id=id)
    item.delete()
    return redirect('home')
def exchange(request):
        currency = request.GET.get("currency", "USD")  
        url = f"https://api.frankfurter.dev/v2/rate/INR/{currency}"
        response=requests.get(url,timeout=10)
        data=response.json()
        return JsonResponse(data)