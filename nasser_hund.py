import math

def distance(p1, p2):

    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def point_to_segment(point, seg_start, seg_end):
    
    px, py = point
    x1, y1 = seg_start
    x2, y2 = seg_end
    
    dx = x2 - x1
    dy = y2 - y1
    
    if dx == 0 and dy == 0:
        return distance(point, seg_start)
    
    t = max(0, min(1, ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)))
    
    closest = (x1 + t * dx, y1 + t * dy)
    return distance(point, closest)

def segment_to_segment(seg1_start, seg1_end, seg2_start, seg2_end):

    d1 = point_to_segment(seg1_start, seg2_start, seg2_end)
    d2 = point_to_segment(seg1_end, seg2_start, seg2_end)
    d3 = point_to_segment(seg2_start, seg1_start, seg1_end)
    d4 = point_to_segment(seg2_end, seg1_start, seg1_end)
    return min(d1, d2, d3, d4)

def path_to_lake(path, lake):

    path_start = (path[0], path[1])
    path_end = (path[2], path[3])
    
    min_dist = float('inf')
    
    for i in range(len(lake)):
        lake_start = lake[i]
        lake_end = lake[(i + 1) % len(lake)]
        
        dist = segment_to_segment(path_start, path_end, lake_start, lake_end)
        min_dist = min(min_dist, dist)
    
    return min_dist

#Ändern Sie hier den Dateinamen.
lines = open('hund06.txt').read().strip().split('\n')
idx = 0

num_paths = int(lines[idx])
idx += 1
paths = []
for _ in range(num_paths):
    paths.append(list(map(int, lines[idx].split())))
    idx += 1

num_lakes = int(lines[idx])
idx += 1
lakes = []
for _ in range(num_lakes):
    num_vertices = int(lines[idx])
    idx += 1
    lake = []
    for _ in range(num_vertices):
        x, y = map(int, lines[idx].split())
        lake.append((x, y))
        idx += 1
    lakes.append(lake)

optimal = float('inf')

for path in paths:
    for lake in lakes:
        dist = path_to_lake(path, lake)
        optimal = min(optimal, dist)

print(f"Optimale Leinenlänge: {optimal:.2f}")