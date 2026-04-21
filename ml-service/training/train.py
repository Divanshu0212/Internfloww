"""
Run with: python training/train.py --epochs 20 --batch-size 256
Or inside Docker: docker compose exec ml-service python training/train.py
"""

import argparse
import torch
import os
import sys
import logging

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from torch.optim import AdamW
from app.models.hybrid import InternFlowMatchModel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def generate_synthetic_data(num_samples: int = 1000):
    """Generate synthetic training data for initial model weights."""
    import random
    
    data = []
    for _ in range(num_samples):
        user_id = random.randint(1, 100)
        job_id = random.randint(1, 500)
        # Simulate: good match if user_id % 5 == job_id % 5 (simple pattern)
        label = 1.0 if random.random() > 0.5 else 0.0
        
        data.append({
            'user_id': user_id,
            'job_id': job_id,
            'user_skills': f"Python JavaScript React Machine Learning",
            'job_desc': f"Software Engineer with Python and React experience",
            'feature': random.random(),
            'label': label
        })
    
    return data


def train(epochs: int, batch_size: int):
    """Train the hybrid model."""
    logger.info("Generating synthetic training data...")
    data = generate_synthetic_data(1000)
    
    model = InternFlowMatchModel(num_users=200, num_jobs=1000)
    optimizer = AdamW(model.parameters(), lr=2e-4)
    criterion = torch.nn.BCELoss()

    logger.info(f"Starting training for {epochs} epochs...")
    
    for epoch in range(epochs):
        model.train()
        total_loss = 0.0
        num_batches = 0
        
        for i in range(0, len(data), batch_size):
            batch = data[i:i + batch_size]
            if not batch:
                continue
            
            optimizer.zero_grad()
            
            user_ids = torch.tensor([d['user_id'] for d in batch])
            job_ids = torch.tensor([d['job_id'] for d in batch])
            user_texts = [d['user_skills'] for d in batch]
            job_texts = [d['job_desc'] for d in batch]
            features = torch.tensor([[d['feature']] for d in batch])
            labels = torch.tensor([d['label'] for d in batch])
            
            scores = model(user_ids, job_ids, user_texts, job_texts, features)
            loss = criterion(scores, labels)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
            num_batches += 1
        
        avg_loss = total_loss / max(num_batches, 1)
        logger.info(f"Epoch {epoch + 1}/{epochs}  Loss: {avg_loss:.4f}")

    # Save model
    os.makedirs("models/weights", exist_ok=True)
    weights_path = "models/weights/internflow_v1.pt"
    torch.save(model.state_dict(), weights_path)
    logger.info(f"Model saved to {weights_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train InternFlow ML model")
    parser.add_argument("--epochs", type=int, default=5)
    parser.add_argument("--batch-size", type=int, default=64)
    args = parser.parse_args()
    train(args.epochs, args.batch_size)
