from django.shortcuts import render

def landing(request):
    return render(request, 'home.html')

def predict(request):
    if request.method == "POST":
        interest = request.POST.get('interest', '').lower()
        skills = request.POST.get('skills', '').lower()
        performance = int(request.POST.get('performance', 0))

        results = []
        
        # Software Engineer Logic
        if "coding" in interest or "python" in skills:
            results.append({
                "title": "Software Engineer",
                "work_info": "Developing web apps, fixing bugs, and writing clean code.",
                "extra_skills": "Version Control (Git), Cloud Basics (AWS), and Agile Methodologies."
            })
        
        # Data Scientist Logic [cite: 22]
        if "math" in interest or performance > 85:
            results.append({
                "title": "Data Scientist",
                "work_info": "Cleaning large datasets, building AI models, and creating data charts.",
                "extra_skills": "Deep Learning, SQL Databases, and Statistics."
            })
        
        # UI/UX Designer Logic
        if "design" in interest or "art" in interest:
            results.append({
                "title": "UI/UX Designer",
                "work_info": "Creating app layouts, conducting user research, and prototyping.",
                "extra_skills": "Figma, Color Theory, and User Psychology."
            })
        else:
            # Business Analyst Logic [cite: 22]
            results.append({
                "title": "Business Analyst",
                "work_info": "Analyzing business needs, writing reports, and improving processes.",
                "extra_skills": "Advanced Excel, Power BI, and Communication."
            })

        # Notice: 'name' and 'roll' are removed from here
        return render(request, 'result.html', {
            'results': results[:3]
        })
    
    return render(request, 'predict.html')