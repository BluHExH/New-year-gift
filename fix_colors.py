with open('hex_framework_complete.py', 'r') as f:
    content = f.read()

# Fix all color references
replacements = {
    '{green}': "{COLORS['green']}",
    '{yellow}': "{COLORS['yellow']}",
    '{red}': "{COLORS['red']}",
    '{cyan}': "{COLORS['cyan']}",
    '{magenta}': "{COLORS['magenta']}",
    '{white}': "{COLORS['white']}",
    '{reset}': "{COLORS['reset']}"
}

for old, new in replacements.items():
    content = content.replace(old, new)

with open('hex_framework_complete.py', 'w') as f:
    f.write(content)

print('Fixed all color references')