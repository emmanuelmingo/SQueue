import re
import uuid
from django.shortcuts import render, redirect
from .models import Customer
from django.contrib import messages
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

def index(request):
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        phone_number = request.POST['Contact']
        account_number = request.POST['Account_ID']

        
        if Customer.objects.filter(name=name).exists():
            messages.info(request, 'Username already exists')
            return redirect('register')
        elif Customer.objects.filter(email=email).exists():
            messages.info(request, 'Email already exists')
            return redirect('register')
        elif Customer.objects.filter(phone_number=phone_number).exists():
            messages.info(request, 'Phone Number already exists')
            return redirect('register')
        elif len(phone_number) != 9 or not phone_number.isdigit():
            messages.error(request, 'Please enter a valid phone number.')
            return redirect('register')
        else:
            try:
                validate_email(email)  
            except ValidationError:
                messages.error(request, 'Please enter a valid email address.')
                return redirect('register')
            
            queue_id = str(uuid.uuid4()).replace('-', '')[:5].upper()

            total_customers = Customer.objects.count()
            group_number = (total_customers // 2) + 1

            customer = Customer.objects.create(
                name=name,
                email=email,
                phone_number=phone_number,
                accountnumber=account_number,
                queue_id=queue_id,
                group_number=group_number
            )
            customer.save()
            messages.info(request, f'Thanks for Registering, Your queue ID is {queue_id}')
            return redirect('index') 
    else:
        return render(request, 'register.html')
    
def track(request):
    if request.method == 'POST':
        queue_id = request.POST['queue-id']
        
        if Customer.objects.filter(queue_id=queue_id).exists():
            
            customer = Customer.objects.get(queue_id=queue_id)
            group_number = customer.group_number
            groups_in_front = Customer.objects.filter(group_number__lt=group_number).count() // 2  
            estimated_time = groups_in_front * 10
            context = {
                'group_number': group_number,
                'groups_in_front': groups_in_front,
                'estimated_time':estimated_time
            }

            request.session['context'] = context

            return redirect('track')
        else:
            messages.error(request, "Invalid queue ID. Please try again.")
            return redirect('track')
    else:
        context = request.session.get('context', {})  # Retrieve context from session

        # Clear the session after using it (optional)
        if 'context' in request.session:
            del request.session['context']
        return render(request, 'track.html', context)