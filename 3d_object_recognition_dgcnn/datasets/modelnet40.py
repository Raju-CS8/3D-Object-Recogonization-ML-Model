import os
import numpy as np
from utils.obj_loader import load_3d_file
from utils.preprocess import normalize, sample_points, augment

class ModelNet40:
    def __init__(self, root="data/ModelNet40", train=True):
        self.root = root
        self.train = train

        # ✅ LOAD ALL CLASSES – NO LIMIT
        self.classes = sorted([
            d for d in os.listdir(root)
            if os.path.isdir(os.path.join(root, d))
        ])

        print("Loaded Classes:", self.classes)
        print("Total Classes:", len(self.classes))

        self.class_to_idx = {c: i for i, c in enumerate(self.classes)}

        self.files = []

        for cls in self.classes:
            split = "train" if train else "test"
            path = os.path.join(root, cls, split)

            if not os.path.exists(path):
                continue

            for f in os.listdir(path):
                if f.endswith(".off"):
                    self.files.append((
                        os.path.join(path, f),
                        self.class_to_idx[cls]
                    ))

        print("Total samples:", len(self.files))


    def __len__(self):
        return len(self.files)


    def __getitem__(self, idx):
        path, label = self.files[idx]

        points = load_3d_file(path)

        points = sample_points(points, 1024)
        points = normalize(points)

        if self.train:
            points = augment(points)

        return points.astype(np.float32), label
