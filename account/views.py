from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.core.mail import send_mail  # 1. أضيفي هذا السطر في أعلى الملف

User = get_user_model()

def register_view(request):
    if request.method == 'POST':
        username_val = request.POST.get('username')
        password_val = request.POST.get('password1') or request.POST.get('password')
        
        if username_val and password_val:
            try:
                # 2. إنشاء المستخدم وحفظه في المتغير user
                user = User.objects.create_user(username=username_val, password=password_val)
                
                # 3. إرسال الإيميل فور نجاح التسجيل
                send_mail(
                    subject='New User Registration - Sada Platform',
                    message=f'Hello Engineer Ghadu, a new user has successfully registered: {user.username}',
                    from_email='eng.ghadwo.cs.it@gmail.com',
                    recipient_list=['eng.ghadwo.cs.it@gmail.com'],
                    fail_silently=False,
                )
                
                return redirect('podcast:login')
            except Exception:
                pass
                
    return render(request, 'podcast/register.html')