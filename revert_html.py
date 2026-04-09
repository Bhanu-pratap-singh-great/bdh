"""
Script to revert: replace all st.html() calls back to st.markdown(..., unsafe_allow_html=True) in app.py.
"""

with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split('\n')
result_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    stripped = line.lstrip()
    
    if ('st.html("""' in stripped or 'st.html(f"""' in stripped):
        # This is a multi-line st.html block, find closing
        block_lines = [line]
        j = i + 1
        found_close = False
        while j < len(lines):
            block_lines.append(lines[j])
            stripped_j = lines[j].lstrip()
            if stripped_j.startswith('""")'):
                found_close = True
                break
            j += 1
        
        if found_close:
            # Replace st.html with st.markdown in opening line
            block_lines[0] = block_lines[0].replace('st.html(', 'st.markdown(')
            # Add unsafe_allow_html=True to closing line
            block_lines[-1] = block_lines[-1].replace('""")', '""", unsafe_allow_html=True)')
            result_lines.extend(block_lines)
            i = j + 1
            continue
        else:
            result_lines.append(line)
    elif 'st.html(f\'' in stripped or 'st.html(\'' in stripped:
        # Single-line st.html with single quotes
        line = line.replace('st.html(f\'', 'st.markdown(f\'')
        line = line.replace('st.html(\'', 'st.markdown(\'')
        # Add unsafe_allow_html=True before the closing paren
        # Find the last ) and add the param before it
        last_paren = line.rstrip().rfind(')')
        if last_paren >= 0:
            line = line[:last_paren] + ', unsafe_allow_html=True' + line[last_paren:]
        result_lines.append(line)
    else:
        result_lines.append(line)
    
    i += 1

content = '\n'.join(result_lines)

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done! Reverted all st.html() back to st.markdown(..., unsafe_allow_html=True)")

# Verify
with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()
print(f"st.html count: {content.count('st.html(')}")
print(f"unsafe_allow_html count: {content.count('unsafe_allow_html')}")
