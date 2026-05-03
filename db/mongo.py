from pymongo import MongoClient

def get_db():
    client = MongoClient("mongodb+srv://djkhradlane_db_user:muJF55KsTOKB8gcY@cluster0.m3wafiw.mongodb.net/?appName=Cluster0")
    db = client["user_management"]
    return db