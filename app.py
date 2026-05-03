import streamlit as st
from services.user_service import (
    add_user,
    get_all_users,
    update_user,
    delete_user,
    search_users
)
from utils.validation import validate_user

st.title("User Management System")

menu = st.sidebar.radio(
    "Menu",
    ["Add User", "List of Users", "Update User", "Delete User", "Search User"]
)

# =========================
# ADD USER
# =========================
if menu == "Add User":

    st.subheader("Add User")

    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    birth_date = st.text_input("Birth Date")
    birth_place = st.text_input("Birth Place")
    phone = st.text_input("Phone")

    if st.button("Add"):
        user = {
            "first_name": first_name,
            "last_name": last_name,
            "birth_date": birth_date,
            "birth_place": birth_place,
            "phone": phone
        }

        errors = validate_user(user)

        if errors:
            for e in errors:
                st.error(e)
        else:
            add_user(user)
            st.success("User added")

# =========================
# LIST USERS
# =========================
elif menu == "List Users":

    st.subheader("List of Users")

    users = get_all_users()

    import pandas as pd
    df = pd.DataFrame(users)

    if "_id" in df.columns:
        df = df.drop(columns=["_id"])

    st.dataframe(df)

# =========================
# UPDATE USER
# =========================
elif menu == "Update User":

    st.subheader("Update User")

    users = get_all_users()

    user_options = {f"{u['first_name']} {u['last_name']}": u for u in users}

    selected = st.selectbox("Select user", list(user_options.keys()))

    user_data = user_options[selected]

    first_name = st.text_input("First Name", user_data["first_name"])
    last_name = st.text_input("Last Name", user_data["last_name"])
    birth_date = st.text_input("Birth Date", user_data["birth_date"])
    birth_place = st.text_input("Birth Place", user_data["birth_place"])
    phone = st.text_input("Phone", user_data["phone"])

    if st.button("Update"):

        updated_data = {
            "first_name": first_name,
            "last_name": last_name,
            "birth_date": birth_date,
            "birth_place": birth_place,
            "phone": phone
        }

        errors = validate_user(updated_data)

        if errors:
            for e in errors:
                st.error(e)
        else:
            update_user(str(user_data["_id"]), updated_data)
            st.success("User updated")

# =========================
# DELETE USER
# =========================
elif menu == "Delete User":

    st.subheader("Delete User")

    users = get_all_users()

    user_options = {f"{u['first_name']} {u['last_name']}": u for u in users}

    selected = st.selectbox("Select user", list(user_options.keys()))

    if st.button("Delete"):
        delete_user(str(user_options[selected]["_id"]))
        st.success("User deleted")

# =========================
# SEARCH USER
# =========================
elif menu == "Search User":

    st.subheader("Search User")

    query = st.text_input("Search")

    if query:
        results = search_users(query)
    else:
        results = get_all_users()

    import pandas as pd
    df = pd.DataFrame(results)

    if "_id" in df.columns:
        df = df.drop(columns=["_id"])

    st.dataframe(df)