import numpy as np
def center(points):
    n = len(points)
    d = len(points[0])
    # Means calculation
    means = [0] * d
    centered = []
    for r in points:
        for c in range(d):
            means[c] += r[c]
    for c in range(d):
        means[c] = means[c] / n
    # Subtract the means from every row
    for r in points:
        new_row = []
        for c in range(d):
            new_row.append(r[c] - means[c])
        centered.append(new_row)
    return centered

def covariance(centered):
    n = len(centered)
    d = len(centered[0])
    cov = []
    for j in range(d):
        row = []
        for k in range(d):
            total = 0
            for r in centered:
                total += r[j] * r[k]
            row.append(total / (n - 1))
        cov.append(row)
    return cov

def pca(points):
    centered = center(points)
    cov = covariance(centered)
    values, vectors = np.linalg.eigh(cov)
    order = np.argsort(values)[::-1]
    sorted_values = values[order]
    sorted_vectors = vectors[:, order]
    Z = np.array(centered) @ sorted_vectors
    return sorted_values, sorted_vectors, Z


if __name__ == "__main__":
    points = [[2, 0], [0, 2], [3, 3]]
    values, vectors, Z = pca(points)
    print(values)
    print(Z)