from resume_reader import ResumeReader
from skill_matcher import SkillMatcher

if __name__ == "__main__":
    print("=== Resume Analyzer with Job Matching ===")
    filepath = input("Enter the path to the resume file (PDF or DOCX): ")
    try:
        reader = ResumeReader(filepath)
        info = reader.extract_info()
        print(f"\nExtracted Information:")
        print(f"Name: {info['name']}")
        print(f"Email: {info['email']}")
        print(f"Skills: {', '.join(info['skills']) if info['skills'] else 'None found'}")

        matcher = SkillMatcher("job_roles.json")
        matches = matcher.match(info['skills'])
        print("\nJob Role Matches (sorted by similarity):")
        for role, score in matches:
            print(f"{role}: {score:.2f}")
    except Exception as e:
        print(f"Error: {e}") 