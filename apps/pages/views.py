from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .departments import COMPANY_DEPARTMENTS
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import PartnerInquiry

from .forms import DokTrakRegistrationForm, UserProfileForm


def index(request):
    return render(request, 'pages/index.html', {'segment': 'dashboard'})
def landing(request):
    return render(request, 'pages/landing.html')
def select_company(request):
    return render(request, 'accounts/select_company.html', {
        'companies': list(COMPANY_DEPARTMENTS.keys()),
    })
@require_POST
def partner_inquiry(request):
    organization = request.POST.get("organization", "").strip()
    contact_name = request.POST.get("contact_name", "").strip()
    office_count = request.POST.get("office_count", "1-10").strip()
    contact_info = request.POST.get("contact_info", "").strip()

    if not (organization and contact_name and contact_info):
        return JsonResponse(
            {"ok": False, "message": "Please fill out all required fields."},
            status=400,
        )

    PartnerInquiry.objects.create(
        organization=organization,
        contact_name=contact_name,
        office_count=office_count,
        contact_info=contact_info,
    )
    return JsonResponse({
        "ok": True,
        "message": "Thanks! We received your inquiry and will reach out shortly.",
    })







@login_required(login_url='login')
def profile(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile details have been updated.')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)
    return render(request, 'pages/profile.html', {
        'segment': 'profile',
        'form': form,
    })


def register(request):
    if request.method == 'POST':
        form = DokTrakRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account is ready. Sign in to continue.')
            return redirect('login')
    else:
        form = DokTrakRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def create_file(request):
    return render(request, 'pages/create_file.html', {'segment': 'create_file'})

def check_status(request):
    return render(request, 'pages/check_status.html', {'segment': 'check_status'})

def scan_document(request):
    return render(request, 'pages/scan_document.html', {'segment': 'scan_document'})

def recent_files(request):
    return render(request, 'pages/Recent_files.html', {'segment': 'recent_files'})
