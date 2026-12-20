def dist2(p, q):
    total = 0
    for i in range(len(p)):
        diff = p[i] - q[i]
        total += diff**2
    return total

def assign(points, centres):
    labels = []
    for p in points:
        best_j = 0
        best_d = dist2(p, centres[0])
        for j in range(1, len(centres)):
            d = dist2(p, centres[j])
            if d < best_d:
                best_d = d
                best_j = j
        labels.append(best_j)
    return labels

def cost(points, centres, labels):
    J = 0
    for i in range(len(points)):
        j = labels[i]
        J = J + dist2(points[i], centres[j])
    return J
