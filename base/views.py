from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Contact
from django.contrib import messages
# Create your views here.


def home(request): 
    # modal_show = False
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST.get('name'),
            phone=request.POST.get('phone'),
            mail=request.POST.get('mail'),
            mess=request.POST.get('mess')
        )
        messages.success(request, "Thank you! Your message has been received.")
        return redirect('home')
    return render(request, 'home.html')
    # return render(request,'home.html')
def about(request):
    return render(request,'about.html')
def skill(request):
    return render(request,'skill.html')
# def contact(request):
#     modal_show = False
#     if request.method == "POST":
#         contact=Contact()
#         name=request.POST.get('name')
#         phone=request.POST.get('phone')
#         mail=request.POST.get('mail')
#         mess=request.POST.get('mess')
#         contact.name=name
#         contact.phone=phone
#         contact.mail=mail
#         contact.mess=mess
#         contact.save()
#         modal_show = True  # flag to show modal
#     return render(request, 'home.html', {'modal_show': modal_show})
