import os
import json
import torch
from datetime import datetime
from pathlib import Path
from app.config import settings
from app.ml.ncf_model import NCFModel


def _model_dir() -> Path:
    p = Path(settings.MODEL_DIR)
    p.mkdir(parents=True, exist_ok=True)
    return p


def save_model(model: NCFModel, name: str) -> None:
    d = _model_dir()
    torch.save(
        {
            "state_dict": model.state_dict(),
            "user2idx": model.user2idx,
            "item2idx": model.item2idx,
            "idx2item": model.idx2item,
            "n_users": model.n_users,
            "n_items": model.n_items,
            "embedding_dim": model.embedding_dim,
        },
        d / f"{name}.pt",
    )
    meta = {"saved_at": datetime.utcnow().isoformat(), "name": name}
    (d / f"{name}_meta.json").write_text(json.dumps(meta))


def load_model(name: str) -> NCFModel | None:
    d = _model_dir()
    path = d / f"{name}.pt"
    if not path.exists():
        return None
    checkpoint = torch.load(path, map_location="cpu")
    model = NCFModel(
        n_users=checkpoint["n_users"],
        n_items=checkpoint["n_items"],
        embedding_dim=checkpoint["embedding_dim"],
    )
    model.load_state_dict(checkpoint["state_dict"])
    model.user2idx = checkpoint["user2idx"]
    model.item2idx = checkpoint["item2idx"]
    model.idx2item = checkpoint["idx2item"]
    model.eval()
    return model


def model_exists(name: str) -> bool:
    return (Path(settings.MODEL_DIR) / f"{name}.pt").exists()
