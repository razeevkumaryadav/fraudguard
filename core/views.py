"""
Views for FraudGuard core application.

Handles:
- Dashboard display
- Simulation execution
- Results rendering
- Health check for monitoring
"""

from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.contrib import messages
import time

from .utils import init_system, run_simulation


@require_http_methods(["GET"])
def health_check(request):
    """
    Health check endpoint for Render and monitoring services.
    
    Returns:
        HTTP 200 response with "OK" status
    """
    return HttpResponse("OK", content_type="text/plain")


@require_http_methods(["GET"])
def dashboard(request):
    """
    Display the main dashboard with simulation form.
    
    Args:
        request: HTTP request object
    
    Returns:
        Rendered dashboard template
    """
    context = {
        'title': 'FraudGuard Dashboard',
        'default_transactions': 1000
    }
    return render(request, 'core/dashboard.html', context)


@require_http_methods(["POST"])
def simulate(request):
    """
    Execute fraud detection simulation and display results.
    
    Args:
        request: HTTP POST request with 'n_transactions' parameter
    
    Returns:
        Rendered results template with simulation data and charts
    """
    try:
        # Get number of transactions from form
        n_transactions = int(request.POST.get('n_transactions', 1000))
        
        # Validate input
        if n_transactions < 100:
            messages.error(request, 'Please enter at least 100 transactions.')
            return render(request, 'core/dashboard.html', {
                'title': 'FraudGuard Dashboard',
                'default_transactions': 1000
            })
        
        if n_transactions > 50000:
            messages.warning(request, 'Large simulations may take some time. Please wait...')
        
        # Record start time
        start_time = time.time()
        
        # Run simulation
        results = run_simulation(n_transactions=n_transactions)
        
        # Calculate execution time
        execution_time = round(time.time() - start_time, 2)
        
        # Prepare high-risk transactions for display
        high_risk_list = []
        if not results['high_risk'].empty:
            high_risk_df = results['high_risk'].head(20)  # Show top 20
            for _, row in high_risk_df.iterrows():
                high_risk_list.append({
                    'txn_id': row['txn_id'],
                    'account_id': row['account_id'],
                    'amount': f"${row['amount']:.2f}",
                    'is_cnp': 'Yes' if row['is_cnp'] == 1 else 'No',
                    'velocity': int(row['velocity']),
                    'location_diff': f"{row['location_diff']:.1f} km",
                    'risk_score': f"{row['risk_score']:.1f}",
                    'is_fraud': 'Fraud' if row['is_fraud'] == 1 else 'Legitimate'
                })
        
        # Calculate statistics
        total_transactions = results['total_transactions']
        flagged_count = results['flagged_count']
        flagged_percentage = (flagged_count / total_transactions * 100) if total_transactions > 0 else 0
        
        # Prepare context for template
        context = {
            'title': 'Simulation Results',
            'total_transactions': total_transactions,
            'flagged_count': flagged_count,
            'flagged_percentage': f"{flagged_percentage:.2f}",
            'execution_time': execution_time,
            'risk_histogram': results['risk_histogram'],
            'scatter_plot': results['scatter_plot'],
            'model_comparison': results['model_comparison'],
            'feature_importance': results['feature_importance'],
            'transaction_network': results['transaction_network'],
            'risk_by_feature': results['risk_by_feature'],
            'high_risk_transactions': high_risk_list,
            'has_high_risk': len(high_risk_list) > 0
        }
        
        return render(request, 'core/results.html', context)
        
    except ValueError as e:
        messages.error(request, f'Invalid input: {str(e)}')
        return render(request, 'core/dashboard.html', {
            'title': 'FraudGuard Dashboard',
            'default_transactions': 1000
        })
    
    except Exception as e:
        messages.error(request, f'Simulation error: {str(e)}')
        return render(request, 'core/dashboard.html', {
            'title': 'FraudGuard Dashboard',
            'default_transactions': 1000
        })
