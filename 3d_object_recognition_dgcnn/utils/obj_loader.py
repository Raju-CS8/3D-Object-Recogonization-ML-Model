import numpy as np
import open3d as o3d
import os


# -------- ROBUST OFF LOADER --------
def load_off(path):
    with open(path, 'r') as f:
        first = f.readline().strip()

        # handle both formats: "OFF" or "OFFxxxx"
        if first != "OFF":
            if first.startswith("OFF"):
                rest = first[3:].strip()

                if rest:
                    n_verts, n_faces, _ = map(int, rest.split())
                else:
                    n_verts, n_faces, _ = map(int, f.readline().strip().split())
            else:
                raise Exception("Not a valid OFF file")
        else:
            n_verts, n_faces, _ = map(int, f.readline().strip().split())

        verts = []
        for _ in range(n_verts):
            line = f.readline().strip()
            if line:
                verts.append(list(map(float, line.split())))

    return np.array(verts)


# -------- OBJ LOADER --------
def load_obj(path):
    mesh = o3d.io.read_triangle_mesh(path)
    pcd = mesh.sample_points_uniformly(number_of_points=1024)
    return np.asarray(pcd.points)


# -------- AUTO DETECT --------
def load_3d_file(path):
    ext = os.path.splitext(path)[1].lower()

    if ext == ".off":
        return load_off(path)

    elif ext == ".obj":
        return load_obj(path)

    else:
        raise Exception("Unsupported file type")
