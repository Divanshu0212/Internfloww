from transformers import AutoTokenizer, AutoModel
import torch
import torch.nn.functional as F


class BERTSkillEncoder(torch.nn.Module):
    """Sentence-BERT encoder for skill/job description embeddings."""
    
    MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

    def __init__(self):
        super().__init__()
        self.tokenizer = AutoTokenizer.from_pretrained(self.MODEL_NAME)
        self.model = AutoModel.from_pretrained(self.MODEL_NAME)

    def mean_pool(self, token_embeddings, attention_mask):
        mask = attention_mask.unsqueeze(-1).expand(token_embeddings.size()).float()
        return torch.sum(token_embeddings * mask, 1) / torch.clamp(mask.sum(1), min=1e-9)

    def forward(self, texts: list[str]) -> torch.Tensor:
        encoded = self.tokenizer(
            texts, padding=True, truncation=True,
            max_length=256, return_tensors="pt"
        )
        with torch.no_grad():
            output = self.model(**encoded)
        embeddings = self.mean_pool(output.last_hidden_state, encoded["attention_mask"])
        return F.normalize(embeddings, p=2, dim=1)

    def get_similarity(self, text1: str, text2: str) -> float:
        """Get cosine similarity between two texts."""
        emb1 = self.forward([text1])
        emb2 = self.forward([text2])
        similarity = torch.cosine_similarity(emb1, emb2, dim=-1)
        return float(similarity[0])
