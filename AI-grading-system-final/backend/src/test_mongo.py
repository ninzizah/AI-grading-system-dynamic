from dotenv import load_dotenv
load_dotenv()

from database.mongodb import init_db, get_grading_results_collection

# Step 1: Initialize the database connection
init_db()

# Step 2: Get the grading_results collection
grading_results = get_grading_results_collection()

# Step 3: Insert a sample document
sample_doc = {
    "student_name": "John Doe",
    "subject": "Mathematics",
    "score": 95,
    "graded_by": "AI",
    "comments": "Excellent work!",
}

insert_result = grading_results.insert_one(sample_doc)
print(f"✅ Inserted document with ID: {insert_result.inserted_id}")

# Step 4: Retrieve and print all documents in the collection
all_docs = list(grading_results.find())
print("📄 Current grading_results collection:")
for doc in all_docs:
    print(doc)
