import torch
import torch.nn as nn


class CollaborativeFilter(nn.Module):
    """Matrix factorization collaborative filtering model."""
    
    def __init__(self, num_users: int, num_jobs: int, embed_dim: int = 64):
        super().__init__()
        self.user_embedding = nn.Embedding(num_users + 1, embed_dim, padding_idx=0)
        self.job_embedding = nn.Embedding(num_jobs + 1, embed_dim, padding_idx=0)
        self.user_bias = nn.Embedding(num_users + 1, 1, padding_idx=0)
        self.job_bias = nn.Embedding(num_jobs + 1, 1, padding_idx=0)
        self.global_bias = nn.Parameter(torch.zeros(1))
        
        # Initialize
        nn.init.xavier_uniform_(self.user_embedding.weight)
        nn.init.xavier_uniform_(self.job_embedding.weight)

    def forward(self, user_id: torch.Tensor, job_id: torch.Tensor) -> torch.Tensor:
        user_emb = self.user_embedding(user_id)
        job_emb = self.job_embedding(job_id)
        
        dot = (user_emb * job_emb).sum(dim=-1)
        u_bias = self.user_bias(user_id).squeeze(-1)
        j_bias = self.job_bias(job_id).squeeze(-1)
        
        return torch.sigmoid(dot + u_bias + j_bias + self.global_bias)
