import numpy as np

def normalize(points):
    # center
    centroid = np.mean(points, axis=0)
    points = points - centroid

    # scale
    max_dist = np.max(np.sqrt(np.sum(points**2, axis=1)))
    points = points / max_dist

    return points


def sample_points(points, n=512):

    if len(points) >= n:
        idx = np.random.choice(len(points), n, replace=False)
    else:
        idx = np.random.choice(len(points), n, replace=True)

    return points[idx]


def augment(points):
    # random rotation around Y axis
    theta = np.random.uniform(0, 2*np.pi)

    rot = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])

    return points @ rot
