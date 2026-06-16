from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()

import psycopg2

def get_connection():
    conn =  psycopg2.connect(
        host="localhost",
        port=5432,
        database="resumedb",
        user="",
        password=""
    )

    return conn


def insert_resume(data):
    conn = get_connection()
    cur = conn.cursor()

    # 1. Insert candidate (personal info + professional summary)
    cur.execute("""
        INSERT INTO candidates (first_name, last_name, phone, email, professional_summary)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING candidate_id;
    """, (
        data["personal_information"]["FirstName"],
        data["personal_information"]["LastName"],
        data["personal_information"]["Phone"],
        data["personal_information"]["Email"],
        data.get("ProfessionalSummary", "")
    ))

    candidate_id = cur.fetchone()[0]

    # 2. Insert skills (multiple)
    for skill in data.get("Skills", []):
        cur.execute("""
            INSERT INTO candidate_skills (candidate_id, skill_name)
            VALUES (%s, %s);
        """, (candidate_id, skill))

    # 3. Insert education
    for edu in data.get("Education", []):
        cur.execute("""
            INSERT INTO candidate_education (candidate_id, name, start_year, end_year, degree)
            VALUES (%s, %s, %s, %s, %s);
        """, (
            candidate_id,
            edu.get("Name", ""),
            edu.get("Start_year", ""),
            edu.get("End_year", ""),
            edu.get("Degree", "")
        ))

    # 4. Insert projects
    for proj in data.get("Projects", []):
        cur.execute("""
            INSERT INTO candidate_projects (candidate_id, name, start_year, end_year, project_details)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING project_id;
        """, (
            candidate_id,
            proj.get("Name", ""),
            proj.get("Start_year", ""),
            proj.get("End_year", ""),
            proj.get("Project_details", "")
        ))

        project_id = cur.fetchone()[0]

        # 5. Insert project tech stack
        for stack in proj.get("Project_Stack", []):
            cur.execute("""
                INSERT INTO project_stack (project_id, tech_name)
                VALUES (%s, %s);
            """, (project_id, stack))

    # 6. Insert experience
    for exp in data.get("Experience", []):
        cur.execute("""
            INSERT INTO candidate_experience (candidate_id, company_name, start_year, end_year, job_role, location, description)
            VALUES (%s, %s, %s, %s, %s, %s, %s);
        """, (
            candidate_id,
            exp.get("CompanyName", ""),
            exp.get("Start_year", ""),
            exp.get("End_year", ""),
            exp.get("JobRole", ""),
            exp.get("Location", ""),
            exp.get("Description", "")
        ))

    # 7. Insert certification
    for cert in data.get("Certification", []):
        cur.execute("""
            INSERT INTO candidate_certifications (candidate_id, certification_name)
            VALUES (%s, %s);
        """, (candidate_id, cert))

    # 8. Insert achievements
    for ach in data.get("Achievements", []):
        cur.execute("""
            INSERT INTO candidate_achievements (candidate_id, achievement_text)
            VALUES (%s, %s);
        """, (candidate_id, ach))

    # 9. Insert additional information
    for info in data.get("AdditionalInformation", []):
        cur.execute("""
            INSERT INTO candidate_additional_info (candidate_id, info_text)
            VALUES (%s, %s);
        """, (candidate_id, info))

    # Commit the transaction
    conn.commit()
    cur.close()
    conn.close()

    return candidate_id


