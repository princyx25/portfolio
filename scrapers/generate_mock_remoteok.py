import csv
import os

def generate_mock_remoteok():
    data = [
        {
            "Title": "Senior Frontend Developer",
            "Company": "TechCorp Inc.",
            "Location": "Remote",
            "Tags": "JavaScript, React, TypeScript"
        },
        {
            "Title": "Backend Engineer",
            "Company": "DataFlow Systems",
            "Location": "Remote",
            "Tags": "Python, Django, PostgreSQL"
        },
        {
            "Title": "Full Stack Developer",
            "Company": "StartupXYZ",
            "Location": "Remote (US/CA)",
            "Tags": "Node.js, React, MongoDB"
        },
        {
            "Title": "UI/UX Designer",
            "Company": "DesignHub",
            "Location": "Remote (EU)",
            "Tags": "Figma, Design Systems, UX Research"
        },
        {
            "Title": "DevOps Engineer",
            "Company": "CloudNative",
            "Location": "Remote",
            "Tags": "AWS, Kubernetes, Docker"
        },
        {
            "Title": "Data Scientist",
            "Company": "ML Works",
            "Location": "Remote",
            "Tags": "Python, Machine Learning, SQL"
        },
        {
            "Title": "Product Manager",
            "Company": "AppVenture",
            "Location": "Remote",
            "Tags": "Product Strategy, Agile, Scrum"
        },
        {
            "Title": "Mobile Developer (iOS)",
            "Company": "AppFactory",
            "Location": "Remote",
            "Tags": "Swift, iOS, Mobile Apps"
        },
        {
            "Title": "Security Engineer",
            "Company": "CyberGuard",
            "Location": "Remote",
            "Tags": "Security, Penetration Testing, Cloud"
        },
        {
            "Title": "Technical Writer",
            "Company": "DocGenius",
            "Location": "Remote",
            "Tags": "Technical Writing, Documentation, API Docs"
        }
    ]
    
    csv_path = os.path.join("static", "datasets", "remoteok_jobs.csv")
    
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Title", "Company", "Location", "Tags"])
        writer.writeheader()
        writer.writerows(data)
    
    print("Mock RemoteOK data generated! Rows saved:", len(data))

if __name__ == "__main__":
    generate_mock_remoteok()
