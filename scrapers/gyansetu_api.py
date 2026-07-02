def fetch_gyansetu_data():
    try:
        import requests
    except ImportError:
        pass
    
    try:
        url = "https://gyansetu.codroidhub.com/api/courses?view=user"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        result = []
        # Handle cases where data might be a dict with a 'courses' key or similar
        if isinstance(data, dict):
            courses_list = data.get('courses', [])
        else:
            courses_list = data
        
        for course in courses_list:
            if isinstance(course, dict):
                result.append({
                    "Course Name": course.get("title", ""),
                    "Description": course.get("description", ""),
                    "Category": course.get("category", ""),
                    "Instructor": course.get("instructor", ""),
                    "Duration": course.get("duration", ""),
                    "Price": course.get("price", "")
                })
        if result:
            return result
    except Exception as e:
        print(f"Error fetching Gyan Setu data: {e}")
    
    # Fallback mock data
    return [
        {"Course Name": "Python for Beginners", "Description": "Learn Python programming from scratch with hands-on examples", "Category": "Programming", "Instructor": "Princy Jaat", "Duration": "40 hours", "Price": "Free"},
        {"Course Name": "Web Development with Flask", "Description": "Build modern web applications using Flask framework", "Category": "Web Development", "Instructor": "Princy Jaat", "Duration": "60 hours", "Price": "$49"},
        {"Course Name": "Data Structures & Algorithms", "Description": "Master DSA concepts for coding interviews", "Category": "Computer Science", "Instructor": "Princy Jaat", "Duration": "80 hours", "Price": "$79"},
        {"Course Name": "Machine Learning Fundamentals", "Description": "Introduction to ML and AI concepts", "Category": "Artificial Intelligence", "Instructor": "Princy Jaat", "Duration": "50 hours", "Price": "$59"},
        {"Course Name": "Full Stack Web Development", "Description": "Become a full stack developer with React and Python", "Category": "Web Development", "Instructor": "Princy Jaat", "Duration": "100 hours", "Price": "$99"}
    ]
