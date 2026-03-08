import urllib.request
import os

urls = {
    "landing": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzk1YTMyNWE1MDUwNTQ1MzliMDlmNTdlZWJkMTU3OTQwEgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "dashboard": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzE3MzliZDNiMWYxNDQzYWViM2NhMmM3NjExMTgyNjE1EgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "login": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzdiMDBiNDk3NGNhOTQ1NDhhMWE5OTc1Y2M3MDE3OWQ2EgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "register": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sX2E3ZWI4NmEwYjU5ZjRjMzlhOGE2OGVmOGI5ZjEyZWNjEgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "error_404": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sX2FlNTE4Y2Y0MWViZDRjMTJhMTc0NGZjMjE0YTJkYjM3EgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "admin_analytics": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzFiYWIxMzZhYTE3NDQ0YzU4ZGU5YmUyOTk5NDU4NTE5EgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "profile_settings": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sX2U0MTdhOGZlNGM4YTQ5ODA5ZDJmNWE1OWNjOTVhYWNiEgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "content_detail": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzIyOGQxNWYwZGY5NDQ3ZjY5YTk4YzkwOTY3ZmE3ZTU4EgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "onboarding": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzE0MDcxMTFjYjIzNjRlZDRhOTMxMGYyNTlkNmZmYWU1EgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086",
    "trending": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzgxNmRmYzdmOTE1MzQzZTliN2UyOGJlMjBjOWE2ZjI1EgsSBxCKq5-P0gUYAZIBIwoKcHJvamVjdF9pZBIVQhM1NzUwODYwNjY1NDQ1MDkxMTgx&filename=&opi=89354086"
}

os.makedirs('templates', exist_ok=True)

for name, url in urls.items():
    print(f"Downloading {name}.html...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        with open(f"templates/{name}_raw.html", 'wb') as f:
            f.write(response.read())

print("Done downloading HTML files.")
