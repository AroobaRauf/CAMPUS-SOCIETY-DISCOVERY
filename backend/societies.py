def get_all_societies():
    societies = [
        {
            "id": 1,
            "name": "ACM Student Chapter",
            "focus": "Coding, Algorithms, Hackathons",
            "image": "acm.uet.jpeg"
        },
        {
            "id": 2,
            "name": "UET Debating Society",
            "focus": "Public Speaking, Diplomacy",
            "image": "debating.uet.jpeg"
        },
        {
            "id": 3,
            "name": "Media & Arts Club",
            "focus": "Photography, Design",
            "image": "media.uet.jpeg"
        },
        {
            "id": 4,
            "name": "GDGOC UET",
            "focus": "Networking, Innovation",
            "image": "gdgoc.uet.jpeg"
        },
        {
            "id": 5,
            "name": "UET Science Society",
            "focus": "Research, Community Building",
            "image": "uet science society.jpeg"
        },
        {
            "id": 6,
            "name": "Mechatronics Club",
            "focus": "Robotics, Electronics",
            "image": "mech.uet.jpeg"
        }
    ]
    return societies

def get_all_societies():
    return [
        {
            "id": 1,
            "name": "ACM Student Chapter",
            "focus": "Coding, Algorithms, Hackathons",
            "tagline": "Building the next generation of software engineers.",
            "about": "International student chapter of ACM focusing on professional and personal development.",
            "skills": ["Problem Solving", "Algorithm Design", "Team Collaboration", "Python / C++"],
            "image": "acm.uet.jpeg"
        },
        {
            "id": 2,
            "name": "UET Debating Society",
            "focus": "Public Speaking, Diplomacy",
            "tagline": "For those who dare to spark",
            "about": "Build tolerance, challenge assumptions, and promote positive discourse.",
            "skills": ["Public Speaking", "Confidence Building", "Communication", "Team Collaboration"],
            "image": "debating.uet.jpeg"
        },
        {
            "id": 3,
            "name": "Media & Arts Club",
            "focus": "Photography, Design",
            "tagline": "For the people in charge of change",
            "about": "Platform for creativity in photography, videography, and design.",
            "skills": ["Creativity", "Design", "Media Production", "Communication"],
            "image": "media.uet.jpeg"
        },
        {
            "id": 4,
            "name": "GDGOC UET Lahore",
            "focus": "Networking, Innovation",
            "tagline": "Where ideas turn into impact",
            "about": "Learn modern technologies and build real-world tech projects.",
            "skills": ["Networking", "Problem Solving", "Collaboration", "Communication"],
            "image": "gdgoc.uet.jpeg"
        },
        {
            "id": 5,
            "name": "UET Science Society",
            "focus": "Research, Community Building",
            "tagline": "For those who dare to invent",
            "about": "Bridge classroom science with real-world research and innovation.",
            "skills": ["Critical Thinking", "Analysis", "Presentation", "Team Work"],
            "image": "uet science society.jpeg"
        },
        {
            "id": 6,
            "name": "Mechatronics Club",
            "focus": "Robotics, Electronics",
            "tagline": "Engineering the future",
            "about": "Hands-on projects in robotics and embedded systems.",
            "skills": ["Robotics", "Embedded Systems", "Electronics", "Team Collaboration"],
            "image": "mech.uet.jpeg"
        }
    ]

def get_society_by_id(sid):
    societies = get_all_societies()
    for s in societies:
        if s["id"] == sid:
            return s
    return None
