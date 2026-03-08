import os
import shutil

html_files = [
    "landing", "dashboard", "login", "register", "error_404",
    "admin_analytics", "profile_settings", "content_detail", 
    "onboarding", "trending"
]

templates_dir = "templates"

for base_name in html_files:
    src = os.path.join(templates_dir, f"{base_name}_raw.html")
    dst = os.path.join(templates_dir, f"{base_name}.html")
    if os.path.exists(src):
        with open(src, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # We can add {% load static %} just in case, or directly save.
        # Direct save preserves 100% pixel perfection.
        with open(dst, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created {dst}")

print("Template migration complete.")
