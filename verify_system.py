#!/usr/bin/env python3
"""
FraudGuard - Complete System Verification Script
Tests all components to ensure the system is fully functional.
"""

import sys
import os

print("="*70)
print(" FraudGuard - System Verification")
print("="*70)
print()

# Test 1: Python Version
print("1. Checking Python version...")
if sys.version_info < (3, 11):
    print(f"   ⚠️  Python {sys.version_info.major}.{sys.version_info.minor} - Recommended 3.11+")
else:
    print(f"   ✅ Python {sys.version_info.major}.{sys.version_info.minor}")
print()

# Test 2: File Structure
print("2. Checking file structure...")
required_files = [
    'manage.py',
    'requirements.txt',
    'Dockerfile',
    'docker-compose.yml',
    'fraudguard/settings.py',
    'fraudguard/urls.py',
    'fraudguard/wsgi.py',
    'core/utils.py',
    'core/views.py',
    'core/urls.py',
    'core/templates/core/base.html',
    'core/templates/core/dashboard.html',
    'core/templates/core/results.html',
]

all_exist = True
for file in required_files:
    if os.path.exists(file):
        print(f"   ✅ {file}")
    else:
        print(f"   ❌ {file} - MISSING!")
        all_exist = False

if not all_exist:
    print("\n   ⚠️  Some files are missing!")
    sys.exit(1)
print()

# Test 3: Python Syntax
print("3. Checking Python syntax...")
syntax_files = [
    'core/utils.py',
    'core/views.py',
    'core/urls.py',
    'fraudguard/settings.py',
    'fraudguard/urls.py',
    'fraudguard/wsgi.py',
]

import py_compile
syntax_ok = True
for file in syntax_files:
    try:
        py_compile.compile(file, doraise=True)
        print(f"   ✅ {file}")
    except py_compile.PyCompileError as e:
        print(f"   ❌ {file} - SYNTAX ERROR!")
        print(f"      {e}")
        syntax_ok = False

if not syntax_ok:
    print("\n   ⚠️  Syntax errors found!")
    sys.exit(1)
print()

# Test 4: Import Core Modules
print("4. Testing core imports...")
try:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fraudguard.settings')
    
    # Test imports
    import numpy as np
    print("   ✅ numpy")
    
    import pandas as pd
    print("   ✅ pandas")
    
    import torch
    print("   ✅ torch")
    
    import matplotlib
    print("   ✅ matplotlib")
    
    import networkx as nx
    print("   ✅ networkx")
    
    from sklearn.ensemble import IsolationForest
    print("   ✅ scikit-learn")
    
    import shap
    print("   ✅ shap")
    
    import django
    django.setup()
    print("   ✅ django")
    
except ImportError as e:
    print(f"   ❌ Import error: {e}")
    print("\n   ⚠️  Missing dependencies!")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)
print()

# Test 5: Core Functions
print("5. Testing core functions...")
try:
    from core.utils import (
        generate_synthetic_transactions,
        compute_hybrid_score,
        create_adjacency_matrix
    )
    print("   ✅ Core functions imported")
    
    # Test transaction generation
    df = generate_synthetic_transactions(n_samples=100, fraud_ratio=0.05)
    assert len(df) == 100, "Transaction generation failed"
    assert 'amount' in df.columns, "Missing amount column"
    print("   ✅ Transaction generation works")
    
    # Test hybrid scoring
    score = compute_hybrid_score(50, 60, 70)
    assert 0 <= score <= 100, "Invalid hybrid score"
    print("   ✅ Hybrid scoring works")
    
    # Test adjacency matrix
    adj = create_adjacency_matrix(df.head(10))
    assert adj.shape == (10, 10), "Adjacency matrix wrong size"
    print("   ✅ Adjacency matrix creation works")
    
except Exception as e:
    print(f"   ❌ Function test failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
print()

# Test 6: Simulation (Quick Test)
print("6. Testing fraud detection simulation...")
try:
    from core.utils import run_simulation
    
    # Quick test with 100 transactions
    print("   Running simulation with 100 transactions...")
    result = run_simulation(n_transactions=100)
    
    assert 'df' in result, "Missing df in result"
    assert 'high_risk' in result, "Missing high_risk in result"
    assert 'risk_histogram' in result, "Missing risk_histogram"
    assert 'scatter_plot' in result, "Missing scatter_plot"
    assert result['total_transactions'] == 100, "Wrong transaction count"
    
    print(f"   ✅ Simulation completed successfully")
    print(f"      Total: {result['total_transactions']}")
    print(f"      Flagged: {result['flagged_count']}")
    print(f"      Visualizations: {len([k for k in result.keys() if 'base64' in str(result[k]) or k.endswith('_plot') or k.endswith('_histogram')])}")
    
except Exception as e:
    print(f"   ❌ Simulation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
print()

# Summary
print("="*70)
print(" ✅ ALL TESTS PASSED!")
print("="*70)
print()
print("Your FraudGuard system is fully functional and ready to use!")
print()
print("Next steps:")
print("  1. Start server: python manage.py runserver")
print("  2. Or with Docker: docker-compose up")
print("  3. Access: http://localhost:8000")
print()
