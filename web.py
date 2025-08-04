import streamlit as st
import functionutil

todos = functionutil.get_todos()

def add_todo():
    new_todo = st.session_state["new_todo"] + "\n"
    todos.append(new_todo)
    functionutil.write_todos(todos)
    st.session_state["new_todo"] = ""

st.title("TODO Application")
st.subheader("This is my todo application")
st.write("This app is to increase your productivity")

for index, todo in enumerate(todos):
    checkbox  = st.checkbox(todo,key=todo)
    if checkbox:
        todos.pop(index)
        functionutil.write_todos(todos)
        del st.session_state[todo]
        st.rerun()


st.text_input(label="",placeholder="Add New todo...",on_change=add_todo, key="new_todo")