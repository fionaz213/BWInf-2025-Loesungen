import matplotlib.pyplot as plt

def parse_tree(s):
    assert s[0] == '(' and s[-1] == ')'
    s = s[1:-1]
    children = []
    i = 0
    while i < len(s):
        if s[i] == '(':
            depth = 1
            j = i + 1
            while j < len(s) and depth > 0:
                if s[j] == '(':
                    depth += 1
                elif s[j] == ')':
                    depth -= 1
                j += 1
            children.append(parse_tree(s[i:j]))
            i = j
        else:
            i += 1
    return children

def compute_positions(root, x=0, y=0, dx=1.5):
    if not root:
        return {id(root): (x, y)}, 1
    
    positions = {}
    total_width = 0
    child_x_positions = []

    for child in root:
        child_pos, child_width = compute_positions(child, x + total_width * dx, y - 1, dx)
        positions.update(child_pos)
        child_root_x = child_pos[id(child)][0]
        child_x_positions.append(child_root_x)
        total_width += child_width

    if child_x_positions:
        root_x = (child_x_positions[0] + child_x_positions[-1]) / 2
    else:
        root_x = x

    positions[id(root)] = (root_x, y)
    return positions, total_width

def flip_tree_vertically(positions):
    if not positions:
        return positions
    
    max_y = max(y for x, y in positions.values())
    flipped_positions = {}
    for node_id, (x, y) in positions.items():
        flipped_positions[node_id] = (x, max_y - y)
    return flipped_positions

def reverse_tree(root):
    if not root:
        return root
    reversed_root = [reverse_tree(child) for child in reversed(root)]
    return reversed_root

def number_of_leaves(tree_list):
    return [tree.count('()') for tree in tree_list]

tree = str(input())
substring = tree[1:-1]
bracket_count = 0
child_start = 0
stack = []

for i, char in enumerate(substring):
    if char == '(':
        bracket_count += 1
    elif char == ')':
        bracket_count -= 1

    if bracket_count == 0 and char == ')':
        child_end = i + 1
        child_string = substring[child_start:child_end]
        stack.append(child_string)
        child_start = child_end

inverse_stack = stack[::-1]

original_root = parse_tree(tree)

is_drehfreudig = number_of_leaves(inverse_stack) == number_of_leaves(stack)

if is_drehfreudig:
    print('Drehfreudig.')
    
    fig, ax = plt.subplots(figsize=(12, 8))

    original_flipped = parse_tree(tree)
    pos_original, _ = compute_positions(original_flipped)
    pos_original = flip_tree_vertically(pos_original)

    reversed_root = reverse_tree(original_root)
    pos_reversed, _ = compute_positions(reversed_root)

    min_y_reversed = min(y for x, y in pos_reversed.values())
    max_y_original = max(y for x, y in pos_original.values())
    y_shift = max_y_original - min_y_reversed + 0.5

    pos_reversed = {node_id: (x, y + y_shift) for node_id, (x, y) in pos_reversed.items()}

    def draw_full_tree(ax, root, pos, color):
        def draw_edges(node):
            x0, y0 = pos[id(node)]
            for child in node:
                x1, y1 = pos[id(child)]
                ax.plot([x0, x1], [y0, y1], color=color, lw=2, alpha=0.7)
                draw_edges(child)
        
        draw_edges(root)
        for node_id, (x, y) in pos.items():
            ax.plot(x, y, 'o', markersize=8, color=color, alpha=0.7)

    draw_full_tree(ax, original_flipped, pos_original, 'blue')

    draw_full_tree(ax, reversed_root, pos_reversed, 'red')

    ax.set_aspect('equal')
    ax.axis('off')
    plt.tight_layout()
    plt.show()
else:
    print('Nicht drehfreudig.')