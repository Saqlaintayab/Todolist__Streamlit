import streamlit as st
import json
from datetime import datetime

# Initialize session state for todos if it doesn't exist
if 'todos' not in st.session_state:
    st.session_state.todos = []

# Set page title
st.title('📝 Simple Todo List App')

# Input for new todo
new_todo = st.text_input('Add a new todo')
if st.button('Add Todo'):

    if new_todo:
        # Add new todo with timestamp
        todo_item = {
            'text': new_todo,
            'done': False,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        st.session_state.todos.append(todo_item)
        st.success('Todo added successfully!')
    else:
        st.error('Please enter a todo item')

# Display todos
if st.session_state.todos:
    st.write('### Your Todos:')
    for idx, todo in enumerate(st.session_state.todos):
        col1, col2, col3 = st.columns([3, 1, 1])

        with col1:
            # Strikethrough text if todo is done
            text = todo['text']
            if todo['done']:
                text = f'~~{text}~~'
            st.markdown(text)

        with col2:
            if st.button('Done' if not todo['done'] else 'Undo', key=f'done_{idx}'):
                st.session_state.todos[idx]['done'] = not todo['done']
                st.rerun()

        with col3:
            if st.button('Delete', key=f'delete_{idx}'):
                st.session_state.todos.pop(idx)
                st.rerun()

else:
    st.info('No todos yet. Add your first todo above!')