from inspect import ismethod
from lib2to3.fixes.fix_input import context

from django.shortcuts import render , redirect
from django.http import HttpResponse
from main.models import *

def home_view(request):
    return HttpResponse(
        """
        <h1>Welcome to the home page</h1>
        <p>This is the main landing page of the site</p>
        """
    )

def home_page(request):
    return render(request , 'index.html')

def fanlar_view(request):
    fan_qidiruvi = request.GET.get('fan_nomi' , '')
    yonalishnew = Yonalish.objects.all()
    asosiy_f_search = request.GET.get('asosiy')
    yonalish_f = request.GET.get('yonalish')


    if fan_qidiruvi:
        fanlar = Fan.objects.filter(nom__icontains = fan_qidiruvi)
    elif request.method == "POST":
        Fan.objects.create(
            nom = request.POST.get('nom'),
            asosiy = True if request.POST.get('asosiy') == 'on' else False,
            yonalish = Yonalish.objects.get(id = request.POST.get('yonalish'))
        )
        return redirect('/fanlar/')
    elif asosiy_f_search:
        if asosiy_f_search == 'asosiy_fan':
            fanlar = Fan.objects.filter(asosiy = True)
        elif asosiy_f_search == 'asosiy_b_fan':
            fanlar = Fan.objects.filter(asosiy = False)
        else:
            fanlar = Fan.objects.all()
    elif yonalish_f:
        yonalishid = Yonalish.objects.get(id = yonalish_f)
        fanlar = yonalishid.fan_set.all()
    else:
        fanlar = Fan.objects.all()

    context = {'fanlar' : fanlar ,
               'fan_qidiruvi' : fan_qidiruvi,
               'yonalishnew' : yonalishnew,
               'asosiy_f_search' : asosiy_f_search}

    return render(request , 'fanlar.html' , context)

def fanlar_delete_confirm_view(request , id):
    fan = Fan.objects.get(id = id)

    context = {'fan' : fan}

    return render(request , 'fanlar_delete_confirm.html' , context)

def fanlar_delete_view(request , id):
    fan = Fan.objects.get(id = id)
    fan.delete()

    return redirect('/fanlar/')

def yonalish_view(request):
    yonalishlar = Yonalish.objects.all()
    aktiv_f = request.GET.get('aktiv_filter')
    yonalish_search = request.GET.get('nom' , '')


    if request.method == "POST":
        Yonalish.objects.create(
            nom = request.POST.get('nom'),
            aktiv = request.POST.get('aktiv')
        )
        return redirect('/yonalishlar/')
    elif aktiv_f:
        yonalishlar = Yonalish.objects.filter(aktiv = aktiv_f)
    elif yonalish_search:
        yonalishlar = Yonalish.objects.filter(nom__icontains = yonalish_search)

    context = {'yonalishlar' : yonalishlar}

    return render(request , 'yonalishlar.html' , context)

def yonalish_delete_confirm_view(request , id):
    yonalish = Yonalish.objects.get(id = id)

    context = {'yonalish' : yonalish}

    return render(request , 'yonalish_delete_confirm.html' , context)

def yonalish_delete_view(request , id):
    yonalish = Yonalish.objects.get(id = id)

    yonalish.delete()

    return redirect('/yonalishlar/')

def ustozlar_view(request):
    ustoz_qidiruvi = request.GET.get('ustoz_ismi' , '')
    fanlar = Fan.objects.all()

    if ustoz_qidiruvi:
        ustozlar = Ustoz.objects.filter(ism__icontains = ustoz_qidiruvi)

    elif request.method == "POST":
        Ustoz.objects.create(
            ism = request.POST.get('ism'),
            yosh = request.POST.get('yosh'),
            jins = request.POST.get('jins'),
            daraja = request.POST.get('daraja'),
            fan = Fan.objects.get(id = request.POST.get('fan'))
        )
        return redirect('/ustozlar/')

    else:
        ustozlar = Ustoz.objects.all()

    context = {'ustozlar' : ustozlar ,
                'ustoz_qidiruvi' : ustoz_qidiruvi,
                'fanlar' : fanlar}

    return render(request , 'ustozlar.html' , context)

def ustoz_delete_view(request , id):
    ustoz = Ustoz.objects.get(id = id)

    ustoz.delete()

    return redirect('/ustozlar/')





























