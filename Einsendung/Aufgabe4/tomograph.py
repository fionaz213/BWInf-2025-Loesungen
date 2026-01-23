import sys
from itertools import combinations

MAX_SOLUTIONS = 2000


def blue_index(r, c):
    return r + c

def yellow_index(r, c, n):
    return c - r + (n - 1)

def read_input(path):
    with open(path, 'r', encoding='utf-8') as f:
        parts = []
        for line in f:
            line = line.strip()
            if line == '':
                continue
            parts.append(line)
    if not parts:
        raise ValueError("Leere Eingabedatei.")
    # erste Zeile: n
    n = int(parts[0].split()[0])
    if len(parts) < 5:
        raise ValueError("Eingabe hat zu wenige Zeilen; es werden 5 Zeilen erwartet (n, cols, rows, blue diags, yellow diags).")

    def parse_numbers(s):
        return [int(x) for x in s.split()]
    cols = parse_numbers(parts[1])
    rows = parse_numbers(parts[2])
    blue = parse_numbers(parts[3])
    yellow = parse_numbers(parts[4])
    if len(cols) != n:
        raise ValueError(f"Erwartet {n} Spaltenzahlen, gefunden {len(cols)}.")
    if len(rows) != n:
        raise ValueError(f"Erwartet {n} Zeilenzahlen, gefunden {len(rows)}.")
    if len(blue) != 2 * n - 1:
        raise ValueError(f"Erwartet {2*n-1} blaue diagonale Summen, gefunden {len(blue)}.")
    if len(yellow) != 2 * n - 1:
        raise ValueError(f"Erwartet {2*n-1} gelbe diagonale Summen, gefunden {len(yellow)}.")
    return n, cols, rows, blue, yellow

def all_row_masks_of_length_with_k(n, k):

    if k < 0 or k > n:
        return []
    masks = []
  
    for ones in combinations(range(n), k):
        m = 0
        for j in ones:
            m |= (1 << (n - 1 - j)) 
        masks.append(m)
    return masks

def bit_at(mask, n, j):
    return (mask >> (n - 1 - j)) & 1

def solve_tomography(n, cols_req, rows_req, blue_req, yellow_req):
   
    row_options = [all_row_masks_of_length_with_k(n, rows_req[i]) for i in range(n)]

    cols_left_init = list(cols_req)
    blue_left_init = list(blue_req)
    yellow_left_init = list(yellow_req)

    solutions = []

    def dfs(r, cols_left, blue_left, yellow_left, partial_rows):

        if len(solutions) >= MAX_SOLUTIONS:
            return
        if r == n:
         
            if all(x == 0 for x in cols_left) and all(x == 0 for x in blue_left) and all(x == 0 for x in yellow_left):
               
                mat = [[bit_at(mask, n, j) for j in range(n)] for mask in partial_rows]
                solutions.append(mat)
            return
  
        for mask in row_options[r]:
            
            ok = True
         
            new_cols = cols_left[:]  
            new_blue = blue_left[:]
            new_yellow = yellow_left[:]
            for j in range(n):
                b = bit_at(mask, n, j)
                if b:
                    new_cols[j] -= 1
                    if new_cols[j] < 0:
                        ok = False
                        break
                    bi = blue_index(r, j)
                    yi = yellow_index(r, j, n)
                    new_blue[bi] -= 1
                    new_yellow[yi] -= 1
                    if new_blue[bi] < 0 or new_yellow[yi] < 0:
                        ok = False
                        break
            if not ok:
                continue
          
            remaining_row_slots = sum(rows_req[r+1:])  
            if sum(new_cols) != remaining_row_slots:
                
                continue
           
            if sum(new_blue) != sum(rows_req[r+1:]):
               
                continue
            if sum(new_yellow) != sum(rows_req[r+1:]):
                continue

          
            partial_rows.append(mask)
            dfs(r+1, new_cols, new_blue, new_yellow, partial_rows)
            partial_rows.pop()
            if len(solutions) >= MAX_SOLUTIONS:
                return

 
    total_by_rows = sum(rows_req)
    total_by_cols = sum(cols_req)
    total_by_blue = sum(blue_req)
    total_by_yellow = sum(yellow_req)
    if not (total_by_rows == total_by_cols == total_by_blue == total_by_yellow):
       
        return []

    dfs(0, cols_left_init, blue_left_init, yellow_left_init, [])
    return solutions


def summarize_and_print(solutions):
    if len(solutions) == 0:
        print("KEINE LÖSUNG")
        return
    n = len(solutions[0])
    if len(solutions) == 1:
        print("EINDEUTIGE LÖSUNG (■ = gefüllt, □ = leer):")
        for r in range(n):
            print(' '.join('■' if solutions[0][r][c] == 1 else '□' for c in range(n)))
        return
   
    print(f"MEHRDEUTIGE LÖSUNG: {len(solutions)} Lösungen gefunden (Zellen mit '?' variieren zwischen Lösungen).")

    out = [['?' for _ in range(n)] for __ in range(n)]
    for r in range(n):
        for c in range(n):
            vals = {sol[r][c] for sol in solutions}
            if len(vals) == 1:
                val = next(iter(vals))
                out[r][c] = '■' if val == 1 else '□'
            else:
                out[r][c] = '?'
    for r in range(n):
        print(' '.join(out[r]))

def main():
    if len(sys.argv) != 2:
        print("Verwendung: python3 tomograph.py input.txt")
        return
    path = sys.argv[1]
    try:
        n, cols, rows, blue, yellow = read_input(path)
    except Exception as e:
        print("Fehler beim Einlesen:", e)
        return
    sols = solve_tomography(n, cols, rows, blue, yellow)

    summarize_and_print(sols)
  
    if sols and len(sols) >= MAX_SOLUTIONS:
        print(f"Hinweis: Suche bei {MAX_SOLUTIONS} Lösungen abgebrochen. Es können mehr Lösungen existieren.")

if __name__ == "__main__":
    main()
