from db.mongo import get_db
from bson import ObjectId

def add_user(user):
    db = get_db()
    users = db["users"]
    return users.insert_one(user)


def get_all_users():
    db = get_db()
    users = db["users"]
    return list(users.find())


def update_user(user_id, new_data):
    db = get_db()
    users = db["users"]

    result = users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": new_data}
    )

    return result.modified_count


def delete_user(user_id):
    db = get_db()
    users = db["users"]

    result = users.delete_one(
        {"_id": ObjectId(user_id)}
    )

    return result.deleted_count


def search_users(query):
    db = get_db()
    users = db["users"]

    result = users.find({
        "$or": [
            {"first_name": {"$regex": query, "$options": "i"}},
            {"last_name": {"$regex": query, "$options": "i"}},
            {"phone": {"$regex": query, "$options": "i"}},
            {"birth_place": {"$regex": query, "$options": "i"}}
        ]
    })

    return list(result)
