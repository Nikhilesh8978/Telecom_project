from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Customer
from .forms import CustomerForm
import xml.etree.ElementTree as ET

# Home Page: List all customers
def home(request):
    customers = Customer.objects.all()
    return render(request, 'customer_app/home.html', {'customers': customers})

# Add a new customer
def add_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer added successfully!")
            return redirect('home')
    else:
        form = CustomerForm()
    return render(request, 'customer_app/add_customer.html', {'form': form})

# Upload customers via raw XML input
def upload_xml(request):
    if request.method == 'POST':
        xml_code = request.POST.get('xml_code')  # Get XML from textarea input

        try:
            root = ET.fromstring(xml_code)
            for cust in root.findall('customer'):
                acc_id = cust.find('account_id').text
                name = cust.find('name').text
                phone = cust.find('phone_number').text
                plan = cust.find('plan').text
                email = cust.find('email').text if cust.find('email') is not None else ''

                # Remove existing customer with same account ID to prevent duplicates
                Customer.objects.filter(account_id=acc_id).delete()

                # Create new customer
                Customer.objects.create(
                    account_id=acc_id,
                    name=name,
                    phone_number=phone,
                    plan=plan,
                    email=email
                )

            messages.success(request, "Customers uploaded successfully!")
            return redirect('home')

        except ET.ParseError as e:
            messages.error(request, f"Invalid XML format: {e}")

    return render(request, 'customer_app/upload_xml.html')

# Update an existing customer
def update_customer(request, account_id):
    customer = get_object_or_404(Customer, account_id=account_id)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer updated successfully!")
            return redirect('home')
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'customer_app/update_customer.html', {'form': form})

# Delete a customer
def delete_customer(request, account_id):
    customer = get_object_or_404(Customer, account_id=account_id)
    customer.delete()
    messages.success(request, "Customer deleted successfully!")
    return redirect('home')
