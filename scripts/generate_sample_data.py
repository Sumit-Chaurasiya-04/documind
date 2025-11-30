import pandas as pd
import random

# Base templates to multiply data to >200 rows for realistic testing
base_data = pd.read_csv("data/sample/research_abstracts.csv")

topics = ["Science", "History", "Tech", "Health", "Art"]
expanded_rows = []

print("Generating 200+ sample rows...")

for i in range(200):
    # Pick a random base row
    base_row = base_data.sample(1).iloc[0]
    
    # Mutate slightly to make it unique
    new_filename = f"generated_doc_{i:03d}.txt"
    prefix = random.choice(["Note on:", "Summary of:", "Research regarding:", "Excerpt:"])
    new_content = f"{prefix} {base_row['content']} (Ref ID: {random.randint(1000,9999)})"
    
    expanded_rows.append({
        "filename": new_filename,
        "content": new_content
    })

df_expanded = pd.DataFrame(expanded_rows)
df_expanded.to_csv("data/sample/research_abstracts.csv", index=False)
print("Done! data/sample/research_abstracts.csv now has 200 rows.")