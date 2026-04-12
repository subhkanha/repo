from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import UserProfile
from werkzeug.security import generate_password_hash, check_password_hash
from django.views.decorators.csrf import csrf_exempt
import json


# --- AUTH ---
def register(request):
    if request.method == 'POST':
        hashed_pw = generate_password_hash(request.POST['password'])
        UserProfile.objects.create(
            username=request.POST['username'],
            email=request.POST['email'],
            password=hashed_pw,
            role=request.POST.get('role', 'student')
        )
        return redirect('login')
    return render(request, 'register.html')


def login_user(request):
    if request.method == 'POST':
        try:
            user = UserProfile.objects.get(username=request.POST['username'])
            if check_password_hash(user.password, request.POST['password']):
                request.session['user_id'] = user.id
                request.session['role'] = user.role
                return redirect('dashboard')
        except UserProfile.DoesNotExist:
            return render(request, 'login.html', {'error': 'Invalid Credentials'})
    return render(request, 'login.html')


def logout_user(request):
    request.session.flush()
    return redirect('login')


# --- DASHBOARD (CRUD / RBAC) ---
def dashboard(request):
    user_id = request.session.get('user_id')
    if not user_id: return redirect('login')

    current_user = UserProfile.objects.get(id=user_id)
    # Admin sees all users, Students see only their profile
    users = UserProfile.objects.all() if current_user.role == 'admin' else [current_user]

    return render(request, 'dashboard.html', {'users': users, 'user': current_user})


# --- REST API ENDPOINTS ---
@csrf_exempt
def api_user_list_create(request):
    if request.method == 'GET':
        users = list(UserProfile.objects.values('id', 'username', 'email', 'role'))
        return JsonResponse(users, safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        hashed_pw = generate_password_hash(data['password'])
        user = UserProfile.objects.create(
            username=data['username'],
            email=data['email'],
            password=hashed_pw,
            role=data.get('role', 'student')
        )
        return JsonResponse({"msg": "User Created", "id": user.id}, status=201)


@csrf_exempt
def api_user_detail(request, pk):
    user = get_object_or_404(UserProfile, pk=pk)
    if request.method == 'GET':
        return JsonResponse({'id': user.id, 'username': user.username, 'email': user.email, 'role': user.role})

    elif request.method == 'DELETE':
        user.delete()
        return JsonResponse({'msg': 'User Deleted'}, status=200)


def index(request):
    return render(request, 'index.html')


def api_user_list_create(request):
    if request.method == 'GET':
        # 2. Get data from database and turn it into a list
        users = list(UserProfile.objects.values('id', 'username', 'email', 'role'))

        # 3. Return the JSON response
        return JsonResponse(users, safe=False)