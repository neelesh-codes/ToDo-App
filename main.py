import json
import os
import streamlit as st

TODO_FILE = "todo.json"


def load_todos():
    """Load todos from JSON file"""
    if os.path.exists(TODO_FILE):
        try:
            with open(TODO_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}


def save_todos(todo_dict):
    """Save todos to JSON file"""
    with open(TODO_FILE, 'w') as f:
        json.dump(todo_dict, f, indent=4)


def add_todo(todo_name, todo_dict, todo_number):
    """Add a new todo to the dictionary"""
    todo_dict[f"todo{todo_number}"] = todo_name
    save_todos(todo_dict)


def delete_todo(todo_key, todo_dict):
    """Delete a todo from the dictionary"""
    if todo_key in todo_dict:
        del todo_dict[todo_key]
        save_todos(todo_dict)
        return True
    return False


def get_next_todo_number(todo_dict):
    """Get the next available todo number"""
    if not todo_dict:
        return 1
    existing_numbers = []
    for key in todo_dict.keys():
        try:
            num = int(key.replace("todo", ""))
            existing_numbers.append(num)
        except ValueError:
            continue
    return max(existing_numbers) + 1 if existing_numbers else 1


st.set_page_config(page_title="My ToDo App", page_icon="✅", layout="wide")

st.title("✅ My ToDo Application")
st.markdown("---")

if 'todos' not in st.session_state:
    st.session_state.todos = load_todos()
else:
    st.session_state.todos = load_todos()

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📝 Add New Todo")
    with st.form("add_todo_form", clear_on_submit=True):
        new_todo = st.text_input("Enter your todo:", placeholder="e.g., Buy groceries")
        submit_button = st.form_submit_button("Add Todo")
        
        if submit_button and new_todo.strip():
            next_number = get_next_todo_number(st.session_state.todos)
            add_todo(new_todo.strip(), st.session_state.todos, next_number)
            st.success(f"✅ Added: {new_todo}")
            st.rerun()

with col2:
    st.subheader("📊 Statistics")
    st.metric("Total Todos", len(st.session_state.todos))
    remaining = max(0, 30 - len(st.session_state.todos))
    st.metric("Remaining Slots", f"{remaining}/30")

st.markdown("---")
st.subheader("📋 Your Todo List")

if st.session_state.todos:
    def safe_sort_key(key):
        try:
            return int(key.replace("todo", ""))
        except ValueError:
            return float('inf')
    
    todo_items = list(st.session_state.todos.items())
    sorted_items = sorted(todo_items, key=lambda item: safe_sort_key(item[0]))
    
    for key, value in sorted_items:
        col_task, col_action = st.columns([4, 1])
        
        with col_task:
            if safe_sort_key(key) == float('inf'):
                st.write(f"⚠️ **{key}:** {value} *(malformed key)*")
            else:
                st.write(f"**{key}:** {value}")
        
        with col_action:
            if st.button("🗑️ Delete", key=f"delete_{key}"):
                if delete_todo(key, st.session_state.todos):
                    st.success(f"✅ Deleted {key}")
                    st.rerun()
                else:
                    st.error(f"❌ Failed to delete {key}")
else:
    st.info("No todos yet! Add your first todo above.")

st.markdown("---")
st.caption("💾 All todos are automatically saved to todo.json")
