from collections import deque

def read_input(file_name):
    with open(file_name, "r") as file:
        m = int(file.readline().strip())
        n = int(file.readline().strip())
        available_figures = []
        for _ in range(n):
            name, duration, permutation = file.readline().split()
            available_figures.append((name, int(duration), permutation))
    return m, available_figures

def precompute_perm_function(available_figures):
    perm_functions = {}
    for name, dur, perm in available_figures:
        mapping = tuple(ord(c) - 65 for c in perm)
        perm_functions[name] = mapping
    return perm_functions

def apply_cached_permutation(position, mapping):
    return tuple(position[i] for i in mapping)

def find_cycles(available_figures, perm_functions, start_tuple, max_time):
    cycles = []
    visited = {start_tuple: (0, [])}
    queue = deque([(0, start_tuple, [])])
    
    while queue:
        t, pos, seq = queue.popleft()
        
        for name, dur, _perm in available_figures:
            nt = t + dur
            if nt > max_time:
                continue
            
            mapping = perm_functions[name]
            newpos = apply_cached_permutation(pos, mapping)
            new_seq = seq + [name]
            
            if newpos == start_tuple and nt > 0:
                cycles.append((nt, new_seq))
                continue
            
            if newpos not in visited or visited[newpos][0] > nt:
                visited[newpos] = (nt, new_seq)
                queue.append((nt, newpos, new_seq))
    
    return cycles

def find_sequences_returning_to_start(m, available_figures, start_position):
    perm_functions = precompute_perm_function(available_figures)
    start_tuple = tuple(ord(c) - 65 for c in start_position)
    
    cycles = find_cycles(available_figures, perm_functions, start_tuple, min(m, 20))
    
    if not cycles:
        print("Keine Zyklen gefunden!")
        return None
    
    print(f"{len(cycles)} Zyklen gefunden")
    for duration, seq in sorted(cycles):
        print(f"  Dauer {duration}: {' -> '.join(seq)}")
    
    dp = {0: []}
    
    for t in range(m + 1):
        if t not in dp:
            continue
        
        for cycle_dur, cycle_seq in cycles:
            nt = t + cycle_dur
            if nt <= m and nt not in dp:
                dp[nt] = dp[t] + cycle_seq
    
    return dp.get(m, None)

#Ändern Sie hier den Dateinamen.
m, available_figures = read_input("choreo01.txt")
start_position = "ABCDEFGHIJKLMNOP"
solution = find_sequences_returning_to_start(m, available_figures, start_position)

if solution:
    print("Gefundene Kombination:", ", ".join(solution))
else:
    print("Keine Kombination gefunden, die zum Start zurückkehrt.")