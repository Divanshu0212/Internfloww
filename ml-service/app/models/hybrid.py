import torch
import torch.nn as nn
from .bert_encoder import BERTSkillEncoder
from .collab_filter import CollaborativeFilter
import os
import logging

logger = logging.getLogger(__name__)

# Global model instance
_model = None
_encoder = None


class InternFlowMatchModel(nn.Module):
    """
    Hybrid model combining:
      1. BERT semantic skill-to-job matching
      2. Collaborative filtering from peer outcome data
      3. Learned weighting layer
    """
    
    def __init__(self, num_users: int = 10000, num_jobs: int = 50000, embed_dim: int = 64):
        super().__init__()
        self.bert_encoder = BERTSkillEncoder()
        self.collab_filter = CollaborativeFilter(
            num_users=num_users,
            num_jobs=num_jobs,
            embed_dim=embed_dim
        )
        # Weighting layer: combines bert score + cf score + feature vector
        self.score_head = nn.Sequential(
            nn.Linear(3, 32),
            nn.ReLU(),
            nn.Linear(32, 1),
            nn.Sigmoid()
        )

    def forward(
        self,
        user_id: torch.Tensor,
        job_id: torch.Tensor,
        user_skill_text: list[str],
        job_description_text: list[str],
        feature_vector: torch.Tensor
    ) -> torch.Tensor:
        # Semantic similarity score (BERT)
        user_emb = self.bert_encoder(user_skill_text)
        job_emb = self.bert_encoder(job_description_text)
        semantic_score = torch.cosine_similarity(user_emb, job_emb, dim=-1)

        # Collaborative filtering score
        cf_score = self.collab_filter(user_id, job_id)

        # Combine all signals
        combined = torch.stack([semantic_score, cf_score, feature_vector[:, 0]], dim=-1)
        return self.score_head(combined).squeeze(-1)


def load_model():
    """Load the model on startup."""
    global _model, _encoder
    
    logger.info("Loading ML models...")
    
    # Load BERT encoder
    _encoder = BERTSkillEncoder()
    logger.info("BERT encoder loaded successfully")
    
    # Try to load the full hybrid model if weights exist
    model_path = os.environ.get('MODEL_PATH', '/app/models/weights/')
    weights_file = os.path.join(model_path, 'internflow_v1.pt')
    
    _model = InternFlowMatchModel()
    
    if os.path.exists(weights_file):
        try:
            _model.load_state_dict(torch.load(weights_file, map_location='cpu'))
            logger.info(f"Model weights loaded from {weights_file}")
        except Exception as e:
            logger.warning(f"Could not load weights: {e}. Using BERT-only mode.")
    else:
        logger.info("No pretrained weights found. Using BERT-only semantic matching.")
    
    _model.eval()


def get_encoder() -> BERTSkillEncoder:
    """Get the BERT encoder instance."""
    global _encoder
    if _encoder is None:
        _encoder = BERTSkillEncoder()
    return _encoder


def get_model() -> InternFlowMatchModel:
    """Get the hybrid model instance."""
    global _model
    if _model is None:
        load_model()
    return _model
