from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count, Q
from .models import MaintenanceRequest
from assets.models import Asset
from .forms import MaintenanceRequestForm

def maintenance_list(request):
    requests = MaintenanceRequest.objects.all()

    status_query = request.GET.get('status')
    priority_query = request.GET.get('priority')
    asset_type_query = request.GET.get('asset_type')

    if status_query:
        requests = requests.filter(status=status_query)
    if priority_query:
        requests = requests.filter(priority=priority_query)
    if asset_type_query:
        requests = requests.filter(asset__asset_type=asset_type_query)

    non_op_assets = Asset.objects.filter(operational_status=False)
    assets_with_counts = Asset.objects.annotate(num_requests=Count('maintenancerequest'))
    high_priority_open = MaintenanceRequest.objects.filter(priority='High').exclude(status='Resolved')
    status_summary = MaintenanceRequest.objects.values('status').annotate(total=Count('id'))

    context = {
        'requests': requests,
        'non_op_assets': non_op_assets,
        'assets_with_counts': assets_with_counts,
        'high_priority_open': high_priority_open,
        'status_summary': status_summary,
    }
    return render(request, 'maintenance/list.html', context)

def create_request(request):
    if request.method == 'POST':
        form = MaintenanceRequestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('maintenance_list')
    else:
        form = MaintenanceRequestForm()
    return render(request, 'maintenance/create.html', {'form': form})

def update_request(request, pk):
    req = get_object_or_404(MaintenanceRequest, pk=pk)
    
    if req.status == 'Resolved':
        return redirect('maintenance_list')
        
    if request.method == 'POST':
        form = MaintenanceRequestForm(request.POST, instance=req)
        if form.is_valid():
            form.save()
            return redirect('maintenance_list')
    else:
        form = MaintenanceRequestForm(instance=req)
        
    return render(request, 'maintenance/update.html', {'form': form, 'req': req})

def delete_request(request, pk):
    req = get_object_or_404(MaintenanceRequest, pk=pk)
    if req.status == 'Pending':
        req.delete()
    return redirect('maintenance_list')