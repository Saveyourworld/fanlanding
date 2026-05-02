import urllib.parse
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import OrderForm

def index(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()

            unit_price = 35000
            total_cost = order.quantity * unit_price
            
            message_text = (
                f"Hello, I want to confirm my order for the Portable Solar Fan.\n\n"
                f"*My Details:*\n"
                f"Name: {order.full_name}\n"
                f"Phone: {order.phone_number}\n"
                f"Address: {order.delivery_address}\n"
                f"State: {order.state}\n"
                f"Quantity: {order.quantity} unit(s)\n"
                f"*Total Cost:* ₦{total_cost:,}"
            )

            send_mail(
                subject=f"New Fan Order from {order.full_name} - ₦{total_cost:,}",
                message=message_text,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=['peterariole1@gmail.com'], 
                fail_silently=False,
            )

            whatsapp_number = "2349064543927" 
            encoded_message = urllib.parse.quote(message_text)
            whatsapp_url = f"https://wa.me/{whatsapp_number}?text={encoded_message}"
            
            return redirect(whatsapp_url)
    else:
        form = OrderForm()

    return render(request, 'landing_page/index.html', {'form': form})