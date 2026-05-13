import torch
import torch.nn as nn
import numpy as np
import pandas as pd
from torch.utils.data import Dataset, DataLoader


class RatingDataset(Dataset):
    def __init__(self, user_indices, item_indices, ratings):
        self.users = torch.tensor(user_indices, dtype=torch.long)
        self.items = torch.tensor(item_indices, dtype=torch.long)
        self.ratings = torch.tensor(ratings, dtype=torch.float32)

    def __len__(self):
        return len(self.users)

    def __getitem__(self, idx):
        return self.users[idx], self.items[idx], self.ratings[idx]


class NCFModel(nn.Module):
    def __init__(self, n_users: int, n_items: int, embedding_dim: int = 64):
        super().__init__()
        self.user_embedding = nn.Embedding(n_users, embedding_dim)
        self.item_embedding = nn.Embedding(n_items, embedding_dim)

        self.mlp = nn.Sequential(
            nn.Linear(embedding_dim * 2, 128),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 1),
            nn.Sigmoid(),
        )

        nn.init.normal_(self.user_embedding.weight, std=0.01)
        nn.init.normal_(self.item_embedding.weight, std=0.01)

        self.user2idx: dict[int, int] = {}
        self.item2idx: dict[int, int] = {}
        self.idx2item: dict[int, int] = {}
        self.n_users = n_users
        self.n_items = n_items
        self.embedding_dim = embedding_dim

    def forward(self, user_ids: torch.Tensor, item_ids: torch.Tensor) -> torch.Tensor:
        u = self.user_embedding(user_ids)
        i = self.item_embedding(item_ids)
        concat = torch.cat([u, i], dim=1)
        return self.mlp(concat).squeeze(-1)


class NCFTrainer:
    def __init__(self, embedding_dim: int = 64):
        self.embedding_dim = embedding_dim
        self.model: NCFModel | None = None
        self.device = torch.device("cpu")

    def fit(
        self,
        ratings_df: pd.DataFrame,
        n_epochs: int = 30,
        batch_size: int = 256,
        lr: float = 0.001,
    ) -> NCFModel:
        if ratings_df.empty:
            raise ValueError("Cannot train NCF on empty ratings dataframe")

        user_ids = ratings_df["user_id"].unique().tolist()
        item_ids = ratings_df["product_id"].unique().tolist()

        user2idx = {uid: i for i, uid in enumerate(user_ids)}
        item2idx = {iid: i for i, iid in enumerate(item_ids)}
        idx2item = {i: iid for iid, i in item2idx.items()}

        n_users = len(user_ids)
        n_items = len(item_ids)

        model = NCFModel(n_users, n_items, self.embedding_dim)
        model.user2idx = user2idx
        model.item2idx = item2idx
        model.idx2item = idx2item
        model.to(self.device)

        # Normalize ratings to [0, 1]
        ratings_norm = (ratings_df["rating"].values - 1.0) / 4.0
        user_indices = [user2idx[uid] for uid in ratings_df["user_id"]]
        item_indices = [item2idx[iid] for iid in ratings_df["product_id"]]

        dataset = RatingDataset(user_indices, item_indices, ratings_norm)
        loader = DataLoader(dataset, batch_size=batch_size, shuffle=True)

        optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=1e-5)
        criterion = nn.MSELoss()

        model.train()
        for epoch in range(n_epochs):
            total_loss = 0.0
            for u_batch, i_batch, r_batch in loader:
                optimizer.zero_grad()
                preds = model(u_batch, i_batch)
                loss = criterion(preds, r_batch)
                loss.backward()
                optimizer.step()
                total_loss += loss.item()

        model.eval()
        self.model = model
        return model
