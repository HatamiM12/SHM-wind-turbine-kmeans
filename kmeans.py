import random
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
    
def random_centres(points, k , rng):
    idx = rng.sample(range(len(points)), k)
    return [list(points[i]) for i in idx]
    
def kmeans_pp_centres(points, k, rng):
    first = rng.randrange(len(points))
    centres = [list(points[first])]
    while len(centres) < k:
        d2 = []
        for p in points:
            best = dist2(p, centres[0])
            for c in centres[1:]:
                d = dist2(p, c)
                if d < best:
                    best = d
            d2.append(best)
        i = rng.choices(range(len(points)), weights= d2, k=1)[0]
        centres.append(list(points[i]))
    return centres
    
def kmeans_restarts(points, k, n_init = 10 ,seed=0, init = "pp"):
    rng = random.Random(seed)
    best = None
    for r in range(n_init):
        if init == "pp":
            centres = kmeans_pp_centres(points, k, rng)
        else:
            centres = random_centres(points, k, rng)
        labels, centres, J = kmeans(points, centres)
        if best is None or J < best[2]:
            best = (labels, centres, J)
    return best

def standardise(rows):
    n = len(rows)
    d = len(rows[0])
    #Means calculation
    means = [0] * d
    for r in rows:
        for c in range(d):
            means[c] += r[c]
    for c in range(d):
        means[c] = means[c] / n
    #Standard deviation calculation
    stds = [0] * d
    for r in rows:
        for c in range(d):
            stds[c] += (r[c] - means[c]) ** 2
    for c in range(d):
        stds[c] = (stds[c] / n) ** 0.5
    #z-score calculation
    out = []
    for r in rows:
        new_row = []
        for c in range(d):
            new_row.append((r[c] - means[c]) / stds[c])
        out.append(new_row)
    return out

