"""
Script to replace all st.markdown(..., unsafe_allow_html=True) calls
with st.html(...) in app.py for Streamlit 1.56+ compatibility.
"""
import re

with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern 1: Multi-line st.markdown(""" ... """, unsafe_allow_html=True)
# Replace with st.html(""" ... """)
content = content.replace(', unsafe_allow_html=True)', ')')

# Pattern 2: Replace st.markdown( with st.html( for HTML content calls
# We need to be selective - only replace calls that had unsafe_allow_html
# Since we already removed the unsafe_allow_html part, we need a different approach

# Let's re-read and do it properly
with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all st.markdown(..., unsafe_allow_html=True) with st.html(...)
# This handles both single-line and multi-line cases

# First, handle the f-string versions: st.markdown(f'...', unsafe_allow_html=True)
content = re.sub(
    r"st\.markdown\(f'([^']*)',\s*unsafe_allow_html=True\)",
    r"st.html(f'\1')",
    content
)

# Handle: st.markdown(f"""...""", unsafe_allow_html=True)  
# and: st.markdown("""...""", unsafe_allow_html=True)
# These are multi-line, so we need a different approach

lines = content.split('\n')
result_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    
    # Check if this line starts a st.markdown( with a triple-quoted string
    stripped = line.lstrip()
    
    if 'unsafe_allow_html=True' in line:
        # This line contains the closing - replace it
        line = line.replace(', unsafe_allow_html=True)', ')')
        # Also replace st.markdown with st.html if on same line
        if 'st.markdown(' in line:
            line = line.replace('st.markdown(', 'st.html(')
        result_lines.append(line)
    elif ('st.markdown("""' in stripped or 'st.markdown(f"""' in stripped):
        # Check if this is a multi-line block that ends with unsafe_allow_html=True
        # Look ahead to find the closing
        block_lines = [line]
        j = i + 1
        found_unsafe = False
        while j < len(lines):
            block_lines.append(lines[j])
            if 'unsafe_allow_html=True' in lines[j]:
                found_unsafe = True
                break
            j += 1
        
        if found_unsafe:
            # Replace st.markdown with st.html in the opening line
            block_lines[0] = block_lines[0].replace('st.markdown(', 'st.html(')
            # Remove unsafe_allow_html=True from the closing line
            block_lines[-1] = block_lines[-1].replace(', unsafe_allow_html=True)', ')')
            result_lines.extend(block_lines)
            i = j + 1
            continue
        else:
            result_lines.append(line)
    else:
        result_lines.append(line)
    
    i += 1

content = '\n'.join(result_lines)

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done! Replaced all st.markdown(..., unsafe_allow_html=True) with st.html(...)")
