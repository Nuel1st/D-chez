from django.shortcuts import render, redirect, get_object_or_404
from .models import Client
from .forms import ClientForm


from .models import Client, Measurement
from .forms import MeasurementForm


from .models import Order
from .forms import OrderForm


from django.utils.timezone import now
from .models import Order

def dashboard(request):
    today = now().date()

    total_orders = Order.objects.count()
    completed_orders = Order.objects.filter(status='completed').count()
    in_progress = Order.objects.exclude(status='completed').count()
    due_today = Order.objects.filter(deadline=today).count()

    recent_orders = Order.objects.order_by('-created_at')[:5]

    context = {
        'total_orders': total_orders,
        'completed_orders': completed_orders,
        'in_progress': in_progress,
        'due_today': due_today,
        'recent_orders': recent_orders
    }

    return render(request, 'studio/dashboard.html', context)


def client_list(request):
    clients = Client.objects.all()
    return render(request, 'studio/list.html', {'clients': clients})


def client_create(request):
    form = ClientForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('client_list')

    return render(request, 'studio/create.html', {'form': form})


def client_detail(request, id):
    client = get_object_or_404(Client, id=id)
    return render(request, 'studio/detail.html', {'client': client})


def orders_placeholder(request):
    return render(request, 'studio/placeholder.html')



def add_measurement(request, client_id):
    client = get_object_or_404(Client, id=client_id)

    measurement, created = Measurement.objects.get_or_create(client=client)

    form = MeasurementForm(request.POST or None, instance=measurement)

    if form.is_valid():
        form.save()
        return redirect('client_detail', id=client.id)

    return render(request, 'studio/measurement_form.html', {
        'form': form,
        'client': client
    })


def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'studio/list.html', {'orders': orders})


def create_order(request):
    form = OrderForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect('order_list')

    return render(request, 'studio/create.html', {'form': form})


def order_detail(request, id):
    order = get_object_or_404(Order, id=id)
    return render(request, 'studio/detail.html', {'order': order})


def update_order_status(request, id):
    order = get_object_or_404(Order, id=id)

    if request.method == "POST":
        new_status = request.POST.get('status')
        order.status = new_status
        order.save()

    return redirect('order_detail', id=order.id)