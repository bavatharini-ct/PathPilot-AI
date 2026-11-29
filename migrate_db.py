
import sqlite3
from config import Config

database_path = Config.SQLALCHEMY_DATABASE_URI.replace("sqlite:///", "")

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

# Add any missing student profile columns
new_columns = {
    "study_status": "VARCHAR(50)",
    "study_start_year": "INTEGER",
    "graduation_year": "INTEGER",
    "career_motivation": "TEXT",
    "experience_type": "VARCHAR(50)",
    "experience_details": "TEXT",
    "learning_preference": "VARCHAR(100)"
}

cursor.execute("PRAGMA table_info(student_profiles)")
existing_columns = {
    column[1] for column in cursor.fetchall()
}

for column_name, column_type in new_columns.items():
    if column_name not in existing_columns:
        cursor.execute(
            f"ALTER TABLE student_profiles ADD COLUMN {column_name} {column_type}"
        )
        print(f"Added profile column: {column_name}")
    else:
        print(f"Already exists: {column_name}")


# Create learning roadmaps table
cursor.execute("""
CREATE TABLE IF NOT EXISTS learning_roadmaps (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    career_id VARCHAR(100) NOT NULL,
    career_title VARCHAR(150) NOT NULL,
    overview TEXT,
    duration VARCHAR(50),
    weekly_hours VARCHAR(100),
    created_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

print("Learning roadmaps table ready.")


# Create roadmap tasks table
cursor.execute("""
CREATE TABLE IF NOT EXISTS roadmap_tasks (
    id INTEGER PRIMARY KEY,
    roadmap_id INTEGER NOT NULL,
    phase_number INTEGER NOT NULL,
    phase_title VARCHAR(200) NOT NULL,
    weeks VARCHAR(50),
    learning_goal TEXT,
    task_title VARCHAR(250) NOT NULL,
    task_description TEXT,
    project TEXT,
    is_completed BOOLEAN NOT NULL DEFAULT 0,
    completed_at DATETIME,
    FOREIGN KEY (roadmap_id)
        REFERENCES learning_roadmaps(id)
)
""")

print("Roadmap tasks table ready.")

connection.commit()
connection.close()

print("\nPathPilot database migration completed successfully!")
