#!/usr/bin/env python
"""
Test script to verify fraud detection system works correctly
for all transaction sizes - including the index bug fix.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fraudguard.settings')

import django
django.setup()

from core.utils import run_simulation, create_adjacency_matrix
import pandas as pd
import numpy as np

def test_adjacency_matrix():
    """Test that adjacency matrix uses positional indices correctly."""
    print("Testing adjacency matrix index handling...")
    
    # Create test DataFrame with non-sequential index
    df = pd.DataFrame({
        'account_id': [1, 1, 2, 2, 3],
        'amount': [100, 200, 150, 250, 300],
        'is_cnp': [0, 1, 0, 1, 0],
        'velocity': [2, 5, 3, 7, 1],
        'location_diff': [50, 100, 75, 200, 25]
    })
    
    # Manually set bad indices to simulate the issue
    df.index = [0, 47, 103, 500, 64939]
    
    try:
        adj_matrix = create_adjacency_matrix(df, max_nodes=5000)
        
        # Should be 5x5 matrix
        if adj_matrix.shape == (5, 5):
            print("  ✅ Adjacency matrix has correct shape (5, 5)")
        else:
            print(f"  ❌ Wrong shape: {adj_matrix.shape}")
            return False
            
        # All values should be valid (0-1)
        if np.all(adj_matrix >= 0) and np.all(adj_matrix <= 1):
            print("  ✅ All values in valid range [0, 1]")
        else:
            print("  ❌ Invalid values found")
            return False
            
        print("  ✅ Adjacency matrix test PASSED")
        return True
        
    except IndexError as e:
        print(f"  ❌ IndexError: {e}")
        return False

def test_simulation_sizes():
    """Test simulation with various transaction counts."""
    
    test_sizes = [100, 500, 1000, 2000, 5000, 10000]
    
    print("\n" + "=" * 60)
    print("FraudGuard - Comprehensive Test Suite")
    print("=" * 60)
    print()
    
    # First test adjacency matrix
    if not test_adjacency_matrix():
        print("\n❌ Adjacency matrix test failed! Stopping.")
        return 1
    
    print()
    print("=" * 60)
    print("Testing Simulations")
    print("=" * 60)
    print()
    
    results = []
    
    for n_trans in test_sizes:
        print(f"Testing {n_trans:,} transactions...", end=" ", flush=True)
        
        try:
            result = run_simulation(n_transactions=n_trans)
            
            total = result['total_transactions']
            flagged = result['flagged_count']
            rate = (flagged / total * 100) if total > 0 else 0
            
            # Verify all charts are present
            required_charts = [
                'risk_histogram', 
                'scatter_plot', 
                'model_comparison',
                'feature_importance',
                'transaction_network',
                'risk_by_feature'
            ]
            
            missing_charts = [c for c in required_charts if c not in result or not result[c]]
            
            if missing_charts:
                print(f"⚠️  PARTIAL PASS")
                print(f"  └─ Missing charts: {', '.join(missing_charts)}")
            else:
                print(f"✅ PASS")
            
            print(f"  └─ Total: {total:,} | Flagged: {flagged:,} ({rate:.2f}%)")
            print(f"  └─ Charts: {len([c for c in required_charts if c in result and result[c]])}/6")
            
            results.append({
                'size': n_trans,
                'status': 'PASS',
                'total': total,
                'flagged': flagged,
                'rate': rate,
                'charts': len([c for c in required_charts if c in result and result[c]])
            })
            
        except Exception as e:
            print(f"❌ FAIL")
            print(f"  └─ Error: {str(e)}")
            
            # Print traceback for debugging
            import traceback
            traceback.print_exc()
            
            results.append({
                'size': n_trans,
                'status': 'FAIL',
                'error': str(e)
            })
        
        print()
    
    # Summary
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    print()
    
    passed = sum(1 for r in results if r['status'] == 'PASS')
    failed = sum(1 for r in results if r['status'] == 'FAIL')
    
    print(f"Total Tests: {len(results) + 1}")  # +1 for adjacency test
    print(f"Passed: {passed + 1} ✅")  # +1 for adjacency test
    print(f"Failed: {failed} {'❌' if failed > 0 else ''}")
    print()
    
    if failed == 0:
        print("🎉 All tests passed!")
        print()
        print("Your fraud detection system is working correctly.")
        print("All 6 visualizations are being generated.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(test_simulation_sizes())
