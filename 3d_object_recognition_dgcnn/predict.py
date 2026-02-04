import torch
from models.dgcnn import DGCNN
from utils.obj_loader import load_3d_file
from utils.preprocess import normalize, sample_points

# ----- CLASS NAMES -----
CLASSES = sorted([
    "airplane","bathtub","bed","bench","bookshelf","bottle","bowl",
    "car","chair","cone","cup","curtain","desk","door","dresser",
    "flower_pot","glass_box","guitar","keyboard","lamp","laptop",
    "mantel","monitor","night_stand","person","piano","plant",
    "radio","range_hood","sink","sofa","stairs","stool","table",
    "tent","toilet","tv_stand","vase","wardrobe","xbox"
])

# ----- LOAD MODEL -----
model = DGCNN(num_classes=40)
model.load_state_dict(torch.load("weights/best_model.pth"))
model.eval()

print("Model loaded successfully")

# ----- INPUT -----
path = input("Enter path of OBJ or OFF file: ")

points = load_3d_file(path)

# ----- SAME PREPROCESS AS TRAIN -----
points = sample_points(points, 512)
points = normalize(points)

pts = torch.tensor(points, dtype=torch.float32)
pts = pts.permute(1, 0).unsqueeze(0)

# ----- PREDICT -----
with torch.no_grad():
    out = model(pts)
    pred = out.argmax(dim=1).item()

print("\nPredicted Object:", CLASSES[pred].upper())
