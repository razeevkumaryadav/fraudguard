"""
FraudGuard ML Utilities - Complete Fraud Detection System

This module contains all machine learning logic including:
- Synthetic transaction generation
- Isolation Forest for outlier detection
- Autoencoder for reconstruction-based anomaly detection
- Simple GNN for relational pattern detection
- Hybrid risk scoring
- SHAP explainability
- Visualization generation
"""

import gc
import io
import base64
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend
import matplotlib.pyplot as plt
import networkx as nx
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import torch
import torch.nn as nn
import torch.optim as optim
import shap

warnings.filterwarnings('ignore')

# Global model storage
GLOBAL_MODELS = {}


class Autoencoder(nn.Module):
    """
    Simple Autoencoder for anomaly detection via reconstruction error.
    
    Architecture:
    - Encoder: 4 -> 8 -> 4 -> 2
    - Decoder: 2 -> 4 -> 8 -> 4
    """
    
    def __init__(self, input_dim=4):
        super(Autoencoder, self).__init__()
        
        # Encoder
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 8),
            nn.ReLU(),
            nn.Linear(8, 4),
            nn.ReLU(),
            nn.Linear(4, 2)
        )
        
        # Decoder
        self.decoder = nn.Sequential(
            nn.Linear(2, 4),
            nn.ReLU(),
            nn.Linear(4, 8),
            nn.ReLU(),
            nn.Linear(8, input_dim)
        )
    
    def forward(self, x):
        """Forward pass through autoencoder."""
        encoded = self.encoder(x)
        decoded = self.decoder(encoded)
        return decoded


class SimpleGNN(nn.Module):
    """
    Simple Graph Neural Network for transaction pattern detection.
    
    Uses message passing to aggregate neighbor information.
    """
    
    def __init__(self, input_dim=4, hidden_dim=8, output_dim=1):
        super(SimpleGNN, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.fc2 = nn.Linear(hidden_dim, hidden_dim)
        self.fc3 = nn.Linear(hidden_dim, output_dim)
        self.relu = nn.ReLU()
        self.sigmoid = nn.Sigmoid()
    
    def forward(self, x, adj_matrix):
        """
        Forward pass through GNN.
        
        Args:
            x: Node features [num_nodes, input_dim]
            adj_matrix: Adjacency matrix [num_nodes, num_nodes]
        
        Returns:
            Node-level predictions [num_nodes, output_dim]
        """
        # First layer with message passing
        h = self.relu(self.fc1(x))
        h = torch.matmul(adj_matrix, h)  # Aggregate neighbors
        
        # Second layer with message passing
        h = self.relu(self.fc2(h))
        h = torch.matmul(adj_matrix, h)  # Aggregate neighbors
        
        # Output layer
        out = self.sigmoid(self.fc3(h))
        return out


def generate_synthetic_transactions(n_samples=1000, fraud_ratio=0.05):
    """
    Generate synthetic transaction data with realistic patterns.
    
    Args:
        n_samples: Number of transactions to generate
        fraud_ratio: Proportion of fraudulent transactions
    
    Returns:
        pandas DataFrame with transaction features
    """
    np.random.seed(42)
    
    n_fraud = int(n_samples * fraud_ratio)
    n_normal = n_samples - n_fraud
    
    # Normal transactions
    normal_data = {
        'txn_id': [f'TXN{i:06d}' for i in range(n_normal)],
        'account_id': np.random.randint(1000, 9999, n_normal),
        'amount': np.random.lognormal(4.5, 1.2, n_normal),  # Most transactions $50-$200
        'is_cnp': np.random.choice([0, 1], n_normal, p=[0.7, 0.3]),  # 30% card-not-present
        'velocity': np.random.poisson(2, n_normal),  # Low transaction frequency
        'location_diff': np.random.exponential(50, n_normal),  # Small location changes
        'is_fraud': [0] * n_normal
    }
    
    # Fraudulent transactions (anomalous patterns)
    fraud_data = {
        'txn_id': [f'TXN{i:06d}' for i in range(n_normal, n_samples)],
        'account_id': np.random.randint(1000, 9999, n_fraud),
        'amount': np.random.lognormal(6.5, 1.5, n_fraud),  # Higher amounts $500+
        'is_cnp': np.random.choice([0, 1], n_fraud, p=[0.2, 0.8]),  # 80% card-not-present
        'velocity': np.random.poisson(8, n_fraud),  # High transaction frequency
        'location_diff': np.random.exponential(300, n_fraud),  # Large location changes
        'is_fraud': [1] * n_fraud
    }
    
    # Combine and shuffle
    df_normal = pd.DataFrame(normal_data)
    df_fraud = pd.DataFrame(fraud_data)
    df = pd.concat([df_normal, df_fraud], ignore_index=True)
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Clip values to realistic ranges
    df['amount'] = df['amount'].clip(1, 10000)
    df['velocity'] = df['velocity'].clip(0, 50)
    df['location_diff'] = df['location_diff'].clip(0, 1000)
    
    return df


def train_isolation_forest(X_train):
    """
    Train Isolation Forest for outlier detection.
    
    Args:
        X_train: Training features
    
    Returns:
        Trained IsolationForest model
    """
    iso_forest = IsolationForest(
        n_estimators=100,
        contamination=0.1,
        random_state=42,
        n_jobs=-1
    )
    iso_forest.fit(X_train)
    return iso_forest


def train_autoencoder(X_train, epochs=50):
    """
    Train Autoencoder for reconstruction-based anomaly detection.
    
    Args:
        X_train: Training features
        epochs: Number of training epochs
    
    Returns:
        Trained Autoencoder model
    """
    device = torch.device('cpu')
    model = Autoencoder(input_dim=X_train.shape[1]).to(device)
    
    # Convert to tensor
    X_tensor = torch.FloatTensor(X_train).to(device)
    
    # Training setup
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    # Train
    model.train()
    for epoch in range(epochs):
        optimizer.zero_grad()
        outputs = model(X_tensor)
        loss = criterion(outputs, X_tensor)
        loss.backward()
        optimizer.step()
    
    model.eval()
    return model


def train_gnn(X_train, adj_matrix, y_train, epochs=50):
    """
    Train Simple GNN for pattern detection.
    
    Args:
        X_train: Training features
        adj_matrix: Adjacency matrix for graph
        y_train: Training labels
        epochs: Number of training epochs
    
    Returns:
        Trained GNN model
    """
    device = torch.device('cpu')
    model = SimpleGNN(input_dim=X_train.shape[1]).to(device)
    
    # Convert to tensors
    X_tensor = torch.FloatTensor(X_train).to(device)
    adj_tensor = torch.FloatTensor(adj_matrix).to(device)
    y_tensor = torch.FloatTensor(y_train).unsqueeze(1).to(device)
    
    # Training setup
    criterion = nn.BCELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    # Train
    model.train()
    for epoch in range(epochs):
        optimizer.zero_grad()
        outputs = model(X_tensor, adj_tensor)
        loss = criterion(outputs, y_tensor)
        loss.backward()
        optimizer.step()
    
    model.eval()
    return model


def create_adjacency_matrix(df, max_nodes=5000):
    """
    Create adjacency matrix for transaction graph.
    
    Connects transactions from same account.
    
    Args:
        df: Transaction dataframe (MUST have reset index starting from 0)
        max_nodes: Maximum number of nodes (for memory management) - NOT USED, kept for compatibility
    
    Returns:
        Adjacency matrix as numpy array
    """
    # Ensure index is reset and starts from 0
    df = df.reset_index(drop=True)
    
    # Do NOT subsample here - df should already be the right size
    n = len(df)
    adj_matrix = np.zeros((n, n))
    
    # Connect transactions from same account using positional indices
    for account_id in df['account_id'].unique():
        # Get positional indices (not DataFrame index)
        mask = df['account_id'] == account_id
        indices = np.where(mask)[0].tolist()
        
        for i in range(len(indices)):
            for j in range(len(indices)):
                if i != j:
                    adj_matrix[indices[i], indices[j]] = 1
    
    # Add self-loops
    adj_matrix += np.eye(n)
    
    # Normalize (degree normalization)
    degree = np.sum(adj_matrix, axis=1)
    degree[degree == 0] = 1  # Avoid division by zero
    adj_matrix = adj_matrix / degree[:, None]
    
    return adj_matrix


def compute_hybrid_score(iso_score, ae_score, gnn_score):
    """
    Compute hybrid risk score from multiple models.
    
    Formula: AE × 20 + ISO × 30 + GNN × 50
    
    Args:
        iso_score: Isolation forest anomaly score (normalized 0-100)
        ae_score: Autoencoder reconstruction error (normalized 0-100)
        gnn_score: GNN fraud probability (normalized 0-100)
    
    Returns:
        Hybrid risk score (0-100)
    """
    hybrid = (ae_score * 0.20) + (iso_score * 0.30) + (gnn_score * 0.50)
    return hybrid


def init_system():
    """
    Initialize the fraud detection system with pre-trained models.
    
    Trains models on 250,000 historical transactions and stores them globally.
    """
    global GLOBAL_MODELS
    
    print("Initializing FraudGuard system...")
    
    # Generate large historical dataset
    df_train = generate_synthetic_transactions(n_samples=250000, fraud_ratio=0.05)
    
    # Extract features
    feature_cols = ['amount', 'is_cnp', 'velocity', 'location_diff']
    X_train = df_train[feature_cols].values
    y_train = df_train['is_fraud'].values
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    
    # Train Isolation Forest
    print("Training Isolation Forest...")
    iso_model = train_isolation_forest(X_train_scaled)
    
    # Train Autoencoder
    print("Training Autoencoder...")
    ae_model = train_autoencoder(X_train_scaled, epochs=30)
    
    # Train GNN (on subsample for memory efficiency)
    print("Training GNN...")
    sample_size = min(5000, len(df_train))
    df_train_sample = df_train.sample(n=sample_size, random_state=42)
    X_gnn = df_train_sample[feature_cols].values
    X_gnn_scaled = scaler.transform(X_gnn)
    y_gnn = df_train_sample['is_fraud'].values
    adj_matrix_train = create_adjacency_matrix(df_train_sample, max_nodes=sample_size)
    gnn_model = train_gnn(X_gnn_scaled, adj_matrix_train, y_gnn, epochs=30)
    
    # Create SHAP explainer (on subsample)
    print("Initializing SHAP explainer...")
    sample_size_shap = min(100, len(X_train_scaled))
    
    # Use KMeans to create representative background
    kmeans = KMeans(n_clusters=10, random_state=42, n_init=10)
    kmeans.fit(X_train_scaled[:10000])  # Fit on subset
    background = kmeans.cluster_centers_
    
    # Create prediction function for SHAP
    def predict_fn(X):
        iso_scores_raw = iso_model.decision_function(X)
        iso_scores = 100 * (1 - (iso_scores_raw - iso_scores_raw.min()) / 
                           (iso_scores_raw.max() - iso_scores_raw.min() + 1e-8))
        return iso_scores
    
    explainer = shap.KernelExplainer(predict_fn, background)
    
    # Store models globally
    GLOBAL_MODELS = {
        'scaler': scaler,
        'iso_forest': iso_model,
        'autoencoder': ae_model,
        'gnn': gnn_model,
        'explainer': explainer,
        'feature_cols': feature_cols
    }
    
    # Clean up
    clear_memory()
    
    print("System initialized successfully!")
    return GLOBAL_MODELS


def run_simulation(n_transactions=1000):
    """
    Run fraud detection simulation on new transactions.
    
    Args:
        n_transactions: Number of transactions to simulate (100-50000)
    
    Returns:
        dict containing:
            - df: DataFrame with transactions and scores
            - high_risk: DataFrame with high-risk transactions
            - risk_histogram: base64 encoded image
            - scatter_plot: base64 encoded image
    """
    global GLOBAL_MODELS
    
    # Input validation
    if n_transactions < 100:
        raise ValueError("Minimum 100 transactions required")
    if n_transactions > 50000:
        raise ValueError("Maximum 50,000 transactions allowed")
    
    # Initialize if not already done
    if not GLOBAL_MODELS:
        init_system()
    
    try:
        # Generate new transactions
        df_test = generate_synthetic_transactions(n_samples=n_transactions, fraud_ratio=0.05)
        
        # Extract and scale features
        feature_cols = GLOBAL_MODELS['feature_cols']
        X_test = df_test[feature_cols].values
        X_test_scaled = GLOBAL_MODELS['scaler'].transform(X_test)
        
        # Get models
        iso_model = GLOBAL_MODELS['iso_forest']
        ae_model = GLOBAL_MODELS['autoencoder']
        gnn_model = GLOBAL_MODELS['gnn']
        
        # Isolation Forest scores
        iso_scores_raw = iso_model.decision_function(X_test_scaled)
        iso_scores = 100 * (1 - (iso_scores_raw - iso_scores_raw.min()) / 
                           (iso_scores_raw.max() - iso_scores_raw.min() + 1e-8))
        
        # Autoencoder reconstruction error
        with torch.no_grad():
            X_tensor = torch.FloatTensor(X_test_scaled)
            reconstructed = ae_model(X_tensor)
            mse = torch.mean((X_tensor - reconstructed) ** 2, dim=1).numpy()
        ae_scores = 100 * (mse - mse.min()) / (mse.max() - mse.min() + 1e-8)
        
        # GNN scores - FIXED: Proper index handling
        # Reset index BEFORE any processing
        df_test = df_test.reset_index(drop=True)
        
        max_gnn_nodes = min(5000, len(df_test))
        
        # Determine if we need to sample
        if len(df_test) > max_gnn_nodes:
            # Sample transactions
            sample_indices = np.random.choice(len(df_test), max_gnn_nodes, replace=False)
            sample_indices = np.sort(sample_indices)
            
            # Create sampled dataframe with reset index
            df_gnn_sample = df_test.iloc[sample_indices].copy().reset_index(drop=True)
            X_gnn_scaled = X_test_scaled[sample_indices]
            
            # Create adjacency matrix for SAMPLED data only
            adj_matrix_test = create_adjacency_matrix(df_gnn_sample, max_nodes=max_gnn_nodes)
            
            # Verify dimensions match
            assert len(df_gnn_sample) == X_gnn_scaled.shape[0] == adj_matrix_test.shape[0], \
                f"Dimension mismatch: df={len(df_gnn_sample)}, X={X_gnn_scaled.shape[0]}, adj={adj_matrix_test.shape[0]}"
            
        else:
            # Use all data
            df_gnn_sample = df_test.copy().reset_index(drop=True)
            X_gnn_scaled = X_test_scaled
            sample_indices = None
            
            # Create adjacency matrix for ALL data
            adj_matrix_test = create_adjacency_matrix(df_gnn_sample, max_nodes=max_gnn_nodes)
            
            # Verify dimensions match
            assert len(df_gnn_sample) == X_gnn_scaled.shape[0] == adj_matrix_test.shape[0], \
                f"Dimension mismatch: df={len(df_gnn_sample)}, X={X_gnn_scaled.shape[0]}, adj={adj_matrix_test.shape[0]}"
        
        # Run GNN inference
        with torch.no_grad():
            X_gnn_tensor = torch.FloatTensor(X_gnn_scaled)
            adj_gnn_tensor = torch.FloatTensor(adj_matrix_test)
            gnn_output = gnn_model(X_gnn_tensor, adj_gnn_tensor)
            gnn_probs = gnn_output.squeeze().numpy()
        
        # Ensure gnn_probs is array (handle single value case)
        if gnn_probs.ndim == 0:
            gnn_probs = np.array([gnn_probs])
        
        # Map GNN scores back to all transactions
        if sample_indices is not None:
            # We sampled - need to map back
            gnn_scores = np.zeros(len(df_test))
            gnn_scores[sample_indices] = gnn_probs * 100
            # Fill unsampled with mean score
            mean_score = gnn_probs.mean() * 100
            gnn_scores[gnn_scores == 0] = mean_score
        else:
            # We used all data - direct mapping
            gnn_scores = gnn_probs * 100
        
        # Compute hybrid scores
        hybrid_scores = compute_hybrid_score(iso_scores, ae_scores, gnn_scores)
        
        # Add scores to dataframe
        df_test['iso_score'] = iso_scores
        df_test['ae_score'] = ae_scores
        df_test['gnn_score'] = gnn_scores
        df_test['risk_score'] = hybrid_scores
        df_test['is_high_risk'] = (hybrid_scores > 70).astype(int)
        
        # Get high-risk transactions
        high_risk_df = df_test[df_test['is_high_risk'] == 1].copy()
        high_risk_df = high_risk_df.sort_values('risk_score', ascending=False)
        
        # Generate visualizations
        risk_histogram = get_risk_histogram_base64(df_test)
        scatter_plot = get_anomaly_scatter_base64(df_test)
        model_comparison = get_model_comparison_base64(df_test)
        feature_importance = get_feature_importance_base64(df_test)
        transaction_network = get_transaction_network_base64(df_test, max_nodes=100)
        risk_by_feature = get_risk_by_feature_base64(df_test)
        
        # Clean up
        clear_memory()
        
        return {
            'df': df_test,
            'high_risk': high_risk_df,
            'risk_histogram': risk_histogram,
            'scatter_plot': scatter_plot,
            'model_comparison': model_comparison,
            'feature_importance': feature_importance,
            'transaction_network': transaction_network,
            'risk_by_feature': risk_by_feature,
            'total_transactions': len(df_test),
            'flagged_count': len(high_risk_df)
        }
    
    except Exception as e:
        # Log the error and re-raise with more context
        print(f"Error in run_simulation: {str(e)}")
        import traceback
        traceback.print_exc()
        raise


def get_risk_histogram_base64(df):
    """
    Generate risk score histogram as base64 encoded image.
    
    Args:
        df: DataFrame with risk_score column
    
    Returns:
        Base64 encoded PNG image string
    """
    plt.figure(figsize=(10, 6))
    plt.hist(df['risk_score'], bins=50, edgecolor='black', alpha=0.7, color='steelblue')
    plt.axvline(x=70, color='red', linestyle='--', linewidth=2, label='High-Risk Threshold (70)')
    plt.xlabel('Risk Score', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.title('Risk Score Distribution', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Convert to base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    plt.close()
    
    return image_base64


def get_anomaly_scatter_base64(df):
    """
    Generate amount vs velocity scatter plot colored by risk score.
    
    Args:
        df: DataFrame with amount, velocity, and risk_score columns
    
    Returns:
        Base64 encoded PNG image string
    """
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(
        df['amount'], 
        df['velocity'], 
        c=df['risk_score'], 
        cmap='RdYlGn_r',
        s=50,
        alpha=0.6,
        edgecolors='black',
        linewidth=0.5
    )
    plt.colorbar(scatter, label='Risk Score')
    plt.xlabel('Transaction Amount ($)', fontsize=12)
    plt.ylabel('Transaction Velocity', fontsize=12)
    plt.title('Transaction Anomaly Detection (Amount vs Velocity)', fontsize=14, fontweight='bold')
    plt.grid(alpha=0.3)
    plt.tight_layout()
    
    # Convert to base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    plt.close()
    
    return image_base64


def get_model_comparison_base64(df):
    """
    Generate comparison of individual model scores.
    
    Args:
        df: DataFrame with iso_score, ae_score, gnn_score columns
    
    Returns:
        Base64 encoded PNG image string
    """
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # Isolation Forest
    axes[0].hist(df['iso_score'], bins=30, color='steelblue', alpha=0.7, edgecolor='black')
    axes[0].axvline(x=70, color='red', linestyle='--', linewidth=2)
    axes[0].set_xlabel('Score', fontsize=10)
    axes[0].set_ylabel('Frequency', fontsize=10)
    axes[0].set_title('Isolation Forest\n(30% weight)', fontsize=11, fontweight='bold')
    axes[0].grid(alpha=0.3)
    
    # Autoencoder
    axes[1].hist(df['ae_score'], bins=30, color='coral', alpha=0.7, edgecolor='black')
    axes[1].axvline(x=70, color='red', linestyle='--', linewidth=2)
    axes[1].set_xlabel('Score', fontsize=10)
    axes[1].set_ylabel('Frequency', fontsize=10)
    axes[1].set_title('Autoencoder\n(20% weight)', fontsize=11, fontweight='bold')
    axes[1].grid(alpha=0.3)
    
    # GNN
    axes[2].hist(df['gnn_score'], bins=30, color='mediumseagreen', alpha=0.7, edgecolor='black')
    axes[2].axvline(x=70, color='red', linestyle='--', linewidth=2)
    axes[2].set_xlabel('Score', fontsize=10)
    axes[2].set_ylabel('Frequency', fontsize=10)
    axes[2].set_title('Graph Neural Network\n(50% weight)', fontsize=11, fontweight='bold')
    axes[2].grid(alpha=0.3)
    
    plt.tight_layout()
    
    # Convert to base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    plt.close()
    
    return image_base64


def get_feature_importance_base64(df):
    """
    Generate feature importance visualization.
    
    Args:
        df: DataFrame with transaction features
    
    Returns:
        Base64 encoded PNG image string
    """
    feature_cols = ['amount', 'is_cnp', 'velocity', 'location_diff']
    
    # Calculate correlation with risk score
    correlations = []
    for col in feature_cols:
        corr = df[col].corr(df['risk_score'])
        correlations.append(abs(corr))
    
    # Create bar chart
    plt.figure(figsize=(10, 6))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    bars = plt.bar(range(len(feature_cols)), correlations, color=colors, alpha=0.7, edgecolor='black')
    
    # Add value labels on bars
    for i, (bar, val) in enumerate(zip(bars, correlations)):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{val:.3f}',
                ha='center', va='bottom', fontweight='bold')
    
    plt.xlabel('Features', fontsize=12, fontweight='bold')
    plt.ylabel('Correlation with Risk Score', fontsize=12, fontweight='bold')
    plt.title('Feature Importance Analysis', fontsize=14, fontweight='bold')
    plt.xticks(range(len(feature_cols)), 
               ['Transaction\nAmount', 'Card Not\nPresent', 'Transaction\nVelocity', 'Location\nChange'],
               fontsize=10)
    plt.grid(axis='y', alpha=0.3)
    plt.ylim(0, max(correlations) * 1.2)
    plt.tight_layout()
    
    # Convert to base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    plt.close()
    
    return image_base64


def get_transaction_network_base64(df, max_nodes=100):
    """
    Generate transaction network graph visualization.
    
    Args:
        df: DataFrame with transaction data
        max_nodes: Maximum number of nodes to display
    
    Returns:
        Base64 encoded PNG image string
    """
    # Sample data if too large
    if len(df) > max_nodes:
        df_sample = df.sample(n=max_nodes, random_state=42)
    else:
        df_sample = df
    
    # Create graph
    G = nx.Graph()
    
    # Add nodes (transactions)
    for idx, row in df_sample.iterrows():
        G.add_node(idx, 
                   amount=row['amount'], 
                   risk_score=row['risk_score'],
                   account=row['account_id'])
    
    # Add edges (connect transactions from same account)
    for account_id in df_sample['account_id'].unique():
        account_txns = df_sample[df_sample['account_id'] == account_id].index.tolist()
        for i in range(len(account_txns) - 1):
            G.add_edge(account_txns[i], account_txns[i + 1])
    
    # Create visualization
    plt.figure(figsize=(12, 8))
    
    # Layout
    pos = nx.spring_layout(G, k=0.5, iterations=50, seed=42)
    
    # Node colors based on risk score
    node_colors = [df_sample.loc[node, 'risk_score'] if node in df_sample.index else 0 
                   for node in G.nodes()]
    
    # Node sizes based on transaction amount
    node_sizes = [df_sample.loc[node, 'amount'] * 2 if node in df_sample.index else 50 
                  for node in G.nodes()]
    
    # Draw network
    nx.draw_networkx_edges(G, pos, alpha=0.2, edge_color='gray', width=1)
    nodes = nx.draw_networkx_nodes(G, pos, 
                                    node_color=node_colors,
                                    node_size=node_sizes,
                                    cmap='RdYlGn_r',
                                    alpha=0.7,
                                    edgecolors='black',
                                    linewidths=1)
    
    # Add colorbar
    plt.colorbar(nodes, label='Risk Score', shrink=0.8)
    
    plt.title(f'Transaction Network Graph\n({len(G.nodes())} transactions shown)', 
              fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    
    # Convert to base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    plt.close()
    
    return image_base64


def get_risk_by_feature_base64(df):
    """
    Generate risk score distribution by feature categories.
    
    Args:
        df: DataFrame with transaction features
    
    Returns:
        Base64 encoded PNG image string
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # 1. Risk by Amount Category
    df['amount_cat'] = pd.cut(df['amount'], bins=[0, 100, 500, 1000, 10000], 
                               labels=['<$100', '$100-500', '$500-1K', '>$1K'])
    amount_risk = df.groupby('amount_cat')['risk_score'].mean()
    
    axes[0, 0].bar(range(len(amount_risk)), amount_risk.values, 
                   color='steelblue', alpha=0.7, edgecolor='black')
    axes[0, 0].set_xlabel('Transaction Amount', fontsize=10, fontweight='bold')
    axes[0, 0].set_ylabel('Average Risk Score', fontsize=10, fontweight='bold')
    axes[0, 0].set_title('Risk by Transaction Amount', fontsize=11, fontweight='bold')
    axes[0, 0].set_xticks(range(len(amount_risk)))
    axes[0, 0].set_xticklabels(amount_risk.index, rotation=0)
    axes[0, 0].grid(axis='y', alpha=0.3)
    axes[0, 0].axhline(y=70, color='red', linestyle='--', linewidth=2, label='High-Risk Threshold')
    axes[0, 0].legend()
    
    # 2. Risk by Card-Not-Present
    cnp_risk = df.groupby('is_cnp')['risk_score'].mean()
    
    axes[0, 1].bar(['Card Present', 'Card Not Present'], cnp_risk.values, 
                   color=['green', 'red'], alpha=0.7, edgecolor='black')
    axes[0, 1].set_ylabel('Average Risk Score', fontsize=10, fontweight='bold')
    axes[0, 1].set_title('Risk by Transaction Type', fontsize=11, fontweight='bold')
    axes[0, 1].grid(axis='y', alpha=0.3)
    axes[0, 1].axhline(y=70, color='red', linestyle='--', linewidth=2)
    
    # 3. Risk by Velocity Category
    df['velocity_cat'] = pd.cut(df['velocity'], bins=[0, 2, 5, 10, 100], 
                                 labels=['Low (0-2)', 'Medium (3-5)', 'High (6-10)', 'Very High (>10)'])
    velocity_risk = df.groupby('velocity_cat')['risk_score'].mean()
    
    axes[1, 0].bar(range(len(velocity_risk)), velocity_risk.values, 
                   color='coral', alpha=0.7, edgecolor='black')
    axes[1, 0].set_xlabel('Transaction Velocity', fontsize=10, fontweight='bold')
    axes[1, 0].set_ylabel('Average Risk Score', fontsize=10, fontweight='bold')
    axes[1, 0].set_title('Risk by Transaction Velocity', fontsize=11, fontweight='bold')
    axes[1, 0].set_xticks(range(len(velocity_risk)))
    axes[1, 0].set_xticklabels(velocity_risk.index, rotation=15, ha='right')
    axes[1, 0].grid(axis='y', alpha=0.3)
    axes[1, 0].axhline(y=70, color='red', linestyle='--', linewidth=2)
    
    # 4. Risk by Location Change
    df['location_cat'] = pd.cut(df['location_diff'], bins=[0, 50, 150, 500, 1000], 
                                 labels=['Local (<50km)', 'Regional (50-150km)', 
                                        'Distance (150-500km)', 'Remote (>500km)'])
    location_risk = df.groupby('location_cat')['risk_score'].mean()
    
    axes[1, 1].bar(range(len(location_risk)), location_risk.values, 
                   color='mediumseagreen', alpha=0.7, edgecolor='black')
    axes[1, 1].set_xlabel('Location Change', fontsize=10, fontweight='bold')
    axes[1, 1].set_ylabel('Average Risk Score', fontsize=10, fontweight='bold')
    axes[1, 1].set_title('Risk by Location Difference', fontsize=11, fontweight='bold')
    axes[1, 1].set_xticks(range(len(location_risk)))
    axes[1, 1].set_xticklabels(location_risk.index, rotation=15, ha='right')
    axes[1, 1].grid(axis='y', alpha=0.3)
    axes[1, 1].axhline(y=70, color='red', linestyle='--', linewidth=2)
    
    plt.tight_layout()
    
    # Convert to base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    plt.close()
    
    return image_base64


def clear_memory():
    """Clear unused memory and run garbage collection."""
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


def get_shap_explanation(transaction_features, num_features=4):
    """
    Get SHAP explanation for a transaction.
    
    Args:
        transaction_features: Array of features for one transaction
        num_features: Number of top features to return
    
    Returns:
        dict with feature importance
    """
    global GLOBAL_MODELS
    
    if not GLOBAL_MODELS:
        return {}
    
    try:
        explainer = GLOBAL_MODELS['explainer']
        scaler = GLOBAL_MODELS['scaler']
        feature_cols = GLOBAL_MODELS['feature_cols']
        
        # Scale features
        features_scaled = scaler.transform([transaction_features])
        
        # Get SHAP values
        shap_values = explainer.shap_values(features_scaled)
        
        # Create explanation dict
        explanation = {}
        for i, col in enumerate(feature_cols):
            explanation[col] = float(shap_values[0][i])
        
        return explanation
    except Exception as e:
        print(f"SHAP explanation error: {e}")
        return {}
