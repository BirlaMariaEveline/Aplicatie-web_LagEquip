from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.mail import send_mail
from .models import Equipment, Reservation, Profile
from .forms import StudentRegisterForm


def home(request):
    return render(request, 'equipment/home.html')


def catalog(request):
    cautare = request.GET.get('cautare')
    categorie = request.GET.get('categorie')

    echipamente = Equipment.objects.all()

    if cautare:
        echipamente = echipamente.filter(nume__icontains=cautare)

    if categorie:
        echipamente = echipamente.filter(categorie__icontains=categorie)

    return render(request, 'equipment/catalog.html', {
        'echipamente': echipamente,
        'cautare': cautare,
        'categorie': categorie
    })


@login_required
def rezerva(request, echipament_id):
    echipament = get_object_or_404(Equipment, id=echipament_id)
    mesaj_eroare = None

    if request.method == 'POST':
        student_nume = request.POST.get('student_nume')
        student_email = request.POST.get('student_email')
        data_preluare = request.POST.get('data_preluare')
        data_returnare = request.POST.get('data_returnare')
        cantitate_rezervata = int(request.POST.get('cantitate_rezervata'))

        if cantitate_rezervata <= 0:
            mesaj_eroare = "Cantitatea trebuie să fie cel puțin 1."
        elif cantitate_rezervata > echipament.cantitate:
            mesaj_eroare = "Nu există suficient stoc disponibil."
        else:
            Reservation.objects.create(
                student_nume=student_nume,
                student_email=student_email,
                echipament=echipament,
                cantitate_rezervata=cantitate_rezervata,
                data_preluare=data_preluare,
                data_returnare=data_returnare
            )

            echipament.cantitate = echipament.cantitate - cantitate_rezervata
            echipament.save()

            return redirect('rezervari')

    return render(request, 'equipment/rezerva.html', {
        'echipament': echipament,
        'mesaj_eroare': mesaj_eroare
    })


@login_required
def rezervari(request):
    rezervari = Reservation.objects.all()
    return render(request, 'equipment/rezervari.html', {
        'rezervari': rezervari
    })


def register_view(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.email = form.cleaned_data.get('email')
            user.first_name = form.cleaned_data.get('first_name')
            user.last_name = form.cleaned_data.get('last_name')
            user.save()

            Profile.objects.create(
                user=user,
                grupa=form.cleaned_data.get('grupa'),
                email_confirmat=False
            )

            link_confirmare = request.build_absolute_uri(f'/confirm-email/{user.id}/')

            send_mail(
                'Confirmare cont LabEquip',
                f'Bună! Pentru confirmarea contului LabEquip accesează linkul: {link_confirmare}',
                'noreply@labequip.ro',
                [user.email],
                fail_silently=False,
            )

            return render(request, 'equipment/email_trimis.html', {
                'email': user.email
            })
    else:
        form = StudentRegisterForm()

    return render(request, 'equipment/register.html', {
        'form': form
    })


def confirm_email(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.is_active = True
    user.save()

    profile = Profile.objects.get(user=user)
    profile.email_confirmat = True
    profile.save()

    login(request, user)
    return redirect('home')


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'equipment/login.html', {
        'form': form
    })


def logout_view(request):
    logout(request)
    return redirect('home')


def regulament(request):
    return render(request, 'equipment/regulament.html')