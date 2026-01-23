import sys
from itertools import combinations, product

def read_input_file(filename):
    vegetable_list = []
    dish_list = []
    with open(filename, 'r', encoding='utf-8') as f:
        # 1. Anzahl n der Gemüsesorten
        num_vegetables = int(f.readline().strip())
        # 2. n Zeilen mit Gemüsesorten
        for i in range(num_vegetables):
            veg_name = f.readline().strip()
            vegetable_list.append(veg_name)
        # 3. Anzahl m der Gerichte
        num_dishes = int(f.readline().strip())
        # 4. m Zeilen mit Gerichten
        for i in range(num_dishes):
            line = f.readline().strip()
            parts = line.split()
            dish_list.append(parts)
    return vegetable_list, dish_list

def can_cook_dish(dish, month_vegetables):
    return all(ingredient in month_vegetables for ingredient in dish)

def evaluate_plan(plan, all_dishes):
    cookable_dishes = set()
    
    for month_idx in range(12):
        month_vegetables = plan[month_idx]
        for dish_idx, dish in enumerate(all_dishes):
            if can_cook_dish(dish, month_vegetables):
                cookable_dishes.add(dish_idx)
    
    return len(cookable_dishes)

def create_plan_from_cycles(cycle_assignment):
    plan = []
    
    # Zyklen verteilen sich über 12 Monate (4 Zyklen à 3 Monate)
    for month in range(12):
        cycle_idx = month // 3 # 0 bis 3
        vegetables = set(cycle_assignment[cycle_idx])
        plan.append(vegetables)
    
    return plan

def optimize_planting(all_vegetables, all_dishes):
    
    best_plan = None
    best_score = 0
    
    possible_cycle_choices = list(combinations(all_vegetables, 3))
    
    max_iterations = 50000
    iterations = 0

    for cycle_config in product(possible_cycle_choices, repeat=4):
        iterations += 1
        if iterations > max_iterations:
            break
            
        plan = create_plan_from_cycles(cycle_config)
        score = evaluate_plan(plan, all_dishes)
        
        if score > best_score:
            best_score = score
            best_plan = (cycle_config, plan)
    
    return best_plan, best_score

def print_solution(cycle_config, plan, all_dishes, score):
    print("\n" + "="*60)
    print("OPTIMALER ANBAUPLAN")
    print("="*60)
    
    print("\n--- Zyklenplan (4 Zyklen à 3 Monate) ---")
    cycle_names = ["Zyklus 1 (Monate 1-3)", "Zyklus 2 (Monate 4-6)", 
                   "Zyklus 3 (Monate 7-9)", "Zyklus 4 (Monate 10-12)"]
    
    for i, cycle in enumerate(cycle_config):
        print(f"\n{cycle_names[i]}:")
        for j, veg in enumerate(cycle, 1):
            print(f"  Anlage {j}: {veg}")
    
    print("\n--- Monatsübersicht ---")
    month_names = ["Januar", "Februar", "März", "April", "Mai", "Juni",
                   "Juli", "August", "September", "Oktober", "November", "Dezember"]
    
    for month_idx, vegetables in enumerate(plan):
        print(f"\n{month_names[month_idx]}: {', '.join(sorted(vegetables))}")
        
        cookable = []
        for dish in all_dishes:
            if can_cook_dish(dish, vegetables):
                cookable.append(' + '.join(dish))
        
        if cookable:
            print(f"  → Kochbar: {'; '.join(cookable)}")
    
    print("\n" + "="*60)
    print(f"ERGEBNIS: {score} von {len(all_dishes)} Gerichten können gekocht werden")
    print("="*60)
    
    cookable_dishes = set()
    for month_vegetables in plan:
        for dish_idx, dish in enumerate(all_dishes):
            if can_cook_dish(dish, month_vegetables):
                cookable_dishes.add(dish_idx)
    
    print("\nKochbare Gerichte:")
    for idx in sorted(cookable_dishes):
        dish = all_dishes[idx]
        print(f"  ✓ {' + '.join(dish)}")

if __name__ == "__main__":

    if len(sys.argv) > 1:
        input_filename = sys.argv[1]
    else:
        input_filename = "bauern0.txt" # Ändern Sie hier den Dateinamen.
    
    # Lese die Eingabedatei
    all_vegetables, all_dishes = read_input_file(input_filename)
    
    # Einfache Ausgabe der eingelesenen Daten
    print("\n--- Eingelesene Daten ---")
    print(f"\n{len(all_vegetables)} Verfügbare Gemüsesorten:")
    for i, veg in enumerate(all_vegetables):
        print(f"  {i+1}. {veg}")
    
    print(f"\n{len(all_dishes)} Gewünschte Gerichte:")
    for i, dish in enumerate(all_dishes):
        print(f"  {i+1}. {', '.join(dish)}")
    

    (cycle_config, plan), score = optimize_planting(all_vegetables, all_dishes)
    
    # Ausgabe der Lösung
    print_solution(cycle_config, plan, all_dishes, score)