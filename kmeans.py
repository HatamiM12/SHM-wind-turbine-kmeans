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
    
def update(points, labels, k):
    d = len(points[0])
    new_centres = []
    for j in range(k):
        members = []
        for i in range(len(points)):
            if labels[i] == j:
                members.append(points[i])

        sums = [0] * d
        for p in members:
            for c in range(d):
                sums[c] = sums[c] + p[c]
        centre = []
        for c in range(d):
            centre.append(sums[c] / len(members))
        new_centres.append(centre)
    return new_centres

def kmeans(points, centres, max_iter = 100):
    k = len(centres)
    old_labels = None
    for step in range(max_iter):
        labels = assign(points, centres)
        if labels == old_labels:
            break
        centres = update(points, labels, k)
        old_labels = labels
    labels = assign(points, centres)
    J = cost(points, centres, labels)
    return labels, centres, J
    

